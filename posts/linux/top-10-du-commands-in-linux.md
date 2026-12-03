---
title: "10 du commands to check disk usage on Linux"
description: "Ten du commands for finding what fills your disk: human-readable sizes, folder totals, sorting by size or date, the top 5 largest files and exclusions."
date: "2021-07-07T18:22:54+00:00"
categories: ["linux"]
image: "/blog/media/2021/07/du9.png"
tags: ["Disk space & inodes"]
---

Here are my top 10 du commands with examples:

## Disk usage for all files in dir

This is the most basic usage of the du command:

```
du /path/to/folder
```

![](/blog/media/2021/07/du1.png)

## Human Readable format

By default du command prints size in Disk Blocks, to use human-readable format (KB, MB, GB, etc.) use the **-h** or **–human-readable** argument.

```
du -h /path/to/folder
```

![](/blog/media/2021/07/du2.png)

## Total size of folder

Use **-s** or **–summarize** to display only a total for each argument:

```
du -sh /path/to/folder
```

![](/blog/media/2021/07/du3.png)

## No disk usage for subfolders

print the total for a directory

```
du --max-depth 1
```

or

```
du -d 1
```

![](/blog/media/2021/07/du4.png)

## Sort by modification date

Show time of the last modification of any file in the directory, or any of its subdirectories

```
du -ha --time /path/to/folder
```

![](/blog/media/2021/07/du5.png)

## Sort by size

```
du -d 1 | sort -n -r
```

![](/blog/media/2021/07/du6.png)

## Top 5 files/folders by disk size

```
du -a /path/to/folder | sort -n -r | head -n 5
```

![](/blog/media/2021/07/du7.png)

## Top 5 files by disk size

```
find /path/to/folder -type f -printf "%s %p\n" | sort -rn | head -n 5
```

![](/blog/media/2021/07/du8.png)

## Exclude .txt files

```
du -ah --exclude="*.txt" /path/to/folder
```

![](/blog/media/2021/07/du9.png)
