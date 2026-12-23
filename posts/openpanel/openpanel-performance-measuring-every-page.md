---
title: "Making a hosting panel faster: what we found measuring every page and cron job of OpenPanel"
description: "I timed every page and cron job of OpenPanel. Most of the time went to commands like podman, apt and Perl. How I found the slow ones and the five fixes."
date: "2026-12-16T16:00:00+01:00"
categories: ["openpanel", "podman"]
tags: ["Cron jobs", "Logs", "Ubuntu"]
image: "/blog/media/2026/12/openpanel-optimization-slowest.png"
seo_title: "Making OpenPanel faster: measuring every page and cron job"
---

A hosting panel is rarely slow because of its own code. It is slow because of the commands it starts: `podman`, `apt`, Perl, Python. I timed every page of [OpenPanel](https://openpanel.com) and OpenAdmin and the `opencli` commands they use, and the slowest page went from 9.5 seconds to under half a second.

All numbers are from OpenPanel 2.0.36 on a test server with 4 vCPU, 8 GB RAM, Ubuntu 26.04 and podman 5.7.

![Bar chart of the four slowest things found, before and after: the OpenAdmin Podman page from 9.5 to 0.47 seconds, opencli security status from 6.2 to 1.3 seconds, opencli sentinel from 3.6 to 1.65 seconds and the CrowdSec page from 0.96 to 0.57 seconds](/blog/media/2026/12/openpanel-optimization-slowest.png)

## How to find the slow pages

Request every page twice, from the server itself. The first number is without cache, the second with it:

```bash
while read -r route; do
  a=$(curl -sk -o /dev/null -w '%{http_code} %{time_total}' -b "OPENADMIN=$COOKIE" "https://127.0.0.1:2087$route")
  b=$(curl -sk -o /dev/null -w '%{time_total}' -b "OPENADMIN=$COOKIE" "https://127.0.0.1:2087$route")
  echo "$a $b $route"
done < routes.txt | sort -k2 -rn | head -30
```

Leave out the routes that start something on GET. Of about 150 pages in OpenAdmin, some fifteen took longer than 50 ms.

Then see which commands a slow page starts:

```bash
P=$(pgrep -f openadmin-amd64 | head -1)
( while [ -e /tmp/run ]; do ps -o args= --ppid "$P"; done > /tmp/children ) &
touch /tmp/run; curl -sk -o /dev/null -b "OPENADMIN=$COOKIE" https://127.0.0.1:2087/users/stefan
rm /tmp/run; wait; sort /tmp/children | uniq -c | sort -rn
```

The ones that show up many times are the slow ones. For cron jobs use `/usr/bin/time`, it counts the CPU of the child processes too:

```bash
/usr/bin/time -f "%e s  cpu=%U+%S  maxrss=%MKB" opencli security status --json > /dev/null
```

## What was slow

| Command | Time | Started by |
|---|---|---|
| `podman system df` | 8.4 s | OpenAdmin Podman page |
| `apt-get -s full-upgrade` | 5.5 s | Security center |
| `podman info` | 0.7 s | OpenAdmin Podman page |
| `csf --version` | 0.54 s | Firewall page, only to see if CSF is installed |
| `podman-compose config` | 0.35 s | Every user page in OpenAdmin |
| `cscli`, several times | 0.2 s each | CrowdSec page |
| `podman ps`, `podman exec` | 50 ms each | OpenPanel pages that check containers |

The CPU widget in the header also waited a full second on every request, to compare two readings of `/proc/stat`. Now it compares with the previous request.

## 1. Don't start a process if you don't have to

To see if CSF is installed, we ran `csf --version`, which starts Perl. Checking if the file exists is enough, and the Firewall page went from 490 ms to 8 ms:

```go
// a PATH lookup, csf --version starts perl and takes half a second
var firewallCommandAvailableRun = func(command string) bool {
	_, err := exec.LookPath(command)
	return err == nil
}
```

For containers, OpenPanel now asks the podman socket over its API and doesn't start `podman ps`. Those pages are two to four times faster.

![Bar chart of OpenPanel page response times before and after: MySQL configuration recommendations 340 to 210 ms, the Images tile 210 to 9 ms, Cron Jobs 83 to 38 ms, the MySQL page 72 to 30 ms, database info 66 to 15 ms and container status 46 to 21 ms](/blog/media/2026/12/openpanel-optimization-openpanel-pages.png)

## 2. Cache until something changes

`apt-get -s full-upgrade` takes 5 seconds of CPU, but its answer changes only when the package lists, the installed packages or the apt config change. So we save the result together with the time and size of those paths, and run apt again only when they are different:

```go
var aptInputs = []string{
	"/var/lib/dpkg/status",
	"/var/lib/apt/lists",
	"/var/lib/apt/extended_states",
	"/etc/apt",
	"/etc/apt/sources.list",
	"/etc/apt/sources.list.d",
	"/etc/apt/preferences.d",
	"/etc/apt/apt.conf.d",
}

func aptStamp() string {
	var b strings.Builder
	for _, p := range aptInputs {
		if fi, err := os.Stat(p); err == nil {
			fmt.Fprintf(&b, "%s %d %d\n", p, fi.ModTime().UnixNano(), fi.Size())
		} else {
			fmt.Fprintf(&b, "%s -\n", p)
		}
	}
	return b.String()
}
```

The result was the same with and without the cache: 104 security updates. `podman-compose config` works the same way, it runs again only when `docker-compose.yml` or `.env` changes.

## 3. Run commands at the same time

Many pages ran four or five commands one after another, although none needed the others. In Go (1.25+) this is simple, and the page takes as long as its slowest command:

```go
var (
	info     string
	images   []podmanImageRow
	volumes  []podmanVolumeRow
	networks []podmanNetworkRow
	wg       sync.WaitGroup
)
wg.Go(func() { info = podmanInfoCache.get(podmanInfoText) })
wg.Go(func() { images = podmanListImages(podmanImageUsageCounts(p.MySQL), podmanStackImages()) })
wg.Go(func() { volumes = podmanListVolumes() })
wg.Go(func() { networks = podmanListNetworks() })
wg.Wait()
```

![Bar chart of OpenAdmin page response times before and after: header CPU usage 1000 to 6 ms, CrowdSec 960 to 570 ms, user page 750 to 270 ms, Onboarding 710 to 300 ms, Firewall 490 to 8 ms, WAF 250 to 170 ms and Updates 180 to 7 ms](/blog/media/2026/12/openpanel-optimization-openadmin-pages.png)

## 4. Load slow data only when someone opens it

The Podman page took almost 10 seconds because of one tab, *Disk usage*, which most people never open. Now it loads when you open the tab, is cached for 5 minutes and runs with low priority, so it doesn't slow down the websites.

## 5. Don't read the whole log to find nothing

`opencli sentinel` is our health check and runs from cron every 5 minutes. For every check that passed, it parsed the whole notification log, 3,452 lines of JSON, dozens of times per run. Now it parses only the lines that can match:

```go
// a status or severity value has to be in the line for match to be true
func anyLine(raw, needle string, match func(*ojson.Object) bool) bool {
	for _, l := range strings.Split(raw, "\n") {
		if !strings.Contains(l, needle) {
			continue
		}
		if o, err := ojson.ParseObject(l); err == nil && match(o) {
			return true
		}
	}
	return false
}
```

CPU time per run went from 4.3 to 1.0 seconds, with the same output.

![Bar chart of CPU seconds per run, before and after: opencli security status 6.7 to 2.0, opencli sentinel 4.3 to 1.0 and opencli crowdsec status 0.45 to 0.35](/blog/media/2026/12/openpanel-optimization-cpu.png)

## Compress responses only once

Apache and Nginx in the user accounts compressed files with gzip, although Caddy in front of them can do it cheaper with zstd. For a 143 KB CSS file:

| Apache setting | Requests per second | Apache CPU per request |
|---|---|---|
| DEFLATE level 6 (the old default) | 72 | 6.9 ms |
| DEFLATE level 1 | 129 | 3.8 ms |
| Off, Caddy uses zstd | 141 | 1.2 ms, plus about 2 ms in Caddy |

Now only Caddy compresses. I also found that Caddy used about 3 MB more for every domain with the firewall on, see [Coraza WAF on Caddy](/blog/caddy/coraza-waf-on-caddy-memory-optimization/).

## What I didn't change

- **The license check** asks our server every time. An admin who checks the license needs the current answer.
- **The email list** comes from the script of the mail server. A copy of it would be faster, but sooner or later wrong.

## Check it on your server

After the update to 2.0.36 run:

```bash
/usr/bin/time -f "%e s cpu=%U+%S" opencli security status --json > /dev/null
/usr/bin/time -f "%e s cpu=%U+%S" opencli sentinel > /dev/null
```

The first `security status` after an `apt update` still takes a few seconds, the next ones about a second. Sentinel should use around one second of CPU. In OpenAdmin, *Services > Podman* should open in under a second.
