---
title: "Roundcube vs Golub: two open-source webmails compared"
description: "Roundcube and Golub side by side: how each is built, features, memory use and speed on the same mail server, with the benchmark method and scripts."
date: "2026-12-03T18:20:00+01:00"
categories: ["linux", "docker", "cp"]
tags: ["Roundcube", "Email", "cPanel"]
image: "/blog/media/2026/12/golub-webmail-inbox.jpg"
---

Roundcube is the webmail most hosting servers ship with. Golub is a newer open-source webmail written in Go. This post compares the two: how they are built, what each one does well, and how they performed on the same mailbox and server.

> **Disclaimer:** I made Golub. It is my project, so read this comparison with that in mind. All the numbers below come from a benchmark you can run yourself: the scripts are public and linked further down.

## What Roundcube is

[Roundcube](https://roundcube.net/) is a PHP webmail client that has been around since the mid-2000s. It needs a web server with PHP and a database (MySQL, PostgreSQL or SQLite) for users, settings, contacts and cache. It ships with cPanel, Plesk, CentOS Web Panel and many other hosting panels, and it has a large plugin ecosystem.

On this blog I have written about it many times, mostly fixing it:

- [Roundcube: Internal error, could not load message from server](/blog/cp/roundcube-internal-error-could-not-load-message-from-server/)
- [Add a custom message to every email footer in Roundcube](/blog/cp/add-a-custom-message-to-every-email-footer-in-roundcube/)
- [Disable multiple identities in Roundcube](/blog/cp/disable-multiple-identities-in-roundcube/)

## What Golub is

[Golub](https://golubmail.com) is a free, self-hosted webmail client written in Go, for any IMAP and SMTP server. The name is Serbian for *pigeon*, as in carrier pigeon.

![Golub webmail inbox in the light theme, with the folder list, message list and an open message](/blog/media/2026/12/golub-webmail-inbox.jpg)

It runs as one 7 MB container with no PHP, no database and no cron jobs. The session is kept in an encrypted cookie, and settings, contacts and signatures are stored in the user's own mailbox in hidden IMAP folders, so they move with the account when it is migrated to another server.

What it has built in:

- three-pane layout, light and dark theme, mobile layout and keyboard shortcuts
- folders, server-side sorting and paging, threads, search and live updates over IMAP IDLE
- contacts with groups and vCard import and export, identities, signatures and canned responses
- OpenPGP encryption and signing in the browser, compatible with Thunderbird and Mailvelope
- remote images blocked by default and loaded through a proxy, tracking pixels removed
- single sign-on from a control panel, and branding with your own name, logo and colour
- a cPanel plugin that puts Golub next to Roundcube in cPanel webmail, and it ships with [OpenPanel](https://openpanel.com)

You can try the interface in the [live demo](https://demo.golubmail.com), which runs in the browser with made-up mail.

![Golub webmail in the dark theme](/blog/media/2026/12/golub-webmail-inbox-dark.jpg)

![Writing an email in Golub with contact and group suggestions](/blog/media/2026/12/golub-webmail-compose.jpg)

## How they differ

| | Roundcube | Golub |
|---|---|---|
| Language | PHP | Go, one binary |
| Needs | Web server, PHP, a database | Nothing but the IMAP and SMTP server |
| Where user data lives | Roundcube's database | The user's own mailbox (IMAP) |
| IMAP connections | A new login on every request | One per user, kept open and reused |
| Extending it | Large plugin ecosystem | No plugins; features are built in |
| Encryption | Enigma plugin | OpenPGP built in |
| In hosting panels | Default almost everywhere | cPanel plugin, OpenPanel |

Roundcube's biggest advantage is that it has been everywhere for a long time: hosting users know it, and there is a plugin for almost anything. If you depend on a specific plugin, Roundcube is still the safer choice.

Golub's advantage is how little it needs. There is no database to back up or migrate, no PHP version to keep up with, and an upgrade is pulling a new image and restarting the container.

## Benchmark: Roundcube vs Golub

Both clients read the same mailbox on the same server: an INBOX of 21 messages and a folder of 50,000 messages. These are the Roundcube and Golub columns from the [Golub benchmark](https://github.com/stefanpejcic/Golub#benchmarks), which also covers SnappyMail and Afterlogic WebMail Lite.

| | Golub 0.3.0 | Roundcube 1.7.7 |
|---|---|---|
| Image download (amd64) | **7.1 MB** | 281 MB |
| Image unpacked | **17.7 MB** | 795 MB |
| RAM at idle | **4.6 MB** | 47 MB |
| Peak RAM, 10 users | **17 MB** | 173 MB |
| Message list, INBOX, 10 users | **502 req/s**, 19 ms | 49 req/s, 205 ms |
| Message list, 50,000 messages, 10 users | **70 req/s**, 138 ms | 23 req/s, 425 ms |
| IMAP connections for 2,000 requests | **10** | 2,000 |
| Login page download | **38 KB**, 7 requests | 331 KB, 12 requests |
| Sign in to inbox shown | **0.86 s** | 1.24 s |
| Open the 50,000-message folder | **0.22 s** | 0.31 s |
| Open a message | **0.32 s** | 0.88 s |
| Whole session download | **244 KB**, 24 requests | 382 KB, 51 requests |

The IMAP row matters most on a shared server: Roundcube connects and logs in to IMAP again on every request, so 2,000 requests meant 2,000 IMAP logins. Golub kept one connection per user open, 10 for the 10 test users. Fewer logins means less work for Dovecot and no "maximum number of connections" errors when a user has several tabs open.

## How the benchmark was done

The test ran on 27 November 2026, with Golub 0.3.0 measured again the same way on 28 November.

- **Server:** a 4-core VPS that also runs OpenPanel, with docker-mailserver 17 as the mail server.
- **Clients:** each one's official Docker image. Roundcube ran with its defaults, the `roundcube/roundcubemail:1.7.7-apache` image with SQLite, like a plain Roundcube install.
- **Mailbox:** ten test accounts, each a copy of the same mailbox, with an INBOX of 21 messages and a folder of 50,000.
- **Load rows:** each of the ten accounts sent 200 message-list requests one after another with ApacheBench. Every client asked for the same page of 50 messages, without threads. New IMAP connections were counted on the mail server.
- **Memory:** peak RAM is the cgroup peak of every container the client needs.
- **Page rows:** medians of five runs in Chromium (Playwright) over a link with about 120 ms latency, so they include the network.

The scripts are in [`e2e/bench`](https://github.com/stefanpejcic/Golub/tree/main/e2e/bench) in the Golub repository:

| File | What it does |
|---|---|
| `compose.yml` | Starts each webmail client from its official image, next to the mail server |
| `load.sh` | Signs in the ten accounts in each client, runs ApacheBench, and reads peak RAM and IMAP connections |
| `bench.mjs` | Signs in, opens the big folder and a message in Chromium, and records page weight, requests and timings |
| `sessions.mjs`, `setup-afterlogic.mjs` | Record logins and set up the clients that need it (SnappyMail, Afterlogic) |

Run the browser part from the `e2e` folder with your own client URLs:

```
E2E_PASSWORD=... node bench/bench.mjs golub=<url> roundcube=<url> runs=5
```

If you run it and get different numbers, open an issue on [GitHub](https://github.com/stefanpejcic/Golub/issues).

## Try Golub next to Roundcube

Golub needs only the address of your IMAP and SMTP server:

```yaml
services:
  golub:
    image: ghcr.io/stefanpejcic/golub:stable
    restart: unless-stopped
    ports:
      - "8080:8080"
    environment:
      GOLUB_IMAP_HOST: mail.example.com
      GOLUB_IMAP_TLS: implicit          # port 993
      GOLUB_SMTP_TLS: implicit          # port 465
      GOLUB_SECRET_KEY: "..."           # openssl rand -base64 32
```

Start it with `docker compose up -d`, open `http://localhost:8080` and sign in with a mailbox address and password. Roundcube keeps working as before, so you can use both on the same mailboxes.

On a cPanel server, install the plugin as root and Golub shows up in cPanel webmail next to Roundcube:

```
curl -fsSLO https://github.com/stefanpejcic/Golub/releases/latest/download/golub-linux-amd64.tar.gz
tar xzf golub-linux-amd64.tar.gz && sh cpanel/install.sh
```

Users then pick Roundcube or Golub on the cPanel webmail page, already signed in:

![cPanel webmail page with Roundcube and Golub side by side, each with an Open button](/blog/media/2026/12/golub-roundcube-cpanel-webmail.png)

On OpenPanel, switch the webmail client in OpenAdmin under Emails > Settings > Webmail client, or run:

```
opencli email-webmail client golub
```

![OpenPanel OpenAdmin webmail settings with Golub selected as the webmail client](/blog/media/2026/12/golub-openpanel-webmail.png)

To check that it runs, open `/healthz` on the Golub address: it reports the running version. More install options and the full side-by-side comparison are on [golubmail.com](https://golubmail.com/alternatives/roundcube/).
