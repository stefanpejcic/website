---
title: "Fake mdadm-d process on Linux: how I found a backdoor running from a deleted file"
description: "A root process posing as a RAID monitor was a backdoor on a Grafana server. The /proc commands that exposed it, what its memory showed and how to check yours."
date: "2023-09-04T18:00:00+02:00"
categories: ["linux"]
tags: ["Malware", "Security", "CSF Firewall"]
seo_title: "mdadm-d malware on Linux: find a backdoor with a deleted binary"
---

I was checking a Grafana server for leftovers of an old incident when one process stood out: `/usr/lib/systemd/mdadm-d`, running as root. It looks like a RAID monitor. It was a backdoor that took commands from `138.68.74.242` and ran them as root.

This is how I found it, which commands showed what it was doing, and how to check your own servers.

## Quick check for this backdoor

Run these as root. No output means that nothing matched:

```bash
pgrep -af mdadm-d
```

```bash
ss -tnp | grep 138.68.74.242
```

```bash
ls -l /proc/[0-9]*/exe 2>/dev/null | grep '(deleted)'
```

The real RAID monitor is `/sbin/mdadm --monitor` (or `/usr/sbin/mdadm`), and `mdmon` is also legitimate. There is no `mdadm-d` in the `mdadm` package.

| Indicator | Value |
|---|---|
| Process name | `/usr/lib/systemd/mdadm-d` |
| Real path | `/root/mdadm-d`, deleted after start |
| Command server | `138.68.74.242`, HTTPS on port 443 |
| URL format | `/<32-character ID>/command` and `/<32-character ID>/response` |
| SHA-256 | `d261e55601cefdd5e51168157620013c0bd0de973bfa41b19a5513c799515bf5` |
| File | 64-bit ELF, Go, 8,536,160 bytes |

A web search for the address and the hash found nothing when I wrote this. The name, the address and the hash are easy to change, so the general check below matters more than this table.

## What gave it away

Two commands found it. The first lists processes whose file was deleted or that run from a temporary folder:

```bash
ls -l /proc/[0-9]*/exe 2>/dev/null | grep -E 'deleted|/tmp|/dev/shm|/var/tmp'
```

```text
/proc/842/exe -> /root/mdadm-d (deleted)
```

The second lists all processes with their start time, oldest first:

```bash
ps -eo pid,user,lstart,args --sort=start_time
```

```text
842 root  Mon Sep  4 14:04:49 ... /usr/lib/systemd/mdadm-d
```

The same PID has two different paths. `ps` prints the name a process chose for itself, and any process can change it. The kernel keeps the real path in `/proc/<PID>/exe`. To compare the two for one process:

```bash
PID=842
tr '\0' ' ' < /proc/$PID/cmdline; echo
readlink /proc/$PID/exe
```

```text
/usr/lib/systemd/mdadm-d
/root/mdadm-d (deleted)
```

It claimed to be a systemd binary, but it was started from `/root` and the file was then deleted. The path it claimed did not exist at all:

```bash
ls -l /usr/lib/systemd/mdadm-d
rpm -ql mdadm | grep mdadm-d
```

On Debian and Ubuntu use `dpkg -L mdadm` instead of `rpm -ql mdadm`.

`systemctl status` also accepts a PID and shows where the process belongs:

```bash
systemctl status $PID
```

A real daemon belongs to its own `.service`. This one was in `session-14995.scope`, a root login session from two minutes before the process started. Somebody logged in and started it by hand or with a script.

## Save the evidence before killing it

The file was deleted, but the kernel keeps its content for as long as the process runs. After `kill` it is gone, so copy it first:

```bash
umask 077
mkdir -p /root/evidence
cp /proc/$PID/exe /root/evidence/sample.bin
sha256sum /root/evidence/sample.bin
```

Do not run the copy. Move it off the server, because an attacker with root can delete it.

## Reading the commands from its memory

`strace` was no help. In 40 seconds the process only waited, and `ss` showed no connections. The memory of the process had what I needed.

This script copies the writable memory of a process to standard output. It only reads, and it does not stop the process:

```python
import re, sys

pid = sys.argv[1]
with open(f"/proc/{pid}/maps") as maps, open(f"/proc/{pid}/mem", "rb", 0) as mem:
    for line in maps:
        m = re.match(r"([0-9a-f]+)-([0-9a-f]+) rw", line)
        if not m or "[v" in line:
            continue
        start, end = (int(x, 16) for x in m.groups())
        if end - start > 256 * 1024 * 1024:
            continue
        try:
            mem.seek(start)
            sys.stdout.buffer.write(mem.read(end - start))
        except OSError:
            pass
```

