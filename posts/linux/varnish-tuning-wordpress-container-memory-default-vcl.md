---
title: "Varnish tuning for WordPress: OOM kills, purges that never worked and a 404 cached for a day"
description: "Varnish made WordPress 90 times faster, but a full cache got it OOM killed, purges returned 405 and 404s stuck for a day. The settings and VCL that fix it."
date: "2026-12-26T10:00:00+01:00"
categories: ["linux", "wp"]
tags: ["WordPress", "Apache", "PHP-FPM"]
image: "/blog/media/2026/12/varnish-memory-full-cache.png"
seo_title: "Varnish tuning for WordPress: memory limit, PURGE 405 and cached 404s"
---

Varnish in front of WordPress looks finished as soon as the front page gets fast. On my test site it went from 5.7 to 523 requests per second, so I could have stopped there. Instead I tested the things a benchmark doesn't show: a full cache, a purge from WordPress, a missing image, a long PHP request. Most of them were broken, and none of it was visible from the outside.

This is what I found in a `default.vcl` that had been in use for a long time, and what I changed. If you run Varnish in a container, or use a VCL you once copied from somewhere, some of the same lines are probably in yours.

Everything was tested on Varnish 9.1.1 from the official image, in a container limited to 512 MB of RAM and half a CPU. Behind it are Apache 2.4 and PHP 8.5 with one CPU.

| Test | Before | After |
|---|---|---|
| Front page, 10 clients | 520 req/s | 525 req/s |
| Filling the cache | OOM killed, whole cache lost | no kills |
| `PURGE` from WordPress | `405` | page refreshed |
| Image uploaded after a `404` | still `404`, for up to a day | `200` within a minute |
| `?movie=matrix&utm_source=x` | PHP gets `?mov` | PHP gets `?movie=matrix` |
| 300 MB zip download | all of it in the cache | streamed, not stored |

## 1. A full cache needs more memory than its size

The container had a limit of 512 MB, and the cache size was also 512 MB (`-s malloc,0.5G`). That looks tidy, but the size only covers the stored objects. Varnish also needs memory for its threads and its shared log, and the allocator adds its own overhead on top.

Nothing happens while the cache is small, so this can wait for weeks. When I filled it with 5,000 files of 200 KB, the kernel killed the Varnish child process three times. Varnish starts it again by itself, so the container never shows as restarted. But every kill empties the whole cache, and requests in progress fail.

A smaller size wasn't enough. With a cache of 256 MB the process still reached 512 MB and got killed. Varnish uses jemalloc, which keeps freed memory for a while in case it is needed again, separately in several arenas. When a full cache constantly drops old objects to store new ones, a lot of freed memory piles up.

![Bar chart of peak Varnish memory with a full cache in a 512 MB container: with jemalloc defaults the process was killed at 256, 307 and 358 MB cache sizes, with tuned jemalloc it peaked at 371, 441 and 503 MB](/blog/media/2026/12/varnish-memory-full-cache.png)

One environment variable makes jemalloc give the memory back:

```yaml
services:
  varnish:
    image: varnish:stable
    environment:
      VARNISH_SIZE: "0.3G"
      MALLOC_CONF: "narenas:1,dirty_decay_ms:1000,muzzy_decay_ms:0"
    command: ["-p", "thread_pools=1", "-p", "thread_pool_min=10", "-p", "vsl_space=16M"]
    deploy:
      resources:
        limits:
          memory: 512M
```

- `narenas:1` uses one arena instead of several per CPU core, and the two `decay` settings return freed memory after a second.
- `VARNISH_SIZE` is about 60% of the limit. A full 307 MB cache peaked at 441 MB.
- `vsl_space=16M` shrinks the shared log, which is 80 MB by default and counts toward the container's limit.
- The thread settings replace the default of 200 idle threads, far more than one small site needs.

An idle container went from 136 to 64 MB. The speed stayed the same, because half a CPU is the bottleneck and not the allocator.

## 2. PURGE returned 405, so WordPress never cleared anything

