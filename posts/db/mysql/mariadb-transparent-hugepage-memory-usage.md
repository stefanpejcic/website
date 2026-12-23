---
title: "MariaDB high memory usage: set transparent_hugepage to madvise"
description: "With transparent_hugepage set to always, MariaDB used 290 MB of RAM for a few MB of data. How to check it, switch to madvise without a reboot and what it costs."
date: "2026-12-11T16:00:00+01:00"
categories: ["mysql", "linux"]
tags: ["MariaDB", "MySQL", "Debian"]
seo_title: "MariaDB transparent_hugepage: always vs madvise memory usage"
---

If MariaDB uses far more RAM than its data needs, check `/sys/kernel/mm/transparent_hugepage/enabled`. With `always`, the default on Debian, my MariaDB used about 290 MB for three small WordPress sites. With `madvise` it used about 130 MB, and the pages opened just as fast.

I found this while measuring how much memory each hosting account needs. Every account has its own MariaDB, so those 150 MB are paid once per customer.

## Check if transparent huge pages are the reason

The active value is the one in brackets:

```bash
cat /sys/kernel/mm/transparent_hugepage/enabled
```

```
[always] madvise never
```

Then see how much of MariaDB's memory is in huge pages:

```bash
grep -E '^(Rss|AnonHugePages)' /proc/$(pidof -s mariadbd)/smaps_rollup
```

```
Rss:              288464 kB
AnonHugePages:    219136 kB
```

Here 214 of 282 MB are huge pages. If `AnonHugePages` is `0 kB`, this is not your problem.

## Why MariaDB takes more memory with always

Linux normally gives memory in pages of 4 KB. With `always` it gives 2 MB at once wherever it can, even if the program writes only a few bytes there.

InnoDB reserves the whole buffer pool at start and writes a small header at the beginning of every 8 MB of it. With `always` each header takes 2 MB of RAM. My pool was 512 MB with 13 MB of data in it, and it held 137 MB of RAM.

### A bigger buffer pool wastes more

So the waste grows with `innodb_buffer_pool_size`, even when the database is empty. This is a new MariaDB 13.1 without any data:

| `innodb_buffer_pool_size` | `always` | `madvise` |
|---|---|---|
| 128 MB | 150 MB | 119 MB |
| 512 MB | 250 MB | 126 MB |
| 2 GB | **648 MB** | **154 MB** |

### MariaDB turns huge pages off, but too late

The [MariaDB documentation](https://mariadb.com/docs/general-resources/community/community/bug-tracking/profiling-memory-usage) says that THP is disabled since 10.6.17 ([MDEV-33279](https://jira.mariadb.org/browse/MDEV-33279)), and you can see it in the running process:

```bash
grep THP_enabled /proc/$(pidof -s mariadbd)/status
```

```
THP_enabled:	0
```

But it does that at the end of the start, after the buffer pool is allocated. What got huge pages before that keeps them, so the setting has to be right before MariaDB starts.

## Set transparent_hugepage to madvise

With `madvise` only programs that ask for huge pages get them. This works at once and needs no reboot:

```bash
echo madvise > /sys/kernel/mm/transparent_hugepage/enabled
```

MariaDB gives the memory back only when it restarts:

```bash
systemctl restart mariadb
```

It is a setting of the whole server. In an LXC or OpenVZ container it can only be changed on the host.

Other settings for a server with many accounts are in [kernel tuning for a hosting server](/blog/linux/linux-kernel-sysctl-tuning-hosting-server/).

## Keep it after a reboot

It is not a `sysctl` setting, so `/etc/sysctl.d/` doesn't work for it. systemd can write it at every boot:

```bash
echo 'w /sys/kernel/mm/transparent_hugepage/enabled - - - - madvise' > /etc/tmpfiles.d/thp.conf
systemd-tmpfiles --create /etc/tmpfiles.d/thp.conf
```

The other way is `transparent_hugepage=madvise` on the kernel command line in GRUB, which needs a reboot.

## always vs madvise: memory and speed

MariaDB 13.1 and MySQL in Podman containers with a 1 GB limit, on Debian 13 with kernel 6.12. I restarted the database after every change and ran each setting at least twice:

| | `always` | `madvise` |
|---|---|---|
| MariaDB, 3 WordPress sites | 279–311 MB | 116–143 MB |
| MySQL, 3 WordPress sites | 251–312 MB | 245–306 MB |
| MariaDB with a 400 MB table in memory | 548–583 MB | 465 MB |
| WordPress page, median | 95–98 ms | 96–102 ms |
| CPU of the account, 9 pages per second | 0.81–0.82 cores | 0.84–0.85 cores |
| `mariadb-slap`, mixed queries | 13.1–13.6 s | 12.5–14.1 s |
| 1.5 million random reads in the 400 MB table | 3.9–4.2 s | 4.2–5.2 s |

- **Many small databases:** use `madvise`. The memory is worth more than anything huge pages give you.
- **One big database that fills its buffer pool:** the reads were about 8% slower on average with `madvise`. Test it with your own queries first.
- **CPU:** the sites used about 3% more with `madvise`, too little to notice in the response time.
- **MySQL** saved very little in my test. A whole hosting account with 3 sites went from 429 to 243 MB with MariaDB, but only from 458 to 444 MB with MySQL.

### madvise or never?

For MariaDB there was nothing left to gain from `never`: with `madvise` it had `0 kB` in huge pages. `madvise` still lets other programs on the server ask for them.

## OpenPanel

In [OpenPanel](https://openpanel.com) every account has its own database container, so the setting matters more with every account. From version 2.0.41 the installer and the update switch servers from `always` to `madvise`. Servers on `madvise` or `never` stay as they are.

The update doesn't restart databases. To free the memory of one account right away, restart its MariaDB (replace `USERNAME`):

```bash
podman --url unix:///run/user/$(id -u USERNAME)/podman/podman.sock restart mariadb
```

## Check that it worked

After the restart `AnonHugePages` should be `0 kB`, and `Rss` much lower than before:

```bash
grep -E '^(Rss|AnonHugePages)' /proc/$(pidof -s mariadbd)/smaps_rollup
```

If `Rss` is still high with `0 kB` of huge pages, the memory is really used. Look at `innodb_buffer_pool_size` and `max_connections` next.
