---
title: "Generate a random number in a bash script"
description: "Get a random number in a bash script with $RANDOM, in a range like 1 to 100, with shuf or $SRANDOM for larger numbers, and what to use for passwords."
date: "2020-06-19T20:59:00+00:00"
updated: "2026-12-17T16:09:44+00:00"
categories: ["linux"]
image: "/blog/media/2021/02/image-1.png"
tags: ["Bash scripting"]
---

To get a random number in a bash script, use the built-in `$RANDOM` variable:

```
echo $RANDOM
```

It returns a new number from 0 to 32767 every time you use it. To save it in a variable:

```
number=$RANDOM
```

![Random numbers from $RANDOM in bash](/blog/media/2021/02/image-1.png)

## Random number in a range

From 1 to 100:

```
echo $((RANDOM % 100 + 1))
```

For any range, with `min` and `max` included:

```
min=10
max=50
echo $((RANDOM % (max - min + 1) + min))
```

## Random number with shuf

`shuf` is easier to read and isn't limited to 32767:

```
shuf -i 1-1000000 -n 1
```

`-i` is the range and `-n` is how many numbers you want. With `-n 5` you get five different numbers.

## Larger random numbers

Bash 5.1 and newer also have `$SRANDOM`, a 32-bit number from the system's random generator:

```
echo $SRANDOM
```

On an older bash this prints an empty line. Check yours with `bash --version`.

## Don't use $RANDOM for passwords

`$RANDOM` can be guessed and has only 32768 values. For passwords and tokens use:

```
openssl rand -hex 16
```

## If you get an empty line

`$RANDOM` is a bash variable and doesn't exist in `sh` on Debian and Ubuntu. Start the script with `#!/bin/bash` and run it with `bash script.sh`, not with `sh script.sh`.
