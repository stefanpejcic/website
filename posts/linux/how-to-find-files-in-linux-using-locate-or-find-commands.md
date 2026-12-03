---
title: "How to find files in Linux using locate or find commands"
description: "In Linux, there are a variety of commands to locate files, each with its own set of advantages and disadvantages. Some are only available in certain…"
date: "2022-05-31T12:31:00+00:00"
updated: "2022-04-26T12:32:08+00:00"
categories: ["linux"]
tags: ["command", "find", "locate"]
image: "/blog/media/2022/04/find-locate-linux.png"
---

In Linux, there are a variety of commands to locate files, each with its own set of advantages and disadvantages. Some are only available in certain distributions, and others are not installed by default.

Let’s start with the quickest approach to find files with **locate**, and then go on to **find**: a very powerful application that is available in virtually all Linux distributions to help users in finding files.

---

## locate

<table><tbody><tr><td>Usage</td><td>locate &lt;what you are looking for&gt;</td></tr><tr><td>Advantages</td><td>Looks through a database, therefore, is really fast</td></tr><tr><td>Disadvantages</td><td>the database has to be updated in order to find new files</td></tr></tbody></table>

Install:

```
yum install mlocate
```

Then update the database with the command:

```
sudo updatedb && locate -e bench-repo
```

Otherwise you will get an error: *locate: can not stat () `/var/lib/mlocate/mlocate.db’: No such file or directory*

Example:

```
locate whois
```

![](/blog/media/2022/04/image-114.png)

---

## find

<table><tbody><tr><td>Usage</td><td>find &lt;path&gt; -name “&lt;what you are looking for&gt;”</td></tr><tr><td>Advantages</td><td>No database to use and has lots of advanced features</td></tr><tr><td>Disadvantages</td><td>Can be slow and requires more typing even for a simple search</td></tr></tbody></table>

Example:

Search for exact matches of “whois”

```
find / -name "whois"
```

Search for files that have “whois” in their name

```
find / -name "*whois*"
```

![](/blog/media/2022/04/image-115.png)

---

Both of the above methods used for finding files in Linux can have many parameters. You can read the [man page of locate](https://man7.org/linux/man-pages/man1/locate.1.html) or [man page for find](https://man7.org/linux/man-pages/man1/find.1.html) to read more ways to run the commands to find files.
