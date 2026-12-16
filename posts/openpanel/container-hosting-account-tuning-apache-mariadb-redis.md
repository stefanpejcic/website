---
title: "Tuning a hosting account in containers: Apache, MariaDB, Redis and OpenLiteSpeed before and after"
description: "I measured the default configs of an OpenPanel account one service at a time. What was slow, what got killed, what I changed and which tuning did nothing."
date: "2026-12-28T10:00:00+01:00"
categories: ["openpanel", "linux"]
tags: ["Apache", "MariaDB", "LiteSpeed", "SSL/TLS"]
image: "/blog/media/2026/12/hosting-account-mariadb-buffer-pool.png"
seo_title: "Container hosting tuning: Apache, MariaDB, Redis before and after"
---

In [OpenPanel](https://openpanel.com) every hosting account has its own containers: a web server, PHP-FPM, a database, and Redis or Varnish if the user turns them on. The default configs decide how fast all of those accounts are, because most people never change them. So I took the defaults and measured them one service at a time. One setting could freeze a site for 12 seconds, another one emptied the Redis cache whenever it got full, and the database used 128 MB of memory even when it had a gigabyte.

| What | Before | After | When you notice it |
|---|---|---|---|
| Longest wait while Apache replaces its process | 12.8 s | 39 ms | a slow PHP request at the wrong moment |
| CPU for a new Caddy to Apache TLS connection | 11.7 ms | 2.2 ms | every new connection |
| Request after a 7 second pause | 27.7 ms | 16.7 ms | sites with little traffic |
| MariaDB lookups, 1 GB table | 8,900/s | 21,000/s | databases bigger than 128 MB |
| Full Redis cache | killed, cache lost | drops the least used keys | a cache that fills up |
| OpenLiteSpeed, 143 KB PHP page | 62 req/s | 149 req/s | big pages |

These numbers don't add up to one "your site is X times faster". Each is a separate test of one thing, and a small WordPress site with a 20 MB database won't feel the database change at all.

Everything was measured on a test server with 4 vCPUs and 8 GB of RAM, with Ubuntu 26.04 and Podman 5.7. The containers had their default limits, for example half a CPU and 1 GB of RAM for Apache. The load came from the server itself, so the network plays no part.

## 1. Apache froze the site after every 1,000 connections

Apache runs with a single process and 50 threads in each account, which saves memory. The config also had this line, which is in many tuning guides:

```apache
<IfModule mpm_event_module>
    StartServers             1
    ServerLimit              1
    ThreadsPerChild          50
    MaxRequestWorkers        50
    MaxConnectionsPerChild   1000
</IfModule>
```

`MaxConnectionsPerChild` replaces a process after that many connections, in case it leaks memory. With many processes nobody notices. With `ServerLimit 1` the new process can't start until the old one exits, and the old one waits for its slowest request.

I started a PHP script that runs for 12 seconds and sent 3,000 requests for a small static file at the same time. Every other visitor waited until the script ended:

| `MaxConnectionsPerChild` | Longest wait for the static file | Requests per second |
|---|---|---|
| 1000 | 12.8 s | 171 |
| 0 | 39 ms | 1,459 |

The fix is `MaxConnectionsPerChild 0`, so the process is never replaced. PHP runs in its own container here, so the usual reason for recycling Apache, a leaking `mod_php`, doesn't exist.

## 2. Every quiet moment ended with a new TLS handshake

Caddy receives the visitors and passes the requests to Apache over HTTPS on the same server. Two defaults made that connection expensive.

The first was the certificate. It was RSA 4096, which is slow to sign with, and visitors never see it because Caddy has its own public one. I measured the CPU time Apache spends on one new connection:

| Certificate | CPU per new connection |
|---|---|
| RSA 4096 | 11.7 ms |
| RSA 2048 | 3.6 ms |
| ECDSA P-256 | 2.2 ms |

The old certificate was also the same on every server, because it shipped with the default configuration. Each server now generates its own:

```bash
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes \
  -days 3650 -subj "/CN=localhost" -keyout cert.key -out cert.crt
```

The second was `KeepAliveTimeout`. Caddy keeps its connections open and reuses them, but Apache closed them after 5 seconds of silence. On a site with a visit every 7 seconds, all 12 of my test requests needed a new connection. With 60 seconds only the first one did:

```apache
KeepAliveTimeout 60
```

![Bar chart with two pairs: CPU for one new TLS connection went from 11.7 to 2.2 ms with an ECDSA certificate, and a request after a 7 second pause from 27.7 to 16.7 ms with a longer KeepAliveTimeout](/blog/media/2026/12/hosting-account-apache-connection-cost.png)

A long timeout is safe with the event MPM behind a proxy, because an idle connection doesn't hold a thread and only Caddy connects. On an Apache that visitors reach directly I would keep it short.

## 3. MariaDB had 1 GB and used 128 MB

The database container has a limit of 1 GB, but `innodb_buffer_pool_size` was fixed at 128 MB. The buffer pool is where InnoDB keeps the data it has read, so anything that doesn't fit comes from the disk again.

I made a 1 GB table and read single rows from it, with 90% of the reads in 300 MB of the table. That is roughly how a site with popular and forgotten posts behaves:

![Bar chart of MariaDB lookups per second with a 1 GB table: 8,896 before and 21,016 after when most reads hit 300 MB of the table, 6,813 before and 11,404 after when reads are spread over the whole table](/blog/media/2026/12/hosting-account-mariadb-buffer-pool.png)

Disk reads in the same test fell from 203,000 to 15,800. The price is memory, 566 MB instead of 180 MB once the pool is full. With a small database nothing changes, because InnoDB uses only as much of the pool as the data needs.

The pool is now half of the container's RAM. The test ran on MariaDB 13, and I checked that MySQL gets the automatic size too.

## 4. A full Redis was killed and lost everything

Redis had no memory limit of its own, so it accepted data until the container reached its limit and the kernel killed it. It came back empty, filled up and got killed again. In a 512 MB container one filling test restarted Redis twice and Valkey three times, with no keys left at the end.

Two settings turn that into a normal cache:

```
maxmemory 307mb
maxmemory-policy allkeys-lru
```

When it is full, Redis now removes the keys nobody used for the longest time. `maxmemory` has to be well below the container's limit, since it doesn't count buffers and fragmentation. I use 60%. With realistic, mixed value sizes it passed the same kind of test at 100 MB, 512 MB and 2 GB without a single kill. An extreme case can still break it: when I switched from 300 byte values to 50 KB values all at once, Redis could still be killed.

This is right for a cache, where every key can be created again. If you keep queues or sessions you can't lose in Redis, `allkeys-lru` will throw them away too.

## 5. Let the service read its own limit

The same mistake is behind the last two sections and behind [the Varnish that got OOM killed](/blog/linux/varnish-tuning-wordpress-container-memory-default-vcl/): the container has one memory limit and the service inside has another number, written by hand. When somebody gives the container more RAM, the service doesn't know.

A container can read its limit from `/sys/fs/cgroup/memory.max`, so the size can be worked out on every start. This is the Redis service from the compose template:

```yaml
command: ["sh", "-c", "M=$$(cat /sys/fs/cgroup/memory.max 2>/dev/null); case \"$$M\" in ''|*[!0-9]*) M=536870912;; esac; exec docker-entrypoint.sh redis-server --bind 0.0.0.0 --port 6379 --save '' --maxmemory $$((M / 10 * 6)) --maxmemory-policy allkeys-lru"]
```

- `$$` is how a compose file writes a single `$`.
- The `case` covers a container without a limit, where the file says `max`. It then counts with 512 MB.
- `exec` makes Redis the main process, so it still gets the stop signal.

Memcached, Varnish, MySQL, MariaDB, Elasticsearch and OpenSearch now do the same. When you change the RAM of one of these services in the panel, it restarts with the new size. MariaDB was back in about 2 seconds in my test.

## 6. OpenLiteSpeed compressed pages that Caddy compresses

I wrote earlier how [Apache and Caddy both compressed every response](/blog/openpanel/openpanel-performance-measuring-every-page/). OpenLiteSpeed had the same problem, and here the fix needed two tries.

Turning off all compression in OpenLiteSpeed made PHP pages faster, but static files slower for some clients. OpenLiteSpeed compresses a static file once and keeps the result, so that part was already cheap. Only the dynamic part had to go:

```
enableGzipCompress      1
enableDynGzipCompress   0
```

For a PHP page of 143 KB, CPU time in OpenLiteSpeed went from 15.9 to 5.5 ms per request. Caddy's went up from 3.4 to 6.4 ms, since it now does the compression, and the total is still almost 40% lower.

## 7. Restarting Apache left Varnish with the old address

This one is not about speed, I found it while testing the changes above. With Varnish on, restarting the web server left the site on a `503` until somebody restarted Varnish too.

A container can get a new IP address every time it starts. Varnish looks up the address of its backend only when it loads the VCL, so it kept sending requests to an address where nobody was listening. The panel now gives Varnish the new address right after the web server starts, and the cache stays. If you run Varnish in front of a container yourself, restart your backend once and open a page that isn't cached.

## What I measured and left alone

- **PHP-FPM `dynamic` instead of `ondemand`.** The same throughput, but 118 to 149 MB of idle memory instead of 104 MB. With many accounts on one server that adds up, so `ondemand` stays.
- **opcache.** The WordPress front page took about 141 ms with the current settings and 480 ms with opcache off. JIT, `revalidate_freq` and `enable_file_override` made no difference I could tell from noise.
- **`SSLSessionCache` in Apache.** Apache warns in its log that it isn't set. It brought nothing here, because Caddy reuses its connections, and Apache crashed on reload with it in my test.

## Which accounts get this

All of it is part of OpenPanel 2.0.36.

- **New accounts** get everything.
- **Existing accounts** get the Apache changes and the Varnish fixes with the update, as long as that part of their config is still the default. The server also gets its own certificate. Apache uses the changes after its next restart.
- **MariaDB, Redis and OpenLiteSpeed** in existing accounts stay as they are, because a running database or cache shouldn't change its memory use after an update. You can raise `innodb_buffer_pool_size` yourself in *MySQL > Configuration*.

## Check your own server

Replace `USERNAME` with the account's name. The first command saves some typing, the rest use it:

```bash
P="podman --url unix:///run/user/$(id -u USERNAME)/podman/podman.sock"
```

Is the database bigger than its buffer pool? If `data_mb` is much higher than `pool_mb`, a bigger pool will help:

```bash
$P exec mariadb mariadb -e "SELECT @@innodb_buffer_pool_size/1024/1024 AS pool_mb"
$P exec mariadb mariadb -e "SELECT ROUND(SUM(data_length+index_length)/1024/1024) AS data_mb FROM information_schema.tables WHERE engine='InnoDB'"
```

Does Redis have a limit? `0` means it grows until the container is killed:

```bash
$P exec redis redis-cli config get maxmemory
```

Has a service been restarted on its own? Anything other than `0` is worth a look in its log:

```bash
$P inspect --format '{{.Name}} restarts={{.RestartCount}}' redis
```

Does Apache still replace its only process? This should print `0`:

```bash
grep MaxConnectionsPerChild /home/USERNAME/httpd.conf
```

And the internal certificate, which should say `id-ecPublicKey` and not `rsaEncryption`:

```bash
openssl x509 -in /etc/openpanel/nginx/certs/cert.crt -noout -text | grep "Public Key Algorithm"
```