Plugins such as [Proxy Cache Purge](https://wordpress.org/plugins/varnish-http-purge/) send a `PURGE` request when you publish or edit a post. The VCL allows it only from known addresses:

```vcl
acl purge {
    "localhost";
    "172.16.0.0/12";
}
```

`172.16.0.0/12` covers Docker's usual networks. Mine were Podman networks, `10.89.x.x`, so every purge got a `405` and visitors saw the old page until it expired.

Adding the network is easy, but there is a trap. If a reverse proxy sits in front of Varnish, **visitors also come from that network**, and then anyone on the internet can empty your cache. Tell the two apart by a header that only the proxy adds:

```vcl
acl purge {
    "localhost";
    "172.16.0.0/12";
    "10.0.0.0/8";
}

sub vcl_recv {
    if (req.method == "PURGE") {
        if (client.ip !~ purge || req.http.X-Forwarded-Host) {
            return (synth(405, "PURGE not allowed for this IP address"));
        }
        # ... ban as before
    }
}
```

Caddy sets `X-Forwarded-Host` on every proxied request. In Nginx you have to add it with `proxy_set_header X-Forwarded-Host $host;`. Don't use `X-Forwarded-For` for this check: Varnish adds that one by itself to every request, so all purges would be refused.

## 3. A 404 for an image stayed for a day

This rule is in many VCL files, and it is fine for files that exist:

```vcl
if (bereq.http.X-Static-File == "true") {
    set beresp.ttl = 1d;
}
```

The problem is that it never looks at the status. If someone opens a page before its image is uploaded, the `404` is cached for a day. The rule for pages did the same for an hour, so `401`, `403` and temporary redirects were cached too. One visitor blocked with a `403` could mean a `403` for everybody.

I put this at the end of the lifetime rules in `vcl_backend_response`, so it has the last word:

```vcl
if (beresp.status >= 400) {
    if (beresp.status != 404 && beresp.status != 410) {
        set beresp.uncacheable = true;
    }
    set beresp.ttl = 60s;
    set beresp.grace = 0s;
    set beresp.keep = 0s;
}
```

A `404` is still worth caching for a minute, because bots ask for the same missing files all day. `grace` has to be zero here, otherwise Varnish may serve the expired `404` once more while it fetches the new version.

For redirects, the default lifetime now skips the temporary ones:

```vcl
if (!beresp.http.Cache-Control && beresp.status != 302 && beresp.status != 303 && beresp.status != 307) {
    set beresp.ttl = 1h;
}
```

## 4. Removing tracking parameters broke real ones

Removing `utm_source`, `fbclid` and similar parameters is a good idea, since otherwise every ad click is a separate page in the cache. The list also has short names, such as `ie` and `cof`, and the pattern didn't check where a name starts:

```vcl
set req.url = regsuball(req.url, "(utm_[a-z]+|fbclid|ie|si)=[-_A-z0-9+(){}%.*]+&?", "");
```

So `ie=` also matched inside `movie=`:

| Request | What PHP received |
|---|---|
| `?movie=matrix&utm_source=x` | `?mov` |
| `?series=3&cookie=4&fbclid=z` | `?series=3&cook` |
| `?utm_source=a:b&id=5` | `?:b&id=5` |

It only happens when the link also has a tracking parameter, so the same page works when you test it by hand and breaks for visitors from a newsletter. The fix is to match the `?` or `&` before the name and everything up to the next `&`, then clean up what is left:

```vcl
set req.url = regsuball(req.url, "([?&])(utm_[a-z]+|fbclid|ie|si)=[^&]*", "\1");
set req.url = regsuball(req.url, "&&+", "&");
set req.url = regsub(req.url, "\?&", "?");
set req.url = regsub(req.url, "[?&]+$", "");
```

Check the list itself too. Names like `origin` are tracking parameters on one site and a real search field on another.

## 5. Conditions that could never match

The VCL had rules to skip the cache for cart links and previews, written like this:

```vcl
req.url ~ "^\?add-to-cart=" ||
req.url ~ "^/preview="
```

`req.url` always starts with `/`, so the first one never matches, and a preview link is `/?p=5&preview=true`, so neither does the second. In my test a page with `?add-to-cart=5` was served from the cache. The working version:

```vcl
req.url ~ "[?&]add-to-cart=" ||
req.url ~ "[?&]preview="
```

## 6. Long requests and big files

By default Varnish waits 60 seconds for the first byte from the backend, while Apache waits 300. A PHP script that needed 65 seconds passed in one of my runs and got a `503` at exactly 60 seconds in another. An import or a big export can fail like that only with Varnish on, so I gave the backend as much time as Apache has:

```vcl
backend default {
    .host = "web";
    .port = "80";
    .first_byte_timeout = 300s;
    .between_bytes_timeout = 300s;
}
```

Big downloads have the opposite problem, they fit too well. One 300 MB zip took 280 MB of memory and can push out every page that was cached. Files over 10 MB now go straight to the visitor:

```vcl
import std;

sub vcl_backend_response {
    if (std.integer(beresp.http.Content-Length, 0) > 10485760) {
        set beresp.uncacheable = true;
        set beresp.ttl = 1h;
        set beresp.transit_buffer = 1M;
        return (deliver);
    }
}
```

`transit_buffer` matters here. Without it Varnish reads the file from the backend as fast as it can and holds in memory whatever a slow visitor hasn't downloaded yet. With it, memory went from 145 to 150 MB during the same download.

## Check your own Varnish

The commands are for a container named `varnish`. With Podman, replace `docker` with `podman`.

Has it ever been killed for using too much memory? Anything other than `oom_kill 0` means the cache was lost at least once since the container started:

```bash
docker exec varnish grep -w oom_kill /sys/fs/cgroup/memory.events
```

Does a purge work from where WordPress runs? Run this inside the PHP container. It has to print `200`:

```bash
curl -s -o /dev/null -w '%{http_code}\n' -X PURGE -H 'Host: example.com' http://varnish/
```

Run the same against the public address. That one must **not** be `200`:

```bash
curl -s -o /dev/null -w '%{http_code}\n' -X PURGE https://example.com/
```

Is a `404` stuck? Request a file that doesn't exist, upload it, wait a minute and request it again:

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://example.com/test-404.css
```

Do the parameters survive? Put a file that prints `$_SERVER['QUERY_STRING']` on the site, open it with `?movie=1&utm_source=x`, and delete it when you are done. It should print `movie=1`.
