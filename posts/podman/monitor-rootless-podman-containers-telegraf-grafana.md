---
title: "Monitor rootless Podman containers of all users with Telegraf and Grafana"
description: "Telegraf's Docker input needs one socket, but rootless Podman has one per user. How I read CPU, memory and I/O of every container from cgroup v2 instead."
date: "2026-12-24T18:35:59+01:00"
categories: ["podman"]
tags: ["Bash scripting"]
image: "/blog/media/2026/12/grafana-podman-containers-dashboard.png"
---

To get rootless Podman containers of all users into Grafana, don't look for a socket. Read the numbers from cgroup v2, where the kernel keeps CPU, memory and disk traffic of every container on the server, and let Telegraf run that script once a minute.

I needed this for OpenPanel servers, where every hosting account has its own rootless Podman with its own web server, PHP and MySQL containers. When a server is slow, I want to see whose container it is.

## Why not the Docker input

Telegraf has a [`docker` input](https://github.com/influxdata/telegraf/tree/master/plugins/inputs/docker), but it reads one socket. With rootless Podman there isn't one that knows about all containers: every user has their own, or none, because Podman works without a running service.

I also didn't want to give Telegraf access to a socket. Whoever can write to it can start containers as that user, which is too much for something that only counts.

## Where the numbers are

Every running container has a folder under `/sys/fs/cgroup`, rootless ones too:

```bash
find /sys/fs/cgroup -type d -name 'libpod-*.scope' ! -name '*conmon*'
```

The folder name has the container ID and the path has `user-1001.slice`, so you know the owner. The files inside are plain text:

| File | What it has |
| --- | --- |
| `cpu.stat` | `usage_usec`, CPU time used, and `throttled_usec`, time lost to the CPU limit |
| `cpu.max` | the CPU limit |
| `memory.current`, `memory.max` | memory used and the limit |
| `memory.stat` | `inactive_file`, the file cache you should subtract |
| `memory.events` | `oom_kill`, how many processes were killed for memory |
| `pids.current` | number of processes |
| `io.stat` | bytes read and written, for each disk |

Network isn't in cgroups. For that take any PID from `cgroup.procs` and read `/proc/PID/net/dev`, which shows the interfaces of that container.

## A short version of the script

This one sends CPU and memory. It must run as root to see all users:

```bash
#!/bin/bash
find /sys/fs/cgroup -type d -name 'libpod-*.scope' ! -name '*conmon*' | while read -r d; do
    id=${d##*/libpod-}; id=${id%.scope}
    owner=root
    [[ $d =~ /user-([0-9]+)\.slice/ ]] && owner=$(id -nu "${BASH_REMATCH[1]}")
    cpu=$(awk '$1=="usage_usec"{print $2}' "$d/cpu.stat")
    cache=$(awk '$1=="inactive_file"{print $2}' "$d/memory.stat")
    mem=$(( $(cat "$d/memory.current") - cache ))
    echo "containers,container=${id:0:12},owner=$owner cpu_usec=${cpu}i,mem_bytes=${mem}i"
done
```

The output is InfluxDB line protocol, so Telegraf doesn't have to parse anything:

```toml
[[inputs.exec]]
  commands = ["sudo -n bash /etc/telegraf/custom_scripts/containers.sh"]
  timeout = "50s"
  data_format = "influx"
  interval = "60s"
```

Telegraf runs as the user `telegraf`, so allow it only that one command in `/etc/sudoers.d/telegraf-containers`:

```
telegraf ALL=(root) NOPASSWD: /usr/bin/bash /etc/telegraf/custom_scripts/containers.sh
```

The script has to be owned by root and not writable by anyone else, otherwise this line gives away root.

The [full script](https://openpanel.com/scripts/telegraf-containers/containers.sh) also has container names, stopped and failed containers with their exit code, limits, network, disk traffic and open connections. It works for Docker too.

## Three things that got me

- **CPU is a counter.** `usage_usec` only grows. In Grafana use `non_negative_derivative(last("cpu_usec"), 1s) / 10000` to get percent of one core.
- **Memory looks too high.** `memory.current` includes the file cache, so MySQL always seems close to its limit. Without `inactive_file` you get about the same number as `podman stats`.
- **Disk traffic is counted twice.** With LVM or software RAID, `io.stat` has a line for the disk and one for the device on top of it. Skip the ones that have a `dm` or `md` folder in `/sys/dev/block/MAJ:MIN/`.

## What it looks like

![Grafana dashboard with state, CPU, memory, network and disk traffic of rootless Podman containers for each user](/blog/media/2026/12/grafana-podman-containers-dashboard.png)

The names and numbers are made up. The most useful panel for me is **CPU time lost to the limit**: if it's above zero, the site is slow because of its plan and not because of the server.

## On OpenPanel

I wrote the whole setup in the OpenPanel docs, from the InfluxDB user to the firewall, with the dashboard ready to import: [Monitor an OpenPanel Server with Telegraf and Grafana](https://openpanel.com/docs/articles/server/monitor-openpanel-server-with-telegraf-and-grafana/).

## Check that it works

```bash
sudo -u telegraf sudo -n bash /etc/telegraf/custom_scripts/containers.sh
```

You should get one line for each running container. No output usually means cgroup v1: `/sys/fs/cgroup/cgroup.controllers` doesn't exist there.
