---
title: "Coraza WAF on Caddy: one audit log line was costing 3 MB per domain"
description: "Why Caddy with Coraza WAF used up to 300 MB on our servers, how a shared audit log cut it to about 115 MB, and the rate limit plugin that quietly grew Caddy to 5 GB."
date: "2026-12-18T10:00:00+01:00"
categories: ["caddy", "openpanel"]
tags: ["Security", "ModSecurity", "Firewall", "Logs"]
image: "/blog/media/2026/12/coraza-caddy-memory.png"
seo_title: "Coraza WAF on Caddy: cutting memory by sharing one audit log"
---

[OpenPanel](https://openpanel.com) puts [Caddy](https://caddyserver.com) in front of every website on the server, with [Coraza](https://coraza.io) as the web application firewall and the OWASP Core Rule Set (CRS) loaded for every domain that has the firewall turned on. While measuring the default configs I noticed that Caddy's memory grew by about 3 MB with every domain added, even when all domains used exactly the same rules. The cause was a single line that was different in every domain's config: the path of its audit log.

Moving all domains to one shared audit log cut a fresh Caddy from 301 MB to 122 MB on a production server with 61 domains, and its start time from 4.8 to 2.2 seconds. Nothing changed for the users: every domain still has its own rules, its own log view and its own blocked requests.

While looking at the second production server, whose Caddy was using 5 GB, I found that the firewall wasn't the problem there at all. That part is further down.

![Bar chart of the resident memory of a fresh Caddy process with Coraza WAF, before and after: test server 172 to 109 MB, production server 1 from 301 to 122 MB, production server 2 from 219 to 115 MB](/blog/media/2026/12/coraza-caddy-memory.png)

## How coraza-caddy builds a firewall

Each domain in OpenPanel has its own Caddy config file with a `coraza_waf` block like this one (shortened):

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

The [coraza-caddy](https://github.com/corazawaf/coraza-caddy) module builds one WAF for each distinct `directives` text. Domains with identical text share one compiled rule set, domains with different text each get their own. A compiled CRS is about 3 MB of Go heap, and parsing it is the slowest part of Caddy's start and reload.

So the question was how many distinct texts there are. On the test server, comparing the blocks of all domain configs gave 25 distinct sets for 25 domains. Every domain had its own WAF, although most of them used the default rules.

The only difference was the `SecAuditLog` line, which put each domain's log in its own file. Taking that line out of the comparison left:

| Server | Domains with WAF | Distinct WAF configs | Without the log line |
|---|---|---|---|
| Test server | 25 | 25 | 5 |
| Production 1 | 61 | 61 | 8 |
| Production 2 | 37 | 38 | 6 |

The remaining differences are real: domains that turned the engine off or to detection only, disabled some rules, picked a paranoia level or an application profile (WordPress, Nextcloud, Drupal). Those still get their own WAF, and that is fine.

## One log for all domains

Every Coraza audit log entry already has the domain in it: `transaction.server_id` is the request's host, without the port. So all domains can write to the same file, `/var/log/caddy/coraza_waf/all.log`, and the panel picks a domain's entries by that field:

```bash
jq -c 'select(.transaction.server_id == "example.com" or .transaction.server_id == "www.example.com")
  | {time: .transaction.timestamp, uri: .transaction.request.uri, blocked: .transaction.is_interrupted}' \
  /var/log/caddy/coraza_waf/all.log
```

```
{"time":"2026/12/16 15:36:37","uri":"/?q=<script>alert(3)</script>","blocked":true}
{"time":"2026/12/16 15:36:37","uri":"/.env","blocked":true}
```

The rest was making everything that read the per-domain files read the shared one instead:

- The firewall pages in OpenPanel and OpenAdmin read the shared log backwards in 64 KB blocks and stop once they have enough entries, so a big log doesn't slow the page down. OpenAdmin reads it once for all domains, not once per domain.
- Deleting a domain or a user removes their entries from the shared log in place, so Caddy, which keeps the file open in append mode, keeps writing to the same file.
- Backups and account transfers pull a domain's entries out into its own file, the same format as before, so a restore on an older server still works.
- Old `<domain>.log` files are still read, so nothing that was logged before the update disappears.

## Sorted rule IDs

There was a smaller source of different texts too. When a user disables rules, the panel writes them as `SecRuleRemoveById 007 942550 933150`, in the order they were clicked. Two domains with the same three rules disabled in a different order got two WAFs. The IDs are now written sorted, so they produce the same text.

This also fixed a bug. Rule IDs written on their own `SecRuleRemoveById` lines, by hand or by older versions, didn't show in the panel and were enabled again on the next save. Now all lines are read and merged into one.

## How I measured

Go doesn't give freed memory back to the system right away. A Caddy that has been running for days and reloaded many times still holds the memory of its old configs, so its RSS says little about the current config. Instead I started a fresh, throwaway Caddy container next to the real one:

- the same image and the server's real Caddyfile and domain configs, mounted read-only;
- its own network namespace, `auto_https off` and logs to a temporary folder, so it doesn't touch the real sites or certificates;
- RSS read from `/proc/<pid>/status` and heap from Caddy's `/debug/vars`, 20 seconds after start, two runs;
- start time measured until the admin API answers, and reload time with `caddy reload`.

I ran it before and after the change on each server, with zero errors in both cases.

| Server | RSS before | RSS after | Heap before | Heap after | Start before | Start after |
|---|---|---|---|---|---|---|
| Test server, 25 domains | 172 MB | 109 MB | 111 to 124 MB | 51 to 61 MB | 1.4 s | 0.83 s |
| Production 1, 61 domains | 301 MB | 122 MB | 187 to 245 MB | 63 to 68 MB | 4.2 to 5.4 s | 2.1 to 2.4 s |
| Production 2, 37 domains | 213 to 225 MB | 113 to 116 MB | 145 to 170 MB | 39 to 49 MB | 1.2 to 1.6 s | 0.75 to 0.88 s |

![Bar chart of the start time of a fresh Caddy process, before and after: test server 1.42 to 0.83 seconds, production server 1 from 4.77 to 2.22 seconds, production server 2 from 1.36 to 0.81 seconds](/blog/media/2026/12/coraza-caddy-start.png)

Both production servers have 18 vCPU and 94 GB of RAM and run Ubuntu with Caddy 2.11 and CRS 4. The first one is busy, about 60 sites with real traffic, so its times include a loaded CPU.

Per request, nothing changed. The rules are the same, so a blocked request is still blocked and an allowed one still allowed. I checked that with the same attack requests before and after (403 for both), and by comparing the HTTP status of every site on both servers before and after the reload. They were identical.

## The 5 GB that wasn't the firewall

The running Caddy on production 2 had an RSS of 5.2 GB, while a fresh one with the same configs started at 115 MB. The firewall couldn't explain that, so I took a heap profile from the live process. Caddy serves pprof on its admin endpoint, so this needs no restart:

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

3.3 GB of the 3.7 GB heap were Prometheus metrics, and `-top -cum` showed who made them: `caddy-ratelimit.(*metricsCollector).recordProcessTimePerKey`. The [rate limit plugin](https://github.com/mholt/caddy-ratelimit) records a histogram and two counters for every zone and **key**. OpenPanel's per-visitor limit uses the visitor's IP as the key, so every IP that ever visited any site got its own metric series, and the plugin never removes them. The rate limiter itself forgets an IP once its window has passed, but the metric series stay until Caddy restarts.

I reproduced it on the test server with a small Caddy that has one rate limit zone keyed by IP, and sent 30,000 requests from different IPs:

| | Live heap before | Live heap after 30,000 IPs | Metric series |
|---|---|---|---|
| Metrics on (the default) | 4 MB | 58 MB | 30,002 |
| `disable_metrics` | 4 MB | 5 MB | 0 |

Live heap is measured after a forced garbage collection, two minutes after the last request, when the rate limit window had long passed. That is about 1.8 KB per visitor IP that never goes away. At that rate the 3.3 GB on production 2 is somewhere around 1.8 million keys, collected over weeks without a restart.

The plugin has an option for this, `disable_metrics`, and OpenPanel doesn't read these metrics anyway, so it now sets it in both rate limit snippets:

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

The limits themselves work the same. Only the per-key statistics are gone.

## Updating existing servers

OpenPanel 2.0.36 makes these changes on existing servers during the update:

- it moves every domain's `SecAuditLog` to `all.log` and merges and sorts the `SecRuleRemoveById` lines, in the domain configs and in the template for new domains;
- it adds `disable_metrics` to the rate limit snippets;
- it backs up the files first, checks the result with `caddy validate` and puts the old files back if Caddy doesn't accept it.

It doesn't reload or restart anything. Caddy picks the new configs up on its next reload, which happens on the next domain change. To get the memory back right away, restart Caddy once:

```bash
podman restart caddy
```

A reload is not enough for the memory that is already used, because the old metric series and the old WAFs stay in the process until it exits.

## Check it on your server

To see how many different firewall configs your Caddy builds, compare the `directives` blocks of all domains:

```bash
cd /etc/openpanel/caddy/domains
awk '/directives `/{f=1; b=""; next} f && /^[ \t]*`/{f=0; print b; next} f{gsub(/^[ \t]+/, ""); b = b "|" $0}' *.conf \
  | sort | uniq -c | sort -rn
```

Each line of the output is one WAF in memory, and the number in front is how many domains share it. If you see as many lines as domains, check whether one line (like a log path) is what makes them different.

To see whether the rate limit metrics are growing on your Caddy, count the series:

```bash
podman exec caddy wget -qO- http://127.0.0.1:2019/metrics | grep -c '^caddy_rate_limit_process_time_seconds_count'
```

Anything close to the number of visitors means they are on.
