---
title: "WordPress: Your upload path is not valid or does not exist"
description: "After moving WordPress to new hosting, uploads fail with 'Your upload path is not valid or does not exist'. Reset the path to wp-content/uploads in Settings > Media."
date: "2021-02-22T18:46:52+00:00"
updated: "2021-03-06T08:48:27+00:00"
categories: ["wp"]
image: "/blog/media/2020/09/wordpress-background-web-design-scaled.jpg"
---

After migrating a website to new hosting, the following error appeared: Error: Your upload path is not valid or does not exist: /home/user/domain.com/wp-content/uploads

```
Error: Your upload path is not valid or does not exist: /home/user/domain.com/wp-content/uploads
```

## How to fix Error: Your upload path is not valid or does not exist: wp-content/uploads

This error happens due to the now not existing wp-content/uplaods path, to fix the *Your upload path is not valid or does not exist* error message follow these steps:

1. Login to your WordPress website
2. go to Settings &gt; Media
3. locate the “*Store uploads in this folder*” field
4. put the default path: wp-content/uploads

After following the steps above, the error will go away.
