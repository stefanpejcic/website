---
title: "See who is logged in on Linux: whoami, who, w and id"
description: "See who is logged in on Linux with who and w, which user you are with whoami and id, earlier logins with last, and how to log out another user."
date: "2020-01-01T10:03:00+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["linux"]
tags: ["SSH"]
image: "/blog/media/2022/01/whoami.png"
---

To see who is logged in on a Linux server, run `w` or `who`. To see which user you are, run `whoami`.

| Command | What it shows |
| --- | --- |
| `whoami` | your current user |
| `who` | logged in users, their terminal, login time and IP address |
| `w` | the same, plus what each user is running |
| `id` | user ID, group ID and all groups of a user |
| `last` | earlier logins |

## whoami

This prints the user your commands run as. After `sudo -i` or `su` it prints the new user, not the one you logged in with. For that one use `logname`.

```
whoami
```

![](/blog/media/2022/01/image-10.png)

Here the username is ‘stefan’.

---

## who

This lists the users who are logged in to the system. The same user appears more than once if they have several SSH connections open.

```
who
```

![](/blog/media/2022/01/image-11.png)

---

## w

This shows the logged in users and what they are doing. The **IDLE** column is how long ago they last typed something, and **WHAT** is the command they are running.

```
w
```

![](/blog/media/2022/01/image-12.png)

---

## id

This shows your user ID, primary group ID and the groups you are in. For another user add the name:

```
id USERNAME
```

![](/blog/media/2022/01/image-13.png)

---

## last

`who` and `w` show only who is logged in now. For earlier logins use:

```
last -n 20
```

## Log out another user

Find their terminal in the `who` output, for example `pts/1`, and close it as root:

```
pkill -KILL -t pts/1
```

Check first that it isn't your own terminal, you see yours with `tty`.
