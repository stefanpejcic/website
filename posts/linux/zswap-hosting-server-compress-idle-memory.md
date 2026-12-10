---
title: "zswap on a hosting server: compress idle memory instead of adding RAM"
description: "How zswap compresses the cold memory of idle hosting accounts in RAM, how to keep it off the disk per cgroup, and how OpenPanel sets it up for every account."
date: "2026-12-11T10:00:00+01:00"
categories: ["linux", "openpanel"]
tags: ["Ubuntu", "Debian", "MariaDB"]
---

On a shared hosting server most accounts are idle most of the time, but their databases, caches and PHP masters keep holding memory they touched days ago. zswap compresses that cold memory in RAM, and on a test account it cut memory use from 477 MB to 237 MB with nothing written to disk and no change in response times.

This post explains why that memory sticks around, what zswap does about it, how to stop one account from abusing it, and how OpenPanel configures it.

## Why idle accounts still hold memory

Linux memory used by processes is one of two kinds:

| Kind | What it is | What the kernel can do with it |
|---|---|---|
| File memory | Page cache: binaries, libraries, files that were read | Drop it any time and read it again from disk |
| Anonymous memory | Heap: MariaDB buffers and malloc arenas, Varnish threads, PHP opcache | Nothing, unless it can be swapped |

File memory is not a problem: it is free memory the kernel happens to be using. Anonymous memory is. Without swap it stays in RAM until the process frees it, even if nothing has read it for weeks. A MariaDB that once served 30 connections at the same time keeps the memory of that peak, and a site that got one visit at 3 AM keeps its PHP and database warm for nobody.

## What zswap does

zswap is a compressed cache in front of swap:

1. When the kernel evicts an anonymous page, zswap compresses it (lz4 or zstd) and keeps it in a pool in RAM.
2. When a process needs the page again, it is decompressed in a few microseconds. Reading it from a swap disk would take milliseconds.
3. Only when the pool is full do the oldest pages go to the real swap device. As shown below, this last step can be turned off.

On the test account, 87 MB of anonymous memory compressed to 13 MB with lz4. Database and PHP memory is full of repeated structures, so it compresses far better than random data.

zram is the other option: a compressed block device used as swap. zswap is the better fit for a server, because it works per cgroup, can be limited per account and falls back to a normal swap file when needed.

## Turn zswap on

Check whether it is already on, and which compressor it uses:

```bash
grep -r . /sys/module/zswap/parameters/
```

`enabled:N` means it is off. Turn it on with lz4 and let the pool use up to 20% of RAM:

```bash
modprobe lz4
echo lz4 > /sys/module/zswap/parameters/compressor
echo 20 > /sys/module/zswap/parameters/max_pool_percent
echo Y > /sys/module/zswap/parameters/enabled
```

zswap needs a swap device even if nothing is ever written to it, because every compressed page keeps a slot there. If `swapon --show` prints nothing, create a swap file first (see [how to add swap on Linux](/blog/linux/swap-memory-allocation/)).

These settings do not survive a reboot. A small oneshot unit is the easiest way to apply them at every boot:

```ini
# /etc/systemd/system/zswap.service
[Unit]
Description=Enable zswap
After=local-fs.target swap.target

[Service]
Type=oneshot
ExecStart=/bin/sh -c 'modprobe lz4; echo lz4 > /sys/module/zswap/parameters/compressor; echo 20 > /sys/module/zswap/parameters/max_pool_percent; echo Y > /sys/module/zswap/parameters/enabled'
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
```

```bash
systemctl daemon-reload
systemctl enable --now zswap
```

## Keep the accounts' pages off the disk

Swapping to disk on a busy hosting server is the reason many admins turn swap off: one account at its memory limit starts swapping and the disk is slow for everyone. With kernel 6.8 and newer you can allow a cgroup to use zswap but forbid it to write anything to the swap device:

```bash
cat /sys/fs/cgroup/user.slice/user-1002.slice/memory.zswap.writeback
```

Do not write to that file directly on a systemd server. systemd re-applies its own unit properties and puts the old value back, in my tests within a minute. Set it as a slice property instead. `MemoryZSwapWriteback` needs systemd 256 or newer:

