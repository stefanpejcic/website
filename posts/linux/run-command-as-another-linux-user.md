---
title: "Run a command as another user on Linux"
description: "Run a command as another user on Linux with sudo -u, su -c or runuser, when to use which one, and how to fix This account is currently not available."
date: "2018-03-30T21:16:00+00:00"
updated: "2026-12-17T16:09:44+00:00"
categories: ["linux"]
tags: ["Bash scripting"]
image: "/blog/media/2020/11/linux.jpg"
---

To run a command as another user on Linux, use `sudo -u`:

```
sudo -u USERNAME COMMAND
```

For example, to check which user the command runs as:

```
sudo -u bob id -un
```

```
bob
```

If you are already root, or the server has no sudo, use `su` or `runuser`.

| Command | Who can use it | Asks for a password |
| --- | --- | --- |
| `sudo -u USERNAME COMMAND` | users with sudo access | your own password |
| `su - USERNAME -c 'COMMAND'` | everyone | password of the other user, root is not asked |
| `runuser -u USERNAME -- COMMAND` | root only | no |

## sudo -u

`sudo -u` runs one command and returns you to your own shell. To get the user's full login environment (their home folder, PATH and profile), add `-i`:

```
sudo -u bob -i pwd
```

```
/home/bob
```

## su -c

Quote the whole command, otherwise `su` takes only the first word:

```
su - bob -c 'ls -la'
```

The dash loads the user's environment and moves to their home folder.

## runuser

`runuser` is made for scripts that run as root, it never asks for a password:

```
runuser -u bob -- id -un
```

With `-l` it starts a login shell, like `su -`:

```
runuser -l bob -c 'pwd'
```

## This account is currently not available

Service users such as `www-data` usually have `nologin` as their shell, so `su` fails:

```
# su web -c id
This account is currently not available.
```

Give it a shell only for that one command with `-s`:

```
su -s /bin/bash -c 'id -un' web
```

`sudo -u web COMMAND` and `runuser -u web -- COMMAND` don't need this, because they run the command without the user's shell.

## Redirects run as you, not as the other user

In this command only `echo` runs as bob, the file is opened by your own shell:

```
sudo -u bob echo test > /home/bob/file
```

Put everything in one shell that runs as the other user:

```
sudo -u bob bash -c 'echo test > /home/bob/file'
```

To see which users are logged in, read [whoami, who, w and id](/blog/linux/4-commands-to-identify-a-logged-user-account-in-linux/).