Save it as `memdump.py` and search the result for addresses and HTTP requests:

```bash
python3 memdump.py $PID > /root/evidence/mem.bin
strings -n 6 /root/evidence/mem.bin \
  | grep -E 'https?://([0-9]{1,3}\.){3}[0-9]{1,3}|^(GET|POST) /' \
  | sort | uniq -c | sort -rn | head -40
```

The dump can contain passwords and keys, so treat it like a private key. This is what I found in mine (ID removed, long lines shortened):

```text
GET /<ID>/command HTTP/1.1
Host: 138.68.74.242

POST /<ID>/response HTTP/1.1
Host: 138.68.74.242

{"level":"info","error":"transport: do: Get \"https://138.68.74.242/<ID>/command\": ... connection timed out","message":"Error receiving command"}
```

The last line is the backdoor's own log: it failed to **receive a command**. Another string was a command it had been given, with the program, the arguments and the working directory:

```text
{"a":"/bin/sh","b":["-c","cat /home/<script>.sh"],"c":"/", ...}
```

The memory also contained:

- listings of `/` and `/tmp`, with owners, permissions and dates
- listening ports with the PID and the name of each process
- HTTP requests from a Python script to a database on the same server. The backdoor is written in Go, so I think the attacker was tunnelling their own tools through it

The function names in the binary were scrambled (`main.HdxEt7IP`) and the JSON keys were single letters. That alone proves nothing, but a RAID tool has no reason to hide its code.

## How the attacker got in

The most likely way in was InfluxDB. Its port, 8086, was open to the internet and it accepted queries without a password. InfluxDB 1.x ships with authentication turned off, so an open port means that anyone can read and delete the data. The port is now closed to everyone except our own addresses.

Check yours from a machine outside your network:

```bash
curl -m 5 -G http://<server>:8086/query --data-urlencode "q=SHOW DATABASES"
```

A list of databases means that it is open to everyone. A timeout or an authentication error is what you want.

An open InfluxDB does not give a root shell by itself, and the backdoor was started from a root login session. There was at least one more step, and I can't show it because the login logs from that time were gone. I also don't know how much data was taken. The server at the other end had been answering `410 Gone`, so the channel may have been abandoned.

## Find any process like this one

This lists every process whose file was deleted, or that runs from a place where daemons don't belong:

```bash
for p in /proc/[0-9]*; do
  exe=$(readlink "$p/exe") || continue
  case "$exe" in
    *" (deleted)"|/tmp/*|/var/tmp/*|/dev/shm/*|/root/*)
      echo "${p#/proc/} $exe | $(tr '\0' ' ' < "$p/cmdline" | cut -c1-80)" ;;
  esac
done 2>/dev/null
```

The part before `|` is the real file and the part after it is the name the process shows. If they don't match, look closer.

Not every `(deleted)` is malware. After a package update, services that were not restarted still run the old, deleted file. In that case the path is a normal one such as `/usr/sbin/sshd`, it matches the name, and a restart clears it.

The check also has a limit: a rootkit in the kernel can hide a process from `/proc`.

## Block it and kill it

Block the address first, in both directions. With [CSF](/blog/cp/install-csf-firewall-on-rhel-centos-8/):

```bash
csf -d 138.68.74.242 "mdadm-d backdoor - do not delete"
```

The words `do not delete` keep the entry when CSF reaches `DENY_IP_LIMIT` and starts removing old ones. Without CSF:

```bash
iptables -I INPUT -s 138.68.74.242 -j DROP
iptables -I OUTPUT -d 138.68.74.242 -j DROP
```

These two rules are lost after a reboot unless you save them. Then kill the process:

```bash
kill -9 $PID
```

Look for anything that could start it again:

```bash
grep -rI 'mdadm-d' /etc /var/spool/cron /usr/lib/systemd/system 2>/dev/null
cat /etc/ld.so.preload
systemctl list-timers --all
```

`/etc/ld.so.preload` normally does not exist.

## After the kill

Wait a minute and run the quick check again. In my case the process did not come back and there were no connections to that address.

That does not make the server clean. Somebody had root on it, so I treat it as compromised:

1. Change every password, API token and webhook stored on the server, and review `authorized_keys`.
2. Run the same checks on every server it can log in to, and on every server that can log in to it.
3. Install a new server and move only the data and configuration files you have read. Don't copy binaries or scripts you can't account for.
