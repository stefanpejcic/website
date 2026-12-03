---
title: "What does kill %1 do in bash?"
description: "kill %1 sends a signal to job number 1 of your shell, not to process ID 1. How bash job control works and how to list jobs with the jobs command."
date: "2021-02-19T20:38:39+00:00"
updated: "2021-03-06T07:46:44+00:00"
categories: ["linux"]
tags: ["Bash scripting"]
image: "/blog/media/2021/02/Screenshot-13.png"
---

It means to kill *job* number 1, not *process* number one.

```
$ kill %1
```

Jobs can be listed with the `jobs` command.

More broadly, it relates to whichever shell you are using, and the syntax could differ from shell to shell.

Using the bash shell, a user can have several processes (jobs) executing simultaneously, whose parent process is the shell you are using. Google bash job control basics

The builtin [kill command](https://man7.org/linux/man-pages/man1/kill.1.html) is used to send a signal to one of those job pipelines. If the specific signal is not specified, SIGTERM is used, which typically ends (kills) the job, hence the name kill. But any signal can be specified some of which might somehow reset the process or cause non-killing behavior.

Finally, the %1 is one way (of many!) of specifying which job you wish to send the signal to. %1 refers to the job on top of the stack of background jobs.
