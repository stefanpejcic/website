---
title: "Coraza WAF on Caddy: one audit log line was costing 3 MB per domain"
description: "Why Caddy with Coraza WAF used 300 MB of memory, how one shared audit log cut it to about 120 MB, and how the rate limit plugin grew Caddy to 5 GB."
date: "2026-12-18T10:00:00+01:00"
categories: ["caddy", "openpanel"]
tags: ["Security", "ModSecurity", "Firewall", "Logs"]
image: "/blog/media/2026/12/coraza-caddy-memory.png"
seo_title: "Coraza WAF on Caddy: cutting memory by sharing one audit log"
---

If you run [Caddy](https://caddyserver.com) with the [Coraza](https://coraza.io) firewall and each domain has its own audit log, every domain adds about 3 MB of memory, even when the rules are the same. With one shared log, a fresh Caddy on our server with 61 domains went from 301 MB to 122 MB, and it starts in 2.2 seconds, not 4.8.

On a second server Caddy was using 5 GB. That wasn't the firewall but the metrics of the rate limit plugin, and the fix is one line.

![Bar chart of the resident memory of a fresh Caddy process with Coraza WAF, before and after: test server 172 to 109 MB, production server 1 from 301 to 122 MB, production server 2 from 219 to 115 MB](/blog/media/2026/12/coraza-caddy-memory.png)

## Why each domain had its own firewall

In [OpenPanel](https://openpanel.com) every domain has its own config with a block like this:

```
coraza_waf {
    load_owasp_crs
    directives `
        Include @coraza.conf-recommended
        Include @crs-setup.conf.example
        Include @owasp_crs/*.conf
        SecRuleEngine On
        SecRuleRemoveById 007
        SecAuditLog /var/log/caddy/coraza_waf/example.com.log
    `
}
```

[coraza-caddy](https://github.com/corazawaf/coraza-caddy) makes one firewall for each different `directives` text. Domains with the same text share it. With the OWASP Core Rule Set one firewall is about 3 MB, and loading the rules is the slowest part of the Caddy start.

Our `SecAuditLog` line had the domain name in it, so no two texts were the same:

| Server | Domains with WAF | Different configs | Without the log line |
|---|---|---|---|
| Test server | 25 | 25 | 5 |
| Production 1 | 61 | 61 | 8 |
| Production 2 | 37 | 38 | 6 |

The configs that are left are really different: disabled rules, detection only, or a WordPress profile.

## Use one audit log for all domains

Every entry in the Coraza log already has the domain, in `transaction.server_id`. So all domains can write to `/var/log/caddy/coraza_waf/all.log`, and you filter by domain when you read it:

```bash
jq -c 'select(.transaction.server_id == "example.com" or .transaction.server_id == "www.example.com")
  | {time: .transaction.timestamp, uri: .transaction.request.uri, blocked: .transaction.is_interrupted}' \
  /var/log/caddy/coraza_waf/all.log
```

```
{"time":"2026/12/16 15:36:37","uri":"/?q=<script>alert(3)</script>","blocked":true}
{"time":"2026/12/16 15:36:37","uri":"/.env","blocked":true}
```

The order of the disabled rules matters too. `SecRuleRemoveById 007 942550` and `SecRuleRemoveById 942550 007` do the same thing, but they are two texts and so two firewalls. We now write the IDs sorted.

## Results

A Caddy that has been running for days still holds memory from old configs, so I measured a fresh one: a temporary container with the same image and configs, 20 seconds after the start.

| Server | Memory before | Memory after | Start before | Start after |
|---|---|---|---|---|
| Test server, 25 domains | 172 MB | 109 MB | 1.4 s | 0.83 s |
| Production 1, 61 domains | 301 MB | 122 MB | 4.2 to 5.4 s | 2.1 to 2.4 s |
| Production 2, 37 domains | 213 to 225 MB | 113 to 116 MB | 1.2 to 1.6 s | 0.75 to 0.88 s |

![Bar chart of the start time of a fresh Caddy process, before and after: test server 1.42 to 0.83 seconds, production server 1 from 4.77 to 2.22 seconds, production server 2 from 1.36 to 0.81 seconds](/blog/media/2026/12/coraza-caddy-start.png)

The rules are the same, so the protection is the same. The test attacks got a 403 before and after.

## Caddy using 5 GB because of the rate limit plugin

On production 2 the running Caddy used 5.2 GB, and a fresh one with the same configs 115 MB. Caddy has a profiler on its admin address, so you can see what uses the memory without a restart:

```bash
podman exec caddy wget -qO- http://127.0.0.1:2019/debug/pprof/heap > heap.pb.gz
go tool pprof -sample_index=inuse_space -top heap.pb.gz
```

```
      flat  flat%   sum%        cum   cum%
 1691.78MB 45.80% 45.80%  2069.30MB 56.02%  github.com/prometheus/client_golang/prometheus.newHistogram
  757.03MB 20.50% 66.30%   757.03MB 20.50%  github.com/prometheus/client_golang/prometheus.MakeLabelPairs
  474.48MB 12.85% 79.14%  3343.82MB 90.53%  github.com/prometheus/client_golang/prometheus.(*metricMap).getOrCreateMetricWithLabelValues
```

Of the 3.7 GB heap, 3.3 GB were Prometheus metrics from [caddy-ratelimit](https://github.com/mholt/caddy-ratelimit). The plugin keeps statistics for every key. Our key is the visitor's IP, so every IP that ever visited a website stayed in memory until Caddy restarts.

I sent 30,000 requests from different IPs to a small test Caddy:

| | Heap before | Heap after | Metric series |
|---|---|---|---|
| Metrics on (default) | 4 MB | 58 MB | 30,002 |
| `disable_metrics` | 4 MB | 5 MB | 0 |

If you don't use these metrics, turn them off. The limits work the same:

```
rate_limit @ratelimit_ip_counted {
    zone ip_{args[1]}_{args[0]} {
        key {client_ip}
        events {args[0]}
        window 1m
    }
    disable_metrics
}
```

## On OpenPanel

The update to 2.0.36 makes all of these changes in the existing configs. To get the memory back right away, restart Caddy once:

```bash
podman restart caddy
```

A reload is not enough, the old metrics stay until the process stops.

## Check your own server

This shows how many different firewall configs you have. Change the path if you don't use OpenPanel:

```bash
cd /etc/openpanel/caddy/domains
awk '/directives `/{f=1; b=""; next} f && /^[ \t]*`/{f=0; print b; next} f{gsub(/^[ \t]+/, ""); b = b "|" $0}' *.conf \
  | sort | uniq -c | sort -rn
```

Each line is one firewall in memory, and the number is how many domains share it. If you have as many lines as domains, look for the one directive that is different, usually a log path.

And this counts the rate limit metrics:

```bash
podman exec caddy wget -qO- http://127.0.0.1:2019/metrics | grep -c '^caddy_rate_limit_process_time_seconds_count'
```

If the number is close to the number of your visitors, the metrics are on.
