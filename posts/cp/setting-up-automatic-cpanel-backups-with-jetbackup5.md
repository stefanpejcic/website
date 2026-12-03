---
title: "Automatic cPanel backups with JetBackup 5 to an SSH destination"
description: "Install JetBackup 5 on cPanel, add a remote SSH destination and schedule daily backups, then limit CPU and IO and fix the PostgreSQL config it needs."
date: "2022-12-03T11:38:29+00:00"
updated: "2022-12-09T16:21:16+00:00"
categories: ["cp"]
tags: ["Backups", "SSH", "JetBackup"]
image: "/blog/media/2022/11/image-21.png"
---

In this guide, I will be setting JetBackup5 on a new server, with a remote (SSH) destination, and scheduling daily cPanel backups.

The following should be already created:

- JetBackup5 license is activated for the server IP
- SSH account created on the remote destination server

---

## Install JetBackup5

Enable the JetApps repository:

```
bash <(curl -LSs http://repo.jetlicense.com/static/install)
```

Install JetBackup 5 on cPanel server:

```
jetapps --install jetbackup5-cpanel stable
```

![](/blog/media/2022/11/image-31.png)

Navigate to **WHM &gt; JetBackup5** and accept the license:

![](/blog/media/2022/11/image-32-1024x517.png)

Select **New installation**, then **OK**, and finally **Finish** button.

![](/blog/media/2022/11/image-33-1024x517.png)

---

## Enable SSH plugin

In JetBackup5 you need first to install a plugin to use SSH as remote destination.

From **WHM &gt; JetBackup &gt;Plugins** click on **Available plugins**.

![](/blog/media/2022/11/image-22-1024x697.png)

Find the SSL plugin and click on **Install**, then **OK**

![](/blog/media/2022/11/image-23-1024x464.png)

then on Enable plugin.

![](/blog/media/2022/11/image-24-1024x455.png)

Now that the SSH plugin is active, We can add our destination server.

---

## Create a new SSH destination

From JetBackup click on **Destinations** and **Create a New Destination**.

![](/blog/media/2022/11/image-25.png)

Set destination type to SSH

![](/blog/media/2022/11/image-26.png)

Fill in the server name:

![](/blog/media/2022/11/image-27.png)

If you will be storing backups on this remote server from multiple servers, set also the directory:

![](/blog/media/2022/11/image-28.png)

Then fill in the SSH login details:

![](/blog/media/2022/11/image-29.png)

I recommend creating a new SSH user that will be used exclusively for backups. Also for authentication, I recommend using a private key.

Save the settings and the new destination will be validated:

![](/blog/media/2022/11/image-30-1024x405.png)

---

## Create a new Backup job

After the destination is added, We can create a new backup job to enable automatic backups.

Create a new Backup Job and set the following:

- Name for the destination
- Destination: Newly created SSH remote destination

![](/blog/media/2022/11/image-38.png)

Create a new Account filter to exclude suspended accounts:

![](/blog/media/2022/11/image-36.png)

I also recommend excluding archives, cache, and backup directories:

![](/blog/media/2022/11/image-37.png)

Click on Insert Multiple and just paste these files:

```
/tmp/*
/.cpanel/*
*/error_log*
/public_ftp/*
*/*.log*
backup-*.tar.gz
cpmove-*.tar.gz
site-*.tar.gz
public_html/cache/*
softaculous_backups/*
*/wp-content/cache/*
/wp-content/backups/*
/wp-content/updraft/*
/wp-content/ai1wm-backups/*
```

and set the Schedule, in this example, I will set the backups to run daily and save up to 8 backups for each account.

![](/blog/media/2022/11/image-39.png)

---

## Additional Recommended Jetbackup5 settings

Here are a few recommended JetBackup5 settings:

### Change JetbaCkup5 folders

I recommend changing the JetBackup5 **Workspace** and **Downloads**directories (that jb5 uses to download and create backups) to something other than /usr – in most cases you should use /home

First copy the current folders:

```
cp -a /usr/local/jetapps/usr/jetbackup/workspace /home/backupjb
cp -a /usr/local/jetapps/usr/jetbackup/downloads /home/downloadjb
```

Then navigate to Settings &gt; General and change them both:

![](/blog/media/2022/11/image-40-1024x523.png)

to

![](/blog/media/2022/11/image-41.png)

then save the settings.

---

### Limit CPU and IO usage

It is possible that Jetbackup uses all available resources if not limited, so make sure to limit CPU and IO usage accordingly to your server hardware:

![](/blog/media/2022/11/image-42-1024x507.png)

---

### Change Postgre Configuration

To avoid errors when backing up postgre databases, you should change the default pg_hba.conf file:

```
nano /var/lib/pgsql/data/pg_hba.conf
```

and change

```
host samerole all  ::1/128      md5
```

to

```
host all all  ::1/128      md5
```

Save, then restart Postgres and JetBackup:

```
service postgresql restart
service jetbackup5d restart
```

---
