---
title: "Change the PostgreSQL superuser password on Windows and Linux"
description: "Reset the postgres superuser password on Windows 10 from the command line or Computer Management, and on Linux with psql and the \\password command."
date: "2021-01-03T09:44:37+00:00"
updated: "2021-03-06T07:38:15+00:00"
categories: ["postgresql"]
image: "/blog/media/2021/01/postgre.jpg"
---

Here is how to change postgresql superuser password on windows 10.

From the terminal:

```
net user postgres postgres
```

From the UI:

- Right Click on My Computer
- Select Manage
- Click on local users and groups
- Then users
- Right-click on the username
- Select Set Password

## Change PostgreSQL superuser password on Linux

Become the “postgres” system user (either via the root user, sudo or through SSH public key authentication) then connect to the local server using “psql”.

```
sudo -u postgres psql
```

You will see *postgres=#* in reply of command prompt write *\password* an press enter

Enter your new password here and confirm it.

```
postgres=# \password
Enter new password:
Enter it again:
postgres=#
```

Once you have followed these steps your password will be changed successfully.
