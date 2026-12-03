---
title: "Flush the nscd DNS cache on Linux"
description: "nscd keeps a persistent DNS cache on CentOS 7. Flush it with nscd -i hosts and check the hosts cache settings with nscd -g to see if it is persistent."
date: "2022-05-18T12:30:00+00:00"
updated: "2022-04-12T12:35:25+00:00"
categories: ["linux"]
tags: ["DNS", "CentOS"]
image: "/blog/media/2022/04/image-82.png"
---

name service cache daemon (`nscd`) cache is persistent by default on CentOS 7, to flush it, you need to run:

```
nscd -i hosts
```

`-i` stands for *invalidate*.

---

You can also check if `nscd`‘s cache is persistent by running

```
nscd -g
```

![](/blog/media/2022/04/image-81.png)

`nscd` caches several other types of data (not just DNS entries), so if you’re looking for the DNS cache specifically, make sure to look under the `hosts cache` section:

![](/blog/media/2022/04/image-82.png)
