---
title: "Download files from Google Drive with wget or curl"
description: "Download a file from Google Drive with wget or curl: the working address, where to find the file ID and why you sometimes get an HTML page instead."
date: "2021-11-17T19:41:56+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["linux"]
image: "/blog/media/2022/03/image-38.png"
---

To download a file from Google Drive in the terminal, share it with **Anyone with the link**, copy the file ID from the link and run:

```
wget -O file.zip "https://drive.usercontent.google.com/download?id=FILEID&export=download&confirm=t"
```

The same with curl:

```
curl -L -o file.zip "https://drive.usercontent.google.com/download?id=FILEID&export=download&confirm=t"
```

Keep the quotes, without them the shell cuts the address at the first `&`. `confirm=t` skips the page that says Google can't scan a large file for viruses.

## Where to find the file ID

**Step 1.** Go to Google Drive and right-click on the file that you wish to download, then go to Share

![](/blog/media/2021/11/chrome_pyZzmxKimS.png)

**Step 2.** Click the Change button at the bottom of the dialog box to Anyone

![](/blog/media/2021/11/wget-2.png)

**Step 3.** Copy the link and from it simply take the FILEID:

https://drive.google.com/file/d/ ***11lM45WHuf43f34f1LBXBwDoJrvyiK84Ll*** /view?usp=sharing

**Step 4.** Change the FILEID in this snippet and run it:

```
curl -L -o file.zip "https://drive.usercontent.google.com/download?id=FILEID&export=download&confirm=t"
```

![](/blog/media/2022/12/image-1024x88.png)

On the screenshot is the old address, `docs.google.com/uc`. It still works, Google redirects it to the new one.

## You got an HTML page instead of the file

Check what you downloaded:

```
file file.zip
```

If it says **HTML document**, Google sent a web page. Usually the file isn't shared with **Anyone with the link**, or too many people downloaded it in a short time and Google blocked it for a while.

Google Docs, Sheets and Slides are not files, so this doesn't work for them. First export them to PDF, Word or Excel. For whole folders or private files use [rclone](https://rclone.org/drive/).
