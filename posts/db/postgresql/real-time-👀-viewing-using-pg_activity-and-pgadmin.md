---
title: "Real-time 👀 viewing using pg_activity and pgAdmin"
description: "pg_activity is a great command-line tool for PostgreSQL server activity monitoring., and we are gonna show you how to install it and use it on a Linux…"
date: "2020-07-16T06:44:33+00:00"
updated: "2020-08-06T08:05:15+00:00"
categories: ["postgresql"]
tags: ["pgAdmin", "pg_activity", "postgeSQL", "postgres", "sql"]
image: "/blog/media/2020/07/47477220-22c20c00-d7f2-11e8-9a7d-551abf2a4bfa.png"
---

[pg_activity](https://github.com/dalibo/pg_activity) is a great command-line tool for PostgreSQL server activity monitoring., and we are gonna show you how to install it and use it on a [Linux](/blog/linux/damn-small-linux-%f0%9f%96%a5%ef%b8%8f/) machine. But what happens when someone that doesn’t have access to that Linux machine, wants to monitor the Postgre activity?

Well, you have several options available, you can use a python script on the server and share the information publicly available as a flask app, or, and this is what we are going to be overviewing in this article, you can use the built-in functionality of [Pg_Admin](https://www.pgadmin.org/).

## pg_activity

As you may already know, [pg_activity](https://github.com/dalibo/pg_activity/blob/master/README.md) is a command tool for PostgreSQL server activity monitoring.

![pg_activity](/blog/media/2020/07/pg_activity_11-1024x516.png)

*pg_activity*

To install it you have to install the package `psycopg2` from `pgdg` [APT](https://wiki.postgresql.org/wiki/Apt) or [YUM](https://yum.postgresql.org/) repositories. `psycopg2` can also been installed from `pip` with `pip install psycopg2` or `pip install psycopg2-binary` for the binary version.

After downloading and extracting the zip archive from github, you can do

```
sudo python setup.py install
```

to install the pg_activity tool.

Once the tool is installed you can access it by running:

```
sudo -u postgres pg_activity -U postgres
```

https://www.youtube.com/watch?v=UkIJ5Uf1pd8

## pgAdmin + adminpack

You can also use pgAdmin to get a quick view of what is going on in the database. For better control, you need to install the `adminpack` extension in the destination database, by issuing this command:

```
CREATE EXTENSION adminpack;
```

This extension is a part of the additionally supplied modules of PostgreSQL. It provides several administration functions that PgAdmin can use in order to manage, control, and monitor a Postgres server from a remote location.

Once you have installed `adminpack`, connect to the database server; this will open a window similar to that shown in the following screenshot, reporting a general view plus information on connections, locks, and running transactions:

![pgAdmin + adminpack](/blog/media/2020/07/03.png)

*pgAdmin + adminpack*
