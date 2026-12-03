---
title: "Delete frozen emails from the Exim queue on cPanel"
description: "Count the emails in the Exim mail queue on cPanel and delete all frozen messages, or mail sent by scripts with an empty sender, with one exim command."
date: "2022-08-12T10:20:36+00:00"
updated: "2022-08-12T10:20:36+00:00"
categories: ["cp"]
image: "/blog/media/2021/01/what-is-cpanel.png"
tags: ["Email", "Exim"]
---

Howto check number of emails in the mail queue:

```
exim -bpc
```

To check the email ID, sender and receiver of the each email:

```
exim -bp | more
```

![](/blog/media/2022/08/image-25.png)

To delete frozen emails from the mail queue, execute:

```
exim -bp | grep 'frozen' | awk '{print $3}' | xargs exim -Mrm
```

similarly, to delete emails sent using a script’

```
exim -bp | grep '<>' | awk '{print $3}' | xargs exim -Mrm
```

For more useful Exim commands visit [https://pejcic.rs/blog/cp/working-with-emails-in-cpanel-exim-from-the-terminal/](/blog/cp/working-with-emails-in-cpanel-exim-from-the-terminal/)
