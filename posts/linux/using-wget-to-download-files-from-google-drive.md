---
title: "Download files from Google Drive with curl or wget"
description: "Download a shared Google Drive file from the Linux command line: share it with anyone, copy the file ID from the link and fetch it with one curl command."
date: "2021-11-17T19:41:56+00:00"
updated: "2022-12-07T12:56:48+00:00"
categories: ["linux"]
image: "/blog/media/2022/03/image-38.png"
---

**Step 1.** Go to Google Drive and right-click on the file that you wish to download, then go to Share

![](/blog/media/2021/11/chrome_pyZzmxKimS.png)

**Step 2.** Click the Change button at the bottom of the dialog box to Anyone

![](/blog/media/2021/11/wget-2.png)

**Step 3.** Copy the link and from it simply take the FILEID:

https://drive.google.com/file/d/ ***11lM45WHuf43f34f1LBXBwDoJrvyiK84Ll*** /view?usp=sharing

**Step 4.** Change the FILEID in this snippet and run it:

```
curl -L "https://docs.google.com/uc?export=download&id=FILEID&confirm=t " > nesto.zip
```

![](/blog/media/2022/12/image-1024x88.png)
