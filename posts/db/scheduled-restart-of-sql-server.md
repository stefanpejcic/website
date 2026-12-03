---
title: "Scheduled restart of SQL Server with a batch file"
description: "SQL Server keeps taking more memory, which is normal. A small batch file and Windows Task Scheduler restart SQL Server and SQL Agent during off-hours."
date: "2021-02-23T14:55:00+00:00"
updated: "2021-03-06T08:48:02+00:00"
categories: ["db", "ms-sql"]
tags: ["Windows"]
image: "/blog/media/2021/02/SQL-Server-2016-release-What-new-does-it-have-to-offer-Analytics-....png"
---

As you may notice, Microsoft SQL Server will gradually consume more and more memory after it starts…Most people (myself included) will wonder if this means that there are memory leaks or unclosed connections.  While you should [make sure to close all unused connections](/blog/db/sql-server-terminate-database-connections/), this is actually normal behavior — just check the Microsoft knowledge base [#321363](https://support.microsoft.com/en-us/topic/how-to-adjust-memory-usage-by-using-configuration-options-in-sql-server-d82cc37a-489d-b15f-7166-9a58044ebf5f).

While there are a variety of memory configuration options, I have a nice bandaid fix: restart SQL server during off-hours.  Simply make a .bat file with the code below and use windows scheduler to run the file when traffic is low:

```
@ECHO OFF
NET STOP SQLSERVERAGENT
NET STOP MSSQLSERVER
NET START MSSQLSERVER
NET START SQLSERVERAGENT
```
