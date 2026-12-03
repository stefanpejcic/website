---
title: "⚠️ SQL server: Terminate database connections"
description: "Each application taht uses your SQL Server database creates a connection on the database and this connection continues unless the session is killed or…"
date: "2021-02-13T14:47:25+00:00"
updated: "2021-03-06T08:50:19+00:00"
categories: ["db", "ms-sql"]
tags: ["SQL Server 2008 R2", "SQL Server Scripts", "SQL10", "TSQL"]
image: "/blog/media/2021/02/Windows-Server-2008-Robot-Ad-Wallpapers1920x1200-2-Apps-Directories.png"
---

Each application taht uses your SQL Server database creates a connection on the database and this connection continues unless the session is killed or terminated privately within the application. A similar connection is established even for each query window in SQL Server Management Studio.

These active connections may cause us problems in many processes, especially [restoration operations](https://docs.microsoft.com/en-us/troubleshoot/sql/admin/backup-restore-operations). Looped applications can occupy our server unnecessarily. We may need to terminate it specifically.

In such cases, all connections installed in that database are terminated with the following script. It is enough to write the name of our database, and which connections we want to terminate.

```
USE master
DECLARE @dbname sysname
SET @dbname = '<dbnamehere>'
DECLARE @spid int
SELECT @spid = min (spid) from master.dbo.sysprocesses where dbid = db_id (@dbname)
WHILE @spid IS NOT NULL
BEGIN
EXECUTE ('KILL' + @spid)
SELECT @spid = min (spid) from master.dbo.sysprocesses where dbid = db_id (@dbname) AND spid> @spid
END
```

Hopefully it benefits your business…
