---
title: "Count and list all users on cPanel, Plesk, CyberPanel, DirectAdmin or OpenPanel"
seo_title: "Count and list users on cPanel, Plesk, DirectAdmin, OpenPanel"
description: "One-line commands to count and list all hosting accounts on cPanel, Plesk, DirectAdmin, CyberPanel and OpenPanel servers, run as root over SSH."
date: "2023-04-29T15:10:03+00:00"
updated: "2026-12-03T15:00:00+01:00"
categories: ["cp", "openpanel", "aapanel", "cyberpanel", "directadmin", "plesk"]
tags: ["Bash scripting"]
image: "/blog/media/2023/04/chrome_9h5zFZbRwx.png"
---

## cPanel

To count users, run the following command:

```
grep -Po '^(?<!#)\s\w+\s(?=:)' /etc/userplans | wc -l
```

Also, it may be useful to list users. To do so, run the following command:

```
cut -d":" -f1 /etc/userplans | sort -n | uniq
```

---

## Plesk

To count users, run the following command:

```
plesk db "SELECT COUNT(DISTINCT cl_id) FROM domains"
```

---

## DirectAdmin

To count users, run the following command:

```
cut -d":" -f2 /etc/virtual/domainowners | sort -n | uniq | wc -l
```

Also, it may be useful to list users. To do so, run the following command:

```
cut -d":" -f2 /etc/virtual/domainowners | sort -n | uniq
```

---

## CyberPanel

CyberPanel creates a Linux user for every website, so the accounts are the users in `/etc/passwd` with a UID of 1000 or higher (system accounts are below 1000, and `nobody` is 65534).

To count users, run the following command:

```
awk -F: '$3 >= 1000 && $3 != 65534' /etc/passwd | wc -l
```

To list them:

```
awk -F: '$3 >= 1000 && $3 != 65534 {print $1}' /etc/passwd | sort
```

---

## OpenPanel

OpenPanel keeps its users in its own database, so use OpenCLI.

To count users, run the following command:

```
opencli user-list --total
```

To list users with their plan, email, domains count and resource usage:

```
opencli user-list
```

For only the usernames, use the JSON output:

```
opencli user-list --json | jq -r '.data[].username'
```

Suspended accounts are listed with a `SUSPENDED_` prefix in the username.
