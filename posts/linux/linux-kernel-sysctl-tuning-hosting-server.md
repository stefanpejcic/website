---
title: "Linux kernel tuning for a hosting server: which sysctl settings matter"
description: "Which kernel defaults are already fine on a shared hosting server, the five sysctl settings worth changing for speed and memory, and what OpenPanel ships."
date: "2026-12-22T10:00:00+01:00"
categories: ["linux", "openpanel"]
tags: ["Networking", "Ubuntu", "Debian"]
---

Most "kernel tuning" guides for web servers copy the same list of sysctl values from 2012. On a current kernel most of the defaults are already right for a hosting server, and only a handful of settings make it faster or lighter. This post goes through what I check on every server, the five settings I change, and the files OpenPanel installs for them.

## Check what the server runs now

Before changing anything, look at the current values. One command shows all the settings from this post:

```bash
sysctl net.ipv4.tcp_slow_start_after_idle net.ipv4.tcp_fin_timeout vm.watermark_scale_factor \
  vm.dirty_ratio vm.dirty_background_ratio vm.dirty_bytes vm.dirty_background_bytes vm.swappiness
```

And the files that set them, so you know what a value comes from:

```bash
grep -rv '^\s*#' /etc/sysctl.conf /etc/sysctl.d/ 2>/dev/null | grep -v ':\s*$'
```

## Defaults that are already fine

On Ubuntu 24.04 and 26.04 (kernel 6.8 and 7.0) these need no change on a hosting server:

| Setting | Default | Why it's fine |
|---|---|---|
| MGLRU (`/sys/kernel/mm/lru_gen/enabled`) | `0x0007` | Picks cold pages much better than the old LRU |
| Transparent huge pages | `madvise` | Only programs that ask get them, so databases don't stall on compaction |
| `fs.file-max`, `kernel.pid_max` | very high | Hundreds of accounts with their own containers never reach them |
| `vm.max_map_count` | 1048576 | Enough for Elasticsearch and OpenSearch |
| `net.ipv4.tcp_tw_reuse` | 2 | TIME_WAIT reuse for loopback connections, which is what a reverse proxy makes |
| `net.ipv4.tcp_syncookies` | 1 | SYN flood protection |
| KSM (`/sys/kernel/mm/ksm/run`) | 0 | Containers don't mark memory as mergeable, turning it on only costs CPU |

If you see a guide telling you to raise `fs.file-max` or `somaxconn` to fix slowness, check first: on a current kernel the problem is almost always somewhere else.

## Five settings worth changing

### Keep-alive connections: tcp_slow_start_after_idle

By default a TCP connection that sat idle for a moment drops back to slow start, as if it were new. On a website that is exactly what happens between two clicks: the browser keeps the HTTP/2 connection open, the visitor reads the page, and the next page load starts slowly again. Turning it off lets the connection keep its speed:

```
net.ipv4.tcp_slow_start_after_idle = 0
```

### Closed connections: tcp_fin_timeout

How long a connection that the server closed waits in FIN-WAIT-2 for the other side. The default of 60 seconds keeps sockets from dead clients around for a minute. 30 is plenty:

```
net.ipv4.tcp_fin_timeout = 30
```

### Free memory headroom: watermark_scale_factor

`kswapd` frees memory in the background when free memory drops below a watermark. With the default of 10 (0.1% of RAM) it starts late, so on a busy server the processes asking for memory end up reclaiming it themselves. That is direct reclaim, and it shows up as random slow requests. 100 (1% of RAM) gives kswapd a head start:

```
vm.watermark_scale_factor = 100
```

### Write bursts: dirty_bytes instead of dirty_ratio

The kernel lets written data sit in RAM ("dirty") and flushes it in the background. The defaults are ratios: background flushing starts at 10% of RAM and writers block at 20%. On a server with 96 GB that is almost 20 GB of dirty data before anything pushes back. A backup or a restore fills it, and then the flush stalls every account's writes at once. Fixed sizes keep the bursts small:

```
vm.dirty_background_bytes = 268435456
vm.dirty_bytes = 1073741824
```

Setting the `_bytes` values turns off the `_ratio` ones. On servers with 8 GB or less the ratios are already small, so I leave them.

### swappiness, only with zswap

With [zswap](/blog/linux/zswap-hosting-server-compress-idle-memory/) on, swapping a cold page means compressing it in RAM, which is cheaper than dropping page cache and reading the file from disk again. Then a higher swappiness is better:

```
vm.swappiness = 100
```

Without zswap, keep the default of 60. On a server that swaps to disk, a higher value makes things slower.

## What I don't change by default

- **BBR and the fq qdisc.** They help on long or lossy paths, but whether they help depends on where the visitors are and what the provider's network does. Test them on your own traffic before you make them the default.
- **Buffer sizes** (`rmem_max`, `wmem_max`, `tcp_rmem`). The defaults auto-tune well, and bigger buffers on a server with thousands of connections are mostly more memory spent per socket.
- **`vm.overcommit_memory`, `vm.vfs_cache_pressure`.** The defaults are right for a mixed hosting workload.

## How OpenPanel sets them

OpenPanel ships these settings as files in the `sysctl` folder of its configuration repository, and the installer copies them to `/etc/sysctl.d/`:

| File | Installed when | Settings |
|---|---|---|
| `90-openpanel.conf` | always | `tcp_slow_start_after_idle`, `tcp_fin_timeout`, `watermark_scale_factor` |
| `91-openpanel-dirty.conf` | the server has more than 8 GB RAM | `dirty_background_bytes`, `dirty_bytes` |
| `92-openpanel-zswap.conf` | zswap is on | `swappiness` |

A file is copied only if it is not there yet, so an update never overwrites a value you changed. To tune one, edit it in place and reload:

```bash
nano /etc/sysctl.d/90-openpanel.conf
sysctl --system
```

To take one setting back to the kernel default, remove the line, reload, and reboot (or set the default value by hand), since removing a line doesn't reset the value that is already live.

## Check that the settings are live

```bash
sysctl net.ipv4.tcp_slow_start_after_idle net.ipv4.tcp_fin_timeout vm.watermark_scale_factor vm.dirty_bytes vm.swappiness
```

A file that sorts after yours, such as a `99-*.conf` from a provider image, overrides it. `sysctl --system` prints every file it applies in order, and the last one that sets a key wins:

```bash
sysctl --system | grep -E "Applying|slow_start|fin_timeout|watermark|dirty|swappiness"
```

Defaults checked on Ubuntu 24.04 (kernel 6.8) and Ubuntu 26.04 (kernel 7.0), the settings tested on Ubuntu 26.04.
