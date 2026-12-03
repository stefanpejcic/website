---
title: "4 commands to identify a logged user account in Linux"
description: "If multiple users use a single system, then everyone may have their own user account. At this time, it will be helpful to know who is logged in and the user…"
date: "2020-01-01T10:03:00+00:00"
updated: "2022-01-01T10:11:23+00:00"
categories: ["linux"]
image: "/blog/media/2022/01/whoami.png"
---

Into this tutorial we will learn how to identify a user account or who is logged into system with commands like who or who am i.

If multiple users use a single system, then everyone may have their own user account. At this time, it will be helpful to know who is logged in and the user account details.

## whoami

To know about the system’s username use the following command.

```
whoami
```

![](/blog/media/2022/01/image-10.png)

Check into the above table , ‘stefan’ is our system username.

---

## who

To check the information about the users logged on to the system use the following command.

```
who
```

![](/blog/media/2022/01/image-11.png)

---

## w

Using this command we can see about the users who are logged in and what are they doing.

![](/blog/media/2022/01/image-12.png)

---

## id

This command used for to check your user id, primary group id, and a list of groups that belongs to that user.

![](/blog/media/2022/01/image-13.png)
