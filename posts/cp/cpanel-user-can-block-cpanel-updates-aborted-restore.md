---
title: "🚨 How a cPanel user can block cPanel updates for the whole server using JetBackup 5"
description: "One aborted JetBackup restore, started by a normal cPanel user, stopped all cPanel updates on a server for 8 days. How to find the dead session and close it."
date: "2026-12-25T01:21:29+01:00"
categories: ["cp", "security"]
tags: ["cPanel", "WHM", "JetBackup", "Backups", "Security"]
---

A normal cPanel user can stop cPanel updates for the whole server, without root access. It's enough to start a full account restore in JetBackup and abort it while cPanel's restore script is running. cPanel keeps the restore as an active transfer forever, and it doesn't update while a transfer is active.

I found it on a shared server that was still on cPanel 138.0.42, while all the others were on 138.0.46. It hadn't finished an update for 8 days, and nobody noticed.

## The error in the update log

The update starts every night as usual, but the log in `/var/cpanel/updatelogs/` ends like this:

```
W NOTE: A system upgrade was not possible due to the following blockers:
W [FATAL] - There are active transfers to this server. The system will block updates until those transfers end or a user aborts them.
```

The check itself makes sense. A restore and an update change the same services, so they shouldn't run together. The problem is that nothing was being restored.

## What happened

| When | What |
|---|---|
| Day 1, 06:48 | The user queues a full restore in JetBackup, from their own cPanel |
| 06:49:11 | JetBackup runs cPanel's `restorepkg` script as root |
| 06:49:27 | The restore is aborted at 84%: `[ERROR] Item Aborted` |
| 06:49:53 | A new restore of the same account starts, and finishes normally |
| Day 1 to 8 | Every cPanel update is blocked |

`restorepkg` writes each restore as a session in a small SQLite database. When it's killed, it can't write that it ended. cPanel then trusts that record and doesn't check whether the process still exists. The later restores of the same account finished, but they have their own sessions, so they didn't fix the first one.

## Why this is a security problem

- The user needs only their own cPanel account and permission to restore it.
- The effect isn't limited to that account: the whole server stops getting cPanel updates, including security fixes. The hourly `upcp --security` run is blocked too.
- What it held back was a security fix. The first run after I closed the session logged `An expedited security update is available: 11.138.0.46`.
- It doesn't expire. In my case it would have stayed that way until somebody looked.
- To the user it looks like a normal aborted restore, and the admin sees nothing wrong with the websites.

In my case it was an accident: the user aborted a restore and started it again. But somebody with a hacked account could do the same on purpose, to keep a server on a version with a known hole.

I saw this with JetBackup 5.4.3 on CloudLinux 9. A restore started by root that dies halfway, for example because of a reboot, should leave the same kind of record, but I haven't tested that.

## Check if your server is blocked

```bash
/usr/local/cpanel/scripts/transfer_in_progress
```

It prints `An active transfer exists.` or `An active transfer does not exist.`

If one exists, list the sessions that never ended:

```bash
sqlite3 -readonly -header /var/cpanel/transfer_sessions/whmxfer.sqlite \
  "SELECT sessionid, initiator, pid, state, starttime FROM sessions WHERE endtime IS NULL OR endtime = '';"
```

```
sessionid|initiator|pid|state|starttime
examplerresto20261217064912AbCd|restorepkg|1310782|20|2026-12-17 06:49:12
```

Now check whether that process is still alive:

```bash
ps -o pid,lstart,args -p 1310782
```

If `ps` shows a restore, leave it alone and wait for it to finish. If it shows nothing, the session is dead. The account's name is in the file names of the session's folder:

```bash
ls -A /var/cpanel/transfer_sessions/examplerresto20261217064912AbCd/
```

Before closing it, check that the account is complete, because the restore stopped halfway.

## Close the dead session

Use cPanel's own API function, not a manual change in the database:

```bash
whmapi1 abort_transfer_session transfer_session_id=examplerresto20261217064912AbCd
```

The answer should have `result: 1`. Then run the first check again:

```bash
/usr/local/cpanel/scripts/transfer_in_progress
```

```
An active transfer does not exist.
```

The next scheduled run will update normally, you don't have to start it. On my server the hourly run did it a minute later. Keep in mind that an update can restart services such as MySQL.

## Get notified next time

The server didn't tell me about this, I saw it only when I put the versions of all servers in one table. This script prints a warning when a session is older than a day and its process is gone:

```bash
#!/bin/bash
DB=/var/cpanel/transfer_sessions/whmxfer.sqlite
sqlite3 -readonly "$DB" "SELECT sessionid, pid FROM sessions
  WHERE (endtime IS NULL OR endtime = '') AND starttime < datetime('now', '-1 day');" |
while IFS='|' read -r id pid; do
  [ -d "/proc/$pid" ] || echo "$(hostname): dead transfer session $id blocks cPanel updates"
done
```

Run it once a day from root's cron. It prints nothing when all is well, so cron sends an email only when there is a problem.

It's also worth watching the date of the last finished update, because other things can block it too. The last log should end with `Completed all updates`:

```bash
grep -l "Completed all updates" $(ls -t /var/cpanel/updatelogs/update.*.log) | head -1
```

There's more about that in [how to check when the last cPanel upgrade was done](/blog/cp/check-when-the-last-cpanel-upgrade-was-done/).
