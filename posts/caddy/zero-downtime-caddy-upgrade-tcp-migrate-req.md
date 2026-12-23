---
title: "Zero downtime Caddy upgrade in a container with tcp_migrate_req"
description: "How to replace a Caddy container without taking websites down: run a second Caddy on the same ports and let tcp_migrate_req hand over waiting connections."
date: "2026-12-23T11:00:00+01:00"
categories: ["caddy", "linux", "podman", "openpanel"]
tags: ["Networking"]
image: "/blog/media/2026/12/tcp-migrate-req-connections-served.png"
---

You can replace a Caddy container without taking the websites down: start a second Caddy on the same ports, replace the first one, then stop the second. The kernel setting `net.ipv4.tcp_migrate_req` moves the waiting connections from the process that stops to the one that stays.

On our test server with 34 domains, a normal stop and start took the websites down for 8.7 seconds. This way 2,230 of 2,235 requests got their answer, with no downtime.

## Why two Caddy processes can use port 443

On Linux, Caddy opens its ports with `SO_REUSEPORT`, so several processes of the same user can listen on the same port. The kernel splits new connections between them.

This needs `--network host`. With published ports (`-p 443:443`) the container engine holds the port and the second container doesn't start.

## What tcp_migrate_req does

Each process has its own queue of connections that it hasn't accepted yet. When the process stops, the kernel resets all of them, even if another process listens on the same port. The visitor gets "connection reset".

With `tcp_migrate_req` on, they move to the other process. The setting [exists since Linux 5.14](https://docs.kernel.org/networking/ip-sysctl.html) and is off by default.

You can test it without a web server. Here two sockets listen on one port, 200 clients connect and the first socket closes. Save it as `migrate_demo.py`:

```python
import socket

def listener():
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
    s.bind(("127.0.0.1", 8080)); s.listen(1024)
    return s

old, new = listener(), listener()
clients = [socket.create_connection(("127.0.0.1", 8080)) for _ in range(200)]
for c in clients: c.send(b"hello")
old.close()                       # the old process stops without accepting

new.settimeout(1); served = 0
try:
    while True:
        conn, _ = new.accept(); conn.recv(5); conn.send(b"ok"); served += 1
except socket.timeout: pass
reset = 0
for c in clients:
    try: c.settimeout(1); c.recv(2)
    except ConnectionResetError: reset += 1
print(f"served {served}, reset {reset}")
```

Run it with both values. `unshare` makes a separate network namespace, so the server's own setting doesn't change:

```bash
for v in 0 1; do
  unshare -rn sh -c "ip link set lo up; echo $v > /proc/sys/net/ipv4/tcp_migrate_req; python3 migrate_demo.py"
done
```

| `tcp_migrate_req` | Kernel | Served | Reset |
|---|---|---|---|
| 0 (default) | 7.0 | 95, 109, 97 | 105, 91, 103 |
| 1 | 7.0 | 200, 200, 200 | 0, 0, 0 |
| 0 (default) | 6.12 (Debian 13) | 86 | 114 |
| 1 | 6.12 (Debian 13) | 200 | 0 |

![Bar chart of connections served out of 200 when one of two listeners closes: 95, 109 and 97 on kernel 7.0 and 86 on Debian 13 with tcp_migrate_req off, all 200 in every run with it on](/blog/media/2026/12/tcp-migrate-req-connections-served.png)

## Turn it on

```bash
echo 'net.ipv4.tcp_migrate_req = 1' > /etc/sysctl.d/90-tcp-migrate-req.conf
sysctl --system
sysctl net.ipv4.tcp_migrate_req
```

It does nothing for ports with only one listener, so I leave it on all the time.

## Replace the container

My container is named `caddy`, uses host networking and is managed by compose. First check that the new image accepts your config:

```bash
IMAGE=docker.io/library/caddy:latest
podman pull $IMAGE
podman run --rm --network none -v /etc/caddy:/etc/caddy:ro $IMAGE \
  caddy validate --config /etc/caddy/Caddyfile
```

Start the second Caddy with the same mounts:

```bash
podman run -d --name caddy_standby --network host \
  -e CADDY_ADMIN=unix//tmp/standby-admin.sock \
  -v /etc/caddy:/etc/caddy:ro -v caddy_data:/data \
  $IMAGE
```

`CADDY_ADMIN` gives it its own admin address, otherwise a `caddy reload` during the upgrade could reach the wrong process.

Check that two processes listen on port 443:

```bash
ss -lntp 'sport = :443'
```

Recreate the real container, check that it listens, and only then remove the second one:

```bash
podman-compose down caddy && podman-compose up -d caddy
ss -lntp 'sport = :443'
podman stop -t 20 caddy_standby && podman rm caddy_standby
```

Compare the process IDs, don't check with `curl`: while both are running, either of them can answer. You also need enough free memory for two Caddy processes.

## Results

Debian 13, 4 CPU cores, 9 GB RAM, Caddy 2.11.9 with the Coraza firewall. Every request was HTTPS on a new connection.

| Test | Requests | Failed | Websites down |
|---|---|---|---|
| Stop and start with the new image | 320 | 45 | 8.7 s |
| Second Caddy + `tcp_migrate_req = 1` | 2,235 | 5 | none |
| New image that doesn't start | 1,452 | 0 | none |

![Bar chart of failed requests while Caddy is replaced: 14.1% with a stop and start, 0.2% with a second Caddy and tcp_migrate_req on, 0% when the new image doesn't start](/blog/media/2026/12/caddy-upgrade-failed-requests.png)

In the last test I broke the image on purpose. The second Caddy didn't start, so the old one just kept working.

It helps with a normal config reload too. This is 10 forced reloads for each value:

| `tcp_migrate_req` | Requests | Connection reset | Closed without a response |
|---|---|---|---|
| 0 | 2,383 | 7 | 33 |
| 1 | 2,347 | 0 | 37 |

![Bar chart of failed requests during 10 Caddy reloads: connection resets went from 7 to 0 with tcp_migrate_req on, requests closed without a response were 33 with it off and 37 with it on](/blog/media/2026/12/caddy-reload-tcp-migrate-req.png)

## Limits

- **Accepted connections can still fail.** If Caddy accepted the connection but didn't read the request yet, it is closed with the setting on or off. Those are the 5 failed requests above. Browsers usually retry, scripts and API clients may not.
- **Long downloads and WebSockets are cut** when the stop timeout of the old process runs out.

## On OpenPanel

[OpenPanel](https://openpanel.com) does all of this from version 2.0.41, with one command:

```bash
opencli update --caddy
```

```
[INFO] Downloading new caddy image docker.io/openpanel/caddy-coraza:latest
[INFO] A second caddy serves the websites while this one is replaced
[INFO] Recreating caddy with the new image
[INFO] [✔] caddy now runs v2.11.9 from docker.io/openpanel/caddy-coraza:latest
```

If the new image doesn't answer, it goes back to the old one. If there isn't enough memory for two, it says so and recreates the container the old way. The setting is turned on by the installer and by the update, together with the [other kernel settings for hosting servers](/blog/linux/linux-kernel-sysctl-tuning-hosting-server/).

## Check that it works

Run this in a second terminal during the upgrade. It prints everything that isn't a `200`:

```bash
while sleep 0.1; do
  code=$(curl -sk -o /dev/null -m 5 -w '%{http_code}' https://example.com/)
  [ "$code" = 200 ] || echo "$(date +%T) $code"
done
```

With a stop and start you get `000` lines for several seconds. With the second Caddy there should be nothing, or a line or two.
