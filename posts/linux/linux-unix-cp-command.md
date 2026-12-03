---
title: "Linux cp command: syntax, options and examples"
description: "The Linux cp command explained: its syntax, the most useful options like -a, -r and --backup, and examples for copying files and whole directories."
date: "2018-04-05T18:46:00+00:00"
updated: "2021-03-06T08:02:44+00:00"
categories: ["linux"]
image: "/blog/media/2020/11/linux.jpg"
---

cp command copies files from one location to another.

Syntax

```
cp [OPTION]… SOURCE DEST
cp [OPTION]… SOURCE… DIRECTORY
cp [OPTION]… –target-directory=DIRECTORY SOURCE…
```

<table><tbody><tr><td>-a, –archive</td><td>same as -dpR</td></tr><tr><td>–backup[=CONTROL]</td><td>make a backup of each existing destination file</td></tr><tr><td>-b</td><td>like –backup but does not accept an argument</td></tr><tr><td>–copy-contents</td><td>copy contents of special files when recursive</td></tr><tr><td>-d</td><td>same as –no-dereference –preserve=link</td></tr><tr><td>–no-dereference</td><td>never follow symbolic links</td></tr><tr><td>-f, –force</td><td>if an existing destination file cannot be opened, remove it and try again</td></tr><tr><td>-i, –interactive</td><td>prompt before overwrite</td></tr><tr><td>-H</td><td>follow command-line symbolic links</td></tr><tr><td>-l, –link</td><td>link files instead of copying</td></tr><tr><td>-L, –dereference</td><td>always follow symbolic links</td></tr><tr><td>-p</td><td>same as –preserve=mode,ownership,timestamps</td></tr><tr><td>–preserve[=ATTR_LIST]</td><td>preserve the specified attributes (default: mode,ownership,timestamps), if possible additional attributes: links,<br/>all</td></tr><tr><td>–no-preserve=ATTR_LIST</td><td>don’t preserve the specified attributes</td></tr><tr><td>–parents</td><td>append source path to DIRECTORY</td></tr><tr><td>-P</td><td>same as ‘–no-dereference’</td></tr><tr><td>-R, -r, –recursive</td><td>copy directories recursively</td></tr><tr><td>–remove-destination</td><td>remove each existing destination file before attempting to open it (contrast with –force)</td></tr><tr><td>–reply={yes,no,query}</td><td>specify how to handle the prompt about an existing destination file</td></tr><tr><td>–sparse=WHEN</td><td>control creation of sparse files</td></tr><tr><td>–strip-trailing-slashes</td><td>remove any trailing slashes from each SOURCE argument</td></tr><tr><td>-s, –symbolic-link</td><td>make symbolic links instead of copying</td></tr><tr><td>-S, –suffix=SUFFIX</td><td>override the usual backup suffix</td></tr><tr><td>–target-directory=DIRECTORY</td><td>move all SOURCE arguments into DIRECTORY</td></tr><tr><td>-u, –update</td><td>copy only when the SOURCE file is newer than the destination file or when the destination file is missing</td></tr><tr><td>-v, –verbose</td><td>explain what is being done</td></tr><tr><td>-x, –one-file-system</td><td>stay on this file system</td></tr></tbody></table>

Examples

```
cp file1.txt newdir

```

Copies the file1.txt in the current directory to the newdir directory.

```
cp /home/public_html/mylog.txt /home/public_html/backup/mylog.bak

```

Copies the mylog.txt file in the public_html directory into the public_html/backup directory as mylog.bak. The files are identical however have different names.

```
cp *.txt newdir
```

Copy all files ending in .txt into the newdir directory.

```
cp -r /home/hope/files/* /home/hope/backup

```

Copies all the files, directories, and subdirectories in the files directory into the backup directory.

**Note:** Many new versions of Linux/Unix or their variants may also be able to use copy in place of cp or have an alias setup for cp as copy.
