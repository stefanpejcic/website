---
title: "Zero downtime Caddy upgrade in a container with tcp_migrate_req"
description: "How to replace a Caddy container without taking websites down: run a second Caddy on the same ports and let tcp_migrate_req hand over waiting connections."
date: "2026-12-23T11:00:00+01:00"
categories: ["caddy", "linux", "podman", "openpanel"]
tags: ["Networking"]
image: "/blog/media/2026/12/tcp-migrate-req-connections-served.png"
---

Replacing a Caddy container with a new image normally means stopping the old one, starting the new one and having every website down in between. On our test server with 34 domains and a web application firewall that was 8.7 seconds. With a second Caddy listening on the same ports during the upgrade, 2,230 of 2,235 requests sent during the replacement got their answer, and there was no moment when websites were down.

Two Linux features make this work: `SO_REUSEPORT`, which Caddy already uses, and `net.ipv4.tcp_migrate_req`, a kernel setting that is off by default.

## Two Caddy processes on port 443

On Linux, Caddy opens its ports with `SO_REUSEPORT`. Several processes of the same user can then listen on the same port, and the kernel spreads new connections between them. So with host networking you don't have to free port 443 before the new version starts:

1. Start a second Caddy on the new image, next to the old one.
2. Wait until it listens.
3. Stop the old one.

This needs `--network host`. With published ports (`-p 443:443`) the container engine holds the port, and the second container fails to start.

## What happens to connections that are waiting

There is a gap in step 3. Each process has its own queue of connections: the kernel has finished the TCP handshake, but the process has not called `accept()` on them yet. When the process closes its socket, the kernel resets everything in that queue, even though another process listens on the same port and could take them. The visitor sees "connection reset".

`tcp_migrate_req` changes that. From the [kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html), when it is on, those connections move to another listener on the same port. It exists since Linux 5.14.

This Python script shows it without any web server. Two sockets listen on one port, 200 clients connect, and the first socket closes without accepting anything:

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

The setting is separate for each network namespace, so you can try both values without touching the server:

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

About half of the connections were in the queue of the socket that closed, and without the setting all of them were lost.

## Turn it on

```bash
echo 'net.ipv4.tcp_migrate_req = 1' > /etc/sysctl.d/90-tcp-migrate-req.conf
sysctl --system
sysctl net.ipv4.tcp_migrate_req
```

It has no effect on ports with only one listener, so I leave it on all the time.

## Replace the container

The container here is named `caddy`, runs with host networking and is managed by compose. The second one is temporary: it serves the websites while compose recreates the real one, so in the end the container has the same name, labels and settings as before.

First check that the new image accepts your config:

```bash
IMAGE=docker.io/library/caddy:latest
podman pull $IMAGE
podman run --rm --network none -v /etc/caddy:/etc/caddy:ro $IMAGE \
  caddy validate --config /etc/caddy/Caddyfile
```

Then start the second Caddy with the same mounts as the first:

```bash
podman run -d --name caddy_standby --network host \
  -e CADDY_ADMIN=unix//tmp/standby-admin.sock \
  -v /etc/caddy:/etc/caddy:ro -v caddy_data:/data \
  $IMAGE
```

`CADDY_ADMIN` gives it an admin address of its own. Otherwise both processes listen on `localhost:2019`, and a `caddy reload` in the middle of the upgrade could reach the wrong one.

Two processes should now listen on port 443:

```bash
ss -lntp 'sport = :443'
```

Recreate the real container, check that it listens too, and remove the second one:

```bash
podman-compose down caddy && podman-compose up -d caddy
ss -lntp 'sport = :443'
podman stop -t 20 caddy_standby && podman rm caddy_standby
```

Check the listeners by process ID, not with `curl`. While both are running, a request can be answered by either of them, so a working website doesn't prove that the new container works.

You need enough free memory for two Caddy processes during the upgrade.

## Results on a real server

The server has 4 CPU cores and 9 GB RAM, Debian 13 and Caddy 2.11.9 with the Coraza firewall. All requests were HTTPS, each on a new connection.

| Test | Requests | Failed | Websites down |
|---|---|---|---|
| Stop and start with the new image | 320 | 45 | 8.7 s |
| Second Caddy + `tcp_migrate_req = 1` | 2,235 | 5 | none |
| New image that doesn't start | 1,452 | 0 | none |

![Bar chart of failed requests while Caddy is replaced: 14.1% with a stop and start, 0.2% with a second Caddy and tcp_migrate_req on, 0% when the new image doesn't start](/blog/media/2026/12/caddy-upgrade-failed-requests.png)

In the last test the image was broken on purpose. The second Caddy never opened its ports, so the old one was left alone.

The setting helps with ordinary config reloads too, because Caddy opens new sockets and closes the old ones. With 10 forced reloads for each value under constant load:

| `tcp_migrate_req` | Requests | Connection reset | Closed without a response |
|---|---|---|---|
| 0 | 2,383 | 7 | 33 |
| 1 | 2,347 | 0 | 37 |

![Bar chart of failed requests during 10 Caddy reloads: connection resets went from 7 to 0 with tcp_migrate_req on, requests closed without a response were 33 with it off and 37 with it on](/blog/media/2026/12/caddy-reload-tcp-migrate-req.png)

## What it doesn't fix

The last column is the honest part. Connections that Caddy has already accepted are out of the kernel's hands, and a few of them were closed before the request was read. That happens with the setting on or off: in 12 container replacements in a row, 24 of about 2,800 requests ended that way with both values. The 5 failed requests in the table above are the same case. Browsers usually retry such a request on their own, scripts and API clients may not.

Long downloads and WebSocket connections on the old process are also cut when its stop timeout runs out.

## OpenPanel does this for you

From version 2.0.41, [OpenPanel](https://openpanel.com) updates its Caddy web server this way. One command pulls the image, validates the config with it, starts the second Caddy, replaces the container and goes back to the old image if the new one doesn't answer:

```bash
opencli update --caddy
```

```
[INFO] Downloading new caddy image docker.io/openpanel/caddy-coraza:latest
[INFO] A second caddy serves the websites while this one is replaced
[INFO] Recreating caddy with the new image
[INFO] [✔] caddy now runs v2.11.9 from docker.io/openpanel/caddy-coraza:latest
```

If there isn't enough free memory for a second Caddy, it says so and recreates the container the old way. The installer and the 2.0.41 update also set `net.ipv4.tcp_migrate_req = 1` in `/etc/sysctl.d/90-openpanel.conf`, next to the [other kernel settings for hosting servers](/blog/linux/linux-kernel-sysctl-tuning-hosting-server/).

## Check your own upgrade

Run this in a second terminal during the upgrade. It opens a new connection each time and prints everything that isn't a normal answer:

```bash
while sleep 0.1; do
  code=$(curl -sk -o /dev/null -m 5 -w '%{http_code}' https://example.com/)
  [ "$code" = 200 ] || echo "$(date +%T) $code"
done
```

With a stop and start you get a block of `000` lines for several seconds. With the second Caddy there should be nothing, or a single line.
