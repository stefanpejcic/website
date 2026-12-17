---
title: "phpMyAdmin vs Gavran: a lightweight phpMyAdmin and pgAdmin alternative"
description: "phpMyAdmin, pgAdmin, Adminer and Gavran side by side: how each is built, features, memory and speed on the same MySQL and PostgreSQL server, with the benchmark scripts."
date: "2026-12-17T15:00:00+01:00"
categories: ["mysql", "postgresql", "docker"]
tags: ["phpMyAdmin", "MySQL", "MariaDB", "cPanel"]
image: "/blog/media/2026/12/gavran-mysql-table.jpg"
---

phpMyAdmin is the database client almost every hosting server ships with, and pgAdmin is its counterpart for PostgreSQL. Gavran is a new open-source web client for MySQL, MariaDB and PostgreSQL written in Go. This post compares them: how they are built, what each does well, and how they performed on the same server and the same 10-million-row table.

> **Disclaimer:** I made Gavran, so read this comparison with that in mind. All numbers below come from a benchmark you can run yourself: the scripts are public and linked further down.

## What phpMyAdmin and pgAdmin are

[phpMyAdmin](https://www.phpmyadmin.net/) is a PHP application for managing MySQL and MariaDB from the browser, around since 1998. It needs a web server with PHP, and some of its features (bookmarks, change tracking, the designer's saved layouts) need a configuration database of its own. cPanel, Plesk, DirectAdmin and most other panels include it.

[pgAdmin](https://www.pgadmin.org/) is the full administration tool for PostgreSQL, written in Python. In server mode it keeps its own user accounts, saved servers and settings in a database of its own.

I have fixed phpMyAdmin on this blog many times:

- [phpMyAdmin doesn't show all databases in cPanel](/blog/cp/phpmyadmin-doesnt-show-all-databases-in-cpanel/)
- [Increase the phpMyAdmin upload limit in cPanel](/blog/cp/cpanel-increase-phpmyadmin-upload-limit/)
- [phpMyAdmin: Access denied for user](/blog/cp/phpmyadmin-access-denied-for-user-x-localhost/)
- [phpMyAdmin: Cannot start session without errors](/blog/cp/phpmyadmin-cannot-start-session-without-errors/)

## What Gavran is

[Gavran](https://github.com/stefanpejcic/Gavran) is a free, self-hosted web client for MySQL, MariaDB and PostgreSQL, written in Go and licensed under GPL-3.0. The name is Serbian for *raven*. It is a sister project of [Golub](/blog/linux/roundcube-vs-golub-open-source-webmail-compared/), the webmail I compared with Roundcube.

![Gavran showing the rows of a MySQL table, with sorting, filters and inline editing](/blog/media/2026/12/gavran-mysql-table.jpg)

It runs as one 7 MB container with no PHP, no web server and no database of its own. The session lives in an encrypted cookie, and query history and saved queries stay in the browser. Every query runs as the user's own MySQL account or PostgreSQL role, so the database server's grants are the only limit: Gavran adds no access of its own.

What it has built in:

- browse, filter, sort and edit rows in place, with foreign keys picked from a list
- an SQL editor with autocomplete, several statements at once, EXPLAIN, history and charts
- tables, columns, indexes, foreign keys and views, and on MySQL routines, triggers, events and partitions
- a designer and a visual query builder
- streamed import and export (SQL, CSV, JSON, Markdown, Excel), so a dump of any size takes a few megabytes of memory
- MySQL accounts and PostgreSQL roles with privileges, server status, sessions and replication
- a confirmation with the exact SQL before `DROP`, `TRUNCATE`, or `DELETE` and `UPDATE` without `WHERE`
- single sign-on from a control panel with temporary database users, a cPanel plugin, and a module in [OpenPanel](https://openpanel.com)

You can try it in the [live demo](https://stefanpejcic.github.io/gavran-demo/): pick MySQL or PostgreSQL at sign-in. The PostgreSQL side is a real PostgreSQL running in your browser as WebAssembly, so everything you try there works.

![The Gavran SQL editor on PostgreSQL, with a query on jsonb and arrays and an UPDATE with RETURNING](/blog/media/2026/12/gavran-postgresql-sql-editor.jpg)

![The Gavran designer showing the tables of a database and the foreign keys between them](/blog/media/2026/12/gavran-designer.jpg)

## How they differ

| | phpMyAdmin | pgAdmin | Gavran |
|---|---|---|---|
| Language | PHP | Python | Go, one binary |
| Databases | MySQL, MariaDB | PostgreSQL | MySQL, MariaDB, PostgreSQL |
| Needs | Web server, PHP | Python, its own database | Nothing but the database server |
| Sign in | Database account | Its own account, then each server | Database account or role |
| State on the server | PHP sessions, optional database | Its own database and files | None |
| Large exports | Limited by PHP's time and memory limits | `pg_dump` | Streamed, constant memory |
| In hosting panels | Default almost everywhere | Rarely | cPanel plugin, OpenPanel module |

phpMyAdmin's advantage is that it is everywhere and has an answer for almost everything: change tracking, many export formats, and translations into dozens of languages. pgAdmin goes deeper into PostgreSQL than Gavran does: a function debugger, graphical EXPLAIN and full backups with `pg_dump`.

Gavran's advantage is how little it needs. There is no PHP version to keep up with, no `upload_max_filesize` to raise for a big import, no configuration database, and an upgrade is pulling a new image.

## Benchmark on MySQL: phpMyAdmin, Adminer and Gavran

All three clients read the same MySQL 8.4 on the same server: a table of 10,000,000 rows (about 1 GB) and a small table of 5 rows. These numbers are from the [Gavran benchmark](https://github.com/stefanpejcic/Gavran#benchmarks).

| | Gavran 0.1.0 | phpMyAdmin 5.2.3 | Adminer 6.3.1 |
|---|---|---|---|
| Image download (amd64) | **5.8 MB** | 197 MB | 54.3 MB |
| Image unpacked | **14.3 MB** | 589 MB | 175 MB |
| RAM at idle | **3.6 MB** | 26 MB | 22 MB |
| Peak RAM, 10 users | **10 MB** | 104 MB | 26 MB |
| First 50 rows of the 10M-row table, 10 users | **313 req/s**, 31 ms | 45 req/s, 218 ms | 50 req/s, 197 ms |
| SQL export of the 10M-row table | **27 s**, 16 MB RAM | stopped after 600 s | 106 s, 33 MB RAM |
| Login page download | 227 KB | 505 KB | **23 KB** |
| Sign in to the start page | 143 ms | 243 ms | **130 ms** |
| Open the 10M-row table | 105 ms | 394 ms | **71 ms** |

The export row is the one I see most in support tickets. phpMyAdmin's default time limit ended the export at row 6,998,443 with "Maximum execution time of 600 seconds exceeded" written into the file, so the dump looked complete until someone tried to restore it. Gavran writes rows as it reads them, so the same dump took 27 seconds and 16 MB of memory.

Gavran 0.2.0, the first release with PostgreSQL, is 6.9 MB to download.

## Benchmark on PostgreSQL: pgAdmin, Adminer, pgweb and Gavran

The same server with PostgreSQL 17: a table of 10,000,000 rows (1.4 GB on disk) and a small one. pgweb is another Go client, which only browses and runs SQL.

| | Gavran | pgAdmin 9.19 | Adminer 6.3.1 | pgweb 0.17.0 |
|---|---|---|---|---|
| Image download (amd64) | **6.8 MB** | 160 MB | 54.3 MB | 68.7 MB |
| RAM at idle | **3.3 MB** | 266 MB | 22 MB | 7.8 MB |
| Peak RAM, 10 users | **10 MB** | 316 MB | 39 MB | 15 MB |
| First page of the 10M-row table, 10 users | 418 pages/s | 14 pages/s | 20 pages/s | **1,425 pages/s** |
| SQL export of the 10M-row table | 31 s, **18 MB RAM** | **12 s**, 808 MB RAM | 102 s, 2.2 GB RAM | 20 s, 44 MB RAM |
| Sign in to the start page | 152 ms | 1,850 ms | 154 ms | **150 ms** |

pgweb is the fastest at showing rows because a page is one query; Gavran also reads the table's columns, keys and row count, so every page can be edited in place. pgAdmin and pgweb export with `pg_dump`, which writes faster `COPY` blocks, while Gavran and Adminer write `INSERT` statements. Adminer read the whole result into memory first, which is where its 2.2 GB went.

## How the benchmark was done

- **Server:** a 4-core VPS with 9 GB of RAM that also runs other services; MySQL 8.4.13 on 3 December 2026 and PostgreSQL 17.12 on 7 December 2026.
- **Clients:** each one's official Docker image with its defaults: phpMyAdmin on Apache with mod_php, Adminer on PHP's own web server, pgAdmin in server mode, pgweb with `--sessions`. On PostgreSQL, Gavran was built from `main` before 0.2.0.
- **Load rows:** ten sessions per client, each opening the same page 200 times one after another (ApacheBench on MySQL, a small Python driver on PostgreSQL, since pgAdmin needs several requests per page).
- **Memory:** peak RAM is the cgroup peak of the client's container; the database server is the same for all and not counted.
- **Page rows:** medians of five runs in Chromium from a workstation to the server, so they include the network.

The scripts are in [`e2e/bench`](https://github.com/stefanpejcic/Gavran/tree/main/e2e/bench) in the Gavran repository:

| File | What it does |
|---|---|
| `compose.yml`, `compose-pg.yml` | Start each client from its official image, next to MySQL or PostgreSQL |
| `load.sh`, `pg-bench.py` | Sign in ten users, load the pages, and read peak RAM |
| `export.sh` | Runs each client's own SQL export of the big table |
| `pages.mjs`, `pg-pages.mjs` | Sign in and open the big table in Chromium, recording page weight and timings |
| `pg-big.sql` | Creates the 10-million-row PostgreSQL table |

If you run it and get different numbers, open an issue on [GitHub](https://github.com/stefanpejcic/Gavran/issues).

## Try Gavran next to phpMyAdmin

Gavran only needs the address of your database server:

```yaml
services:
  gavran:
    image: ghcr.io/stefanpejcic/gavran:stable
    restart: unless-stopped
    ports:
      - "8080:8080"
    environment:
      GAVRAN_DB_HOST: db.example.internal
      # GAVRAN_DB_ENGINE: postgres      # for a PostgreSQL server
      GAVRAN_SECRET_KEY: "..."          # openssl rand -base64 32
```

Start it with `docker compose up -d`, open `http://localhost:8080` and sign in with a MySQL account or PostgreSQL role. phpMyAdmin keeps working as before; both are only clients of the same server. To offer MySQL and PostgreSQL in one sign-in form, use a list of servers instead:

```yaml
      GAVRAN_DB_MODE: list
      GAVRAN_DB_HOSTS: "MySQL=mysql.example.internal:3306,PostgreSQL=postgres://pg.example.internal:5432"
```

Put it behind HTTPS, either its own (`GAVRAN_TLS_CERT` and `GAVRAN_TLS_KEY`) or a reverse proxy. Every option is in the [Gavran documentation](https://stefanpejcic.github.io/Gavran/docs/configuration/).

### On cPanel

Install the plugin as root and Gavran shows up in cPanel's Databases section, next to phpMyAdmin and phpPgAdmin:

```
curl -fsSLO https://github.com/stefanpejcic/Gavran/releases/latest/download/gavran-linux-amd64.tar.gz
tar xzf gavran-linux-amd64.tar.gz && sh cpanel/install.sh
```

Users open it the same way as phpMyAdmin, already signed in with their cPanel session, and see only their own databases. Its settings and updates are in WHM under Plugins > Gavran.

![cPanel Databases section with Gavran next to phpMyAdmin and phpPgAdmin](/blog/media/2026/12/gavran-cpanel-databases.png)

### On OpenPanel

From OpenPanel 2.0.37, Gavran is a module: turn it on in OpenAdmin under Settings > Modules and add it to the feature sets of your plans. Users then open it from **MySQL > Gavran** and **PostgreSQL > Gavran**, inside OpenPanel on the same domain and port and without another login. See the [admin docs](https://openpanel.com/docs/admin/settings/modules/#gavran) and the [user docs](https://openpanel.com/docs/panel/mysql/gavran/).

To check that Gavran runs, open `/healthz` on its address: it reports the running version. Side-by-side pages with more detail are on the Gavran website: [vs phpMyAdmin](https://stefanpejcic.github.io/Gavran/alternatives/phpmyadmin/), [vs pgAdmin](https://stefanpejcic.github.io/Gavran/alternatives/pgadmin/), [vs Adminer](https://stefanpejcic.github.io/Gavran/alternatives/adminer/) and [vs pgweb](https://stefanpejcic.github.io/Gavran/alternatives/pgweb/).