```bash
systemctl --version | head -1
systemctl set-property user-1002.slice MemorySwapMax=1G MemoryZSwapWriteback=no
```

Two things to know before you set `MemorySwapMax`:

- **The compressed pool counts against the account's memory limit.** zswap memory is charged to the cgroup, so an account can't use zswap to go past its `MemoryMax`.
- **Swap slots are shared.** Each compressed page takes a slot in the swap file at its full size, and pages filled with zeros take a slot without using any RAM at all. With `MemorySwapMax=infinity` one account could fill the whole swap file and leave nothing for the others. Cap it: the account's RAM limit or a quarter of the swap, whichever is smaller, is a sane default.

## Make the kernel actually use it

Turning zswap on changes nothing on a server with plenty of free RAM. The kernel only evicts memory under pressure, so cold pages stay where they are. There are two ways to push them out:

- **`memory.high`** is a soft limit per cgroup. Above it, the kernel reclaims from that cgroup. It works, but a fixed value is hard to get right: too high does nothing, too low slows the account down.
- **`memory.reclaim`** is an action, not a limit. Writing an amount to it asks the kernel to reclaim that much from the cgroup once. With `swappiness=200` it takes anonymous memory only and leaves the page cache alone:

```bash
echo "100M swappiness=200" > /sys/fs/cgroup/user.slice/user-1002.slice/memory.reclaim
```

Run it on a timer in small steps and watch two signals so it never takes memory an account is using:

- **Memory pressure** (PSI) in `memory.pressure`. If `avg300` goes up, skip the account.
- **Refaults** in `memory.stat` (`workingset_refault_anon`). Pages coming back from zswap mean the last round was too aggressive.

On a 4-core test VPS a reclaim of 100 MB took 0.05 s of CPU time. lz4 is cheap enough that this does not show up next to the sites themselves.

## How OpenPanel handles zswap

OpenPanel sets all of this up on install when the server supports it (kernel with per-cgroup zswap writeback and systemd 256+, so Ubuntu 26.04, Debian 13, AlmaLinux 10 and Rocky Linux 10):

- The installer creates a swap file even on servers with a lot of RAM (a quarter of the RAM, at most 16 GB), because zswap needs the slots.
- `openpanel-zswap.service` turns zswap on at every boot with lz4 and a pool of up to 20% of RAM.
- When a hosting plan is applied, `opencli` sets each account's slice to `MemoryZSwapWriteback=no` and caps `MemorySwapMax` at the account's RAM limit or a quarter of the swap. Nothing an account owns is ever written to the swap disk.
- `openpanel-reclaim.timer` runs every 5 minutes at idle CPU and IO priority. It asks each account for 5% of its anonymous memory and skips accounts under memory pressure or whose pages keep coming back.
- `vm.swappiness` is set to 100 in `/etc/sysctl.d/92-openpanel-zswap.conf`, so the kernel prefers compressing cold anonymous memory over dropping page cache.

On servers without that support, accounts keep `MemorySwapMax=0`, the same as before zswap existed.

The defaults can be tuned without editing any OpenPanel file:

```bash
systemctl edit openpanel-zswap      # ZSWAP_COMPRESSOR, ZSWAP_MAX_POOL_PERCENT
systemctl edit openpanel-reclaim    # STEP_PCT, MAX_PSI, MIN_ANON_MB
systemctl edit openpanel-reclaim.timer
```

The other kernel settings OpenPanel uses are in [kernel tuning for a hosting server](/blog/linux/linux-kernel-sysctl-tuning-hosting-server/).

## Check that it works

Compressed and original size for one account (`zswap` is what it uses in RAM, `zswapped` is how much memory that represents):

```bash
grep -E "^(anon|zswap|zswapped) " /sys/fs/cgroup/user.slice/user-1002.slice/memory.stat
```

Server-wide counters: `zswpout` grows as pages are compressed, while `zswpwb` (zswap writeback) and `pswpout` (pages written to swap) should not grow because of accounts:

```bash
grep -E "^(zswpout|zswpwb|pswpout) " /proc/vmstat
```

And the pressure of an account should stay near zero:

```bash
cat /sys/fs/cgroup/user.slice/user-1002.slice/memory.pressure
```

Tested on Ubuntu 26.04 with kernel 7.0 and systemd 259.
