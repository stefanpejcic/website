---
title: "Find and empty all files in the oldest subdirectory"
description: "Two find one-liners: list the oldest subdirectory inside every directory, then truncate all files in those oldest folders to free disk space at once."
date: "2023-03-14T22:42:24+00:00"
updated: "2023-02-13T23:06:15+00:00"
categories: ["linux"]
tags: ["Bash scripting", "Disk space & inodes"]
image: "/blog/media/2023/02/image-12.png"
---

![](/blog/media/2023/02/image-12.png)

This command will search for directories in the current directory and its subdirectories, find the oldest subdirectory in each directory, and display them on to screen:

```
find . -maxdepth 1 -type d -exec sh -c 'oldest_folder=$(ls -ltr "$1" | awk "/^d/ {print \$NF; exit}"); echo "$1/$oldest_folder"' sh {} \;
```

![](/blog/media/2023/02/image-13.png)

To truncate all files in those oldest subdirectories (*snap.X on the screenshot above*) use:

```
find . -mindepth 1 -type d -exec sh -c 'oldest_folder=$(ls -ltr "$1" | awk "/^d/ {print \$NF; exit}"); > "$1/$oldest_folder"/*' sh {} \;
```
