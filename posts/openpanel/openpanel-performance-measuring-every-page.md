---
title: "Making a hosting panel faster: what we found measuring every page and cron job of OpenPanel"
description: "How I timed every page and background command of OpenPanel, why most of the time went to helper processes like podman, apt and Perl, and the five fixes that cut it."
date: "2026-12-16T16:00:00+01:00"
categories: ["openpanel", "podman"]
tags: ["Cron jobs", "Logs", "Ubuntu"]
image: "/blog/media/2026/12/openpanel-optimization-slowest.png"
seo_title: "Making OpenPanel faster: measuring every page and cron job"
---

A hosting panel is mostly idle software, so its cost hides in places nobody looks: a page that waits on a helper process, a header widget that polls every 15 seconds, a cron job that runs every 5 minutes on every server. I spent a day timing every page of [OpenPanel](https://openpanel.com) (the user panel), OpenAdmin (the admin panel) and every `opencli` command they call, on one test server. The slowest page went from 9.5 seconds to under half a second, and the health check that runs from cron now uses a quarter of the CPU it did, with the same results.

All numbers are from OpenPanel 2.0.36 on a 4 vCPU, 8 GB RAM test server with Ubuntu 26.04 and podman 5.7, measured on the server itself so the network plays no part.

![Bar chart of the four slowest things found, before and after: the OpenAdmin Podman page from 9.5 to 0.47 seconds, opencli security status from 6.2 to 1.3 seconds, opencli sentinel from 3.6 to 1.65 seconds and the CrowdSec page from 0.96 to 0.57 seconds](/blog/media/2026/12/openpanel-optimization-slowest.png)

## How I measured

Three things, each with a plain tool.

**Every page.** OpenAdmin has about 150 GET routes without parameters. I took them from the router, logged in with a session cookie and requested each one twice from the server itself, so the first number includes cold caches and the second shows the steady state:

```bash
while read -r route; do
  a=$(curl -sk -o /dev/null -w '%{http_code} %{time_total}' -b "OPENADMIN=$COOKIE" "https://127.0.0.1:2087$route")
  b=$(curl -sk -o /dev/null -w '%{time_total}' -b "OPENADMIN=$COOKIE" "https://127.0.0.1:2087$route")
  echo "$a $b $route"
done < routes.txt | sort -k2 -rn | head -30
```

Routes that do something on GET (refresh, update checks, image scans) were left out. Most pages answered in under 50 ms. About fifteen didn't, and those are what this post is about.

**What a slow page runs.** A page in a hosting panel is rarely slow because of its own code, it's slow because of what it starts. Sampling the children of the panel process while one request runs shows them:

```bash
P=$(pgrep -f openadmin-amd64 | head -1)
( while [ -e /tmp/run ]; do ps -o args= --ppid "$P"; done > /tmp/children ) &
touch /tmp/run; curl -sk -o /dev/null -b "OPENADMIN=$COOKIE" https://127.0.0.1:2087/users/stefan
rm /tmp/run; wait; sort /tmp/children | uniq -c | sort -rn
```

Each line that shows up many times is a process that lived long enough to be caught many times. Then I timed those commands on their own.

**Background commands.** For cron jobs and `opencli` commands I used `/usr/bin/time`, which counts the CPU of the children too, and that matters when a command is mostly a wrapper around other programs:

```bash
/usr/bin/time -f "%e s  cpu=%U+%S  maxrss=%MKB" opencli security status --json > /dev/null
```

When the totals didn't explain the time, I built a throwaway binary that printed how long every external command and every check took, ran it once from `/root` and deleted it.

## What was slow, and why

Almost none of the time went to the panel itself. It went to helper processes started on every page view or cron run:

| Process | Time | Started by |
|---|---|---|
| `podman system df` | 8.4 s | OpenAdmin Podman page, on every load |
| `apt-get -s full-upgrade` | 5.5 s, 5 s of CPU | `opencli security status`, the Security center |
| `podman info` | 0.7 s | OpenAdmin Podman page |
| `csf --version` (starts Perl) | 0.54 s | Firewall and Onboarding pages, just to see if CSF is installed |
| `podman-compose config` (Python) | 0.35 s | Every OpenAdmin user page |
| `cscli` calls, one after another | 0.2 s each | CrowdSec page |
| `podman ps`, `podman exec` | about 50 ms and 45 MB each | OpenPanel pages that check containers |

Two more were not processes. The CPU widget in the OpenAdmin header called `time.Sleep(1 * time.Second)` between two reads of `/proc/stat` on every request, so every open tab held a request for a second every 15 seconds. And the user page asked `api.country.is` for the server IP's country on every view, to show a flag.

The fixes fall into five groups.

## 1. Read it directly instead of starting a process

The cheapest process is the one you don't start.

- OpenAdmin checked whether CSF is installed by running `csf --version`. That starts Perl, loads CSF and takes half a second. A PATH lookup answers the same question in microseconds:

  ```go
  // a PATH lookup, csf --version starts perl and takes half a second
  var firewallCommandAvailableRun = func(command string) bool {
  	_, err := exec.LookPath(command)
  	return err == nil
  }
  ```

  The Firewall page went from 490 ms to 8 ms.

- OpenPanel checked a user's containers by starting `podman ps` or `podman exec`, about 50 ms and 45 MB of memory each, sometimes several per page. It now asks the user's podman socket directly over its REST API for container status, lists and logs. Database, Cron Jobs and container pages are two to four times faster.

![Bar chart of OpenPanel page response times before and after: MySQL configuration recommendations 340 to 210 ms, the Images tile 210 to 9 ms, Cron Jobs 83 to 38 ms, the MySQL page 72 to 30 ms, database info 66 to 15 ms and container status 46 to 21 ms](/blog/media/2026/12/openpanel-optimization-openpanel-pages.png)

## 2. Cache what rarely changes, keyed on its inputs

A time based cache gives stale answers. A cache keyed on the files the answer depends on gives the same answer as running the command, it just doesn't run it when nothing changed.

`apt-get -s full-upgrade` is how `opencli security status` finds pending security updates. It spends about 5 seconds of CPU solving dependencies, every time the Security center refreshes. Its answer only changes when the package lists, the dpkg status or the apt config change, so the output is stored with the modification time and size of those paths:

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

If the first lines of the cache file match the stamp, the rest is the output. `apt update` renames new list files into place, which changes the directory's mtime, so the next check runs apt again. A failed run is never stored. I compared the result with and without the cache on the server: the same 104 security updates, the same 4 kernel packages, the same package names.

The same idea fixed the OpenAdmin user page: `podman-compose config` (Python, 0.35 s) is kept until the account's `docker-compose.yml` or the `.env` next to it changes.

Things that truly change rarely got a plain time limit instead: `podman info` for a minute, the latest version from Docker Hub for 10 minutes, and an IP's country for a day.

## 3. Run independent commands side by side

Many slow pages ran four or five commands one after another when none of them needed the others. Go makes this nearly free with `sync.WaitGroup.Go` (Go 1.25+):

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

The page now takes as long as its slowest command instead of the sum. The same change went into the CrowdSec page and `opencli crowdsec status` (status, bans, alerts and the version at once), the WAF page (eight `git rev-list` calls and the log scan), the Onboarding page, and the OpenAdmin user page with its Storage and Volumes tabs.

One detail: on the CrowdSec page the bans and alerts start together with the status call, and they get cancelled through the request context when the status says CrowdSec isn't running, so a stopped CrowdSec doesn't make the page wait on `cscli` timeouts.

![Bar chart of OpenAdmin page response times before and after: header CPU usage 1000 to 6 ms, CrowdSec 960 to 570 ms, user page 750 to 270 ms, Onboarding 710 to 300 ms, Firewall 490 to 8 ms, WAF 250 to 170 ms and Updates 180 to 7 ms](/blog/media/2026/12/openpanel-optimization-openadmin-pages.png)

## 4. Load heavy data only when someone looks at it

The OpenAdmin Podman page took 10 seconds because of one tab: *Disk usage*, which runs `podman system df`. That command walks the whole image and volume store, and it ran on every page load even though most visits never open that tab.

The tab now fetches its data when it's opened. The result is cached for 5 minutes and dropped when an image is pulled or deleted, and the command runs at idle CPU and IO priority (`nice -n19 ionice -c3`) so a disk scan never competes with websites. The page itself went from 9.5 seconds to 0.47.

The CPU widget got the same treatment in a different shape. Instead of sleeping a second per request, the handler keeps the previous `/proc/stat` sample and computes the usage since then. Only the first request, or one after a minute of silence, waits for a baseline. Requests within half a second share one result, so ten open tabs read `/proc/stat` once, not ten times.

## 5. Don't parse a whole file to find nothing

`opencli sentinel` is OpenPanel's health check: it runs from cron every 5 minutes, checks services, resources and mail, and writes notifications. It took 3.6 seconds and 4.3 seconds of CPU per run, about 52 CPU seconds an hour on an idle server.

The profile showed the external commands only explained a fraction of it. The rest was here: every check that passes calls "resolve notification" so an old alert gets marked as read, and that function read the whole notification log (1.5 MB, 3,452 JSON lines on the test server), and parsed **every line** whenever any unread entry existed. Dozens of times per run, almost always to find nothing.

A notification can only match if its line contains `"unread"` (or `"info"` for info entries), so only those lines get parsed now:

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

When something does match, the old path runs unchanged: lock, parse everything, update, write. Adding a new notification no longer parses the log at all unless there is an entry to bump. To check that the output stayed the same, I ran the old and the new binary one after the other: the same 42 lines of output (only the CPU percentage sentinel measures, which includes itself, differed), and both made the same change to the log, bumping the count of the same open alert.

![Bar chart of CPU seconds per run, before and after: opencli security status 6.7 to 2.0, opencli sentinel 4.3 to 1.0 and opencli crowdsec status 0.45 to 0.35](/blog/media/2026/12/openpanel-optimization-cpu.png)

Sentinel now takes 1.65 seconds and 1.0 second of CPU, about 12 CPU seconds an hour instead of 52. Most of the remaining wall time is a one second CPU sample, which is idle time, not work.

## One more: every response was compressed twice

Caddy sits in front of every account's web server and already compresses responses with zstd or gzip. Apache and Nginx inside the accounts compressed them too, so a CSS or JavaScript file was compressed by Apache with gzip at level 6. Caddy then saw a response that was already compressed and passed it on, so its own, cheaper zstd never got a chance.

I requested the same 143 KB CSS file through Caddy on the test server with three settings in the account's Apache:

| Apache setting | Requests per second | Apache CPU per request |
|---|---|---|
| DEFLATE level 6 (the old default) | 72 | 6.9 ms |
| DEFLATE level 1 | 129 | 3.8 ms |
| Off, Caddy compresses with zstd | 141 | 1.2 ms, plus about 2 ms in Caddy |

So compression moved to Caddy only. Apache gets `SetEnv no-gzip 1`, which also stops DEFLATE rules a user puts in `.htaccess`, and Nginx gets `gzip off`. `gzip_static` still serves prebuilt `.gz` files. The 2.0.36 update makes that edit in every account's config without restarting anything, and it applies the next time the account's web server restarts. Visitors still get compressed responses, only from Caddy.

The same round of measuring found that Caddy's own memory grew by about 3 MB for every domain with the web firewall on. That has [its own post](/blog/caddy/coraza-waf-on-caddy-memory-optimization/).

## What I left alone

Some slow things are slow because they have to be live, and caching them would change the answer:

- `opencli license info` asks the license server every time (0.2 s). A cached "valid" is not what an admin checking the license wants.
- `opencli email-setup email list` runs the mail server's own `setup` script inside its container (0.45 s), which also reads quotas from Dovecot. Copying that output format outside the container would save time and sooner or later give a different answer.
- The CSF iframe runs `csf.pl` itself, which is Perl and takes half a second. That's CSF.

Small things that came up along the way: four outbound HTTP calls in OpenAdmin (Docker Hub, GitHub, the Caddy metrics API and remote default files) used `http.Get` with no time limit, so a service that never answered kept a page loading until the server's write timeout. They now give up after 15 seconds.

## Check it on your server

After updating to 2.0.36, time the two commands that changed the most:

```bash
/usr/bin/time -f "%e s cpu=%U+%S" opencli security status --json > /dev/null
/usr/bin/time -f "%e s cpu=%U+%S" opencli sentinel > /dev/null
```

The first `security status` after an `apt update` still runs apt and takes a few seconds, the next ones should take about a second. For sentinel, expect around one second of CPU, plus whatever the mail queue and container checks take on a busy server. In OpenAdmin, *Services > Podman* should open in well under a second, and its *Disk usage* tab is the one place that is allowed to take its time.
