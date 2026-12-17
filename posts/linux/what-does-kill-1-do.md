---
title: "What does kill %1 do in bash?"
description: "kill %1 stops job number 1 of your shell, not process ID 1. See how kill %1 differs from kill 1, how to list jobs and what no such job means."
date: "2021-02-19T20:38:39+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["linux"]
tags: ["Bash scripting"]
image: "/blog/media/2021/02/Screenshot-13.png"
---

`kill %1` stops **job** number 1 of your current shell, not the **process** with ID 1. The percent sign makes the difference:

| Command | What it stops |
| --- | --- |
| `kill %1` | job 1 from the `jobs` list in this terminal |
| `kill 1` | the process with ID 1, which is init or systemd |
| `kill 1234` | the process with ID 1234 |

## Example

Start two commands in the background and list them:

```
$ sleep 50 &
$ sleep 60 &
$ jobs
[1]-  Running                 sleep 50 &
[2]+  Running                 sleep 60 &
```

The number in the brackets is the job number. Stop the first one:

```
$ kill %1
$ jobs
[2]+  Running                 sleep 60 &
```

The second job keeps its number, the jobs are not renumbered.

## Other ways to write the job

- `%2` is job number 2
- `%+` or `%%` is the current job, marked with `+` in the list
- `%-` is the previous job, marked with `-`
- `%sleep` is the job whose command starts with "sleep", if there is only one such job

The same works with `fg %1`, which brings the job back to the front, and `bg %1`, which lets a stopped job continue in the background.

## Which signal it sends

Without other options [kill](https://man7.org/linux/man-pages/man1/kill.1.html) sends SIGTERM, which asks the program to finish. If it doesn't react, `kill -9 %1` sends SIGKILL, which the program can't ignore, but it also can't save its work or delete its temporary files.

## kill: %1: no such job

Jobs belong to the shell that started them. In another terminal, or after you log out and back in, the list is empty and `%1` doesn't exist. Find the process ID and use it instead:

```
pgrep -a sleep
kill 1234
```

When a program is stuck and nothing helps, see [how to kill a program that has locked](/blog/linux/kill-a-program-that-has-locked/).
