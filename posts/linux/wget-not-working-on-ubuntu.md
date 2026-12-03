---
title: "wget not working on Linux 😲"
description: "By default wget uses an uncommon user-agent Wget/VERSION, which due to various security policies some servers are blocking. To solve this, specify the…"
date: "2021-05-25T19:01:47+00:00"
categories: ["linux"]
image: "/blog/media/2021/05/998C1D22-1144-11E4-80EC-0DC15E2B53EB.png"
---

wget not working? Add user/agent, for example: Mozilla/5.0

```
wget -U Mozilla/5.0 https://pejcic.rs/blog/some/file.tar.gz
```

or

```
wget -U mozilla https://pejcic.rs/blog/some/file.tar.gz
```

By default wget uses an uncommon user-agent **Wget/VERSION**, which due to various security policies some servers are blocking. To solve this, specify the user-agent when using wget.
