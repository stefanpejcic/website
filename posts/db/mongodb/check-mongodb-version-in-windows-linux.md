---
title: "Check the MongoDB version on Windows and Linux"
description: "Check the MongoDB server version with mongod --version or db.version(), and the shell version with mongosh, on Linux and in cmd on Windows, with the output."
date: "2020-09-08T17:51:00+00:00"
updated: "2026-12-17T16:09:44+00:00"
categories: ["mongodb"]
tags: ["Windows"]
image: "/blog/media/2020/10/mongodb-version.png"
---

To check the MongoDB server version, run `mongod --version` on the server. If you can only connect to the database, run `db.version()` in the shell instead. Both work the same on Linux and Windows.

| What you want to know | Command |
| --- | --- |
| Server version, on the server itself | `mongod --version` |
| Version of the server you are connected to | `mongosh --quiet --eval "db.version()"` |
| Version of the shell | `mongosh --version` |
| Version of the old shell, MongoDB 5.0 and older | `mongo --version` |

## Check the MongoDB version on Linux

Open the terminal and run:

```
mongod --version
```

The first line of the output is the version:

```
db version v7.0.50
```

This is the version of the installed program. If MongoDB was upgraded but not restarted, the running server can still be the old one, so ask the server itself:

```
mongosh --quiet --eval "db.version()"
```

```
7.0.50
```

If the database needs a login, or it is on another server, add the connection string:

```
mongosh "mongodb://USER@HOST:27017/admin" --quiet --eval "db.version()"
```

It asks for the password, so the password doesn't end up in your shell history.

## mongo: command not found

The old `mongo` shell was removed in MongoDB 6.0. On newer versions use `mongosh`, which is a separate program with its own version number:

```
mongosh --version
```

Don't mix the two up: `mongosh` 2.x says nothing about the version of the server.

## Check the MongoDB version in cmd on Windows

Unless you added MongoDB to the Path, use the full path to **mongod.exe**. Replace 4.4 with the folder you have in `C:\Program Files\MongoDB\Server\`:

```
"C:\Program Files\MongoDB\Server\4.4\bin\mongod.exe" --version
db version v4.4.1
git version: 876ebee8c7dd0e2d992f36a848ff4dc50ee6603e
OpenSSL version: OpenSSL 1.0.2u-fips  22 Sep 2016
allocator: tcmalloc
modules: none
build environment:
    distmod: 2008plus-ssl
    distarch: x86_64
    target_arch: x86_64
```

In PowerShell put `&` in front of the quoted path, otherwise it only prints the text back.

If MongoDB is in the Path, the short command is enough:

![mongod --version in the Windows command prompt](/blog/media/2020/10/mongodb-version.png)
