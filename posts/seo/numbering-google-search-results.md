---
title: "Numbering Google Search Results"
description: "Sometimes it’s convenient when looking at Google search results, to know the position in the ranking order for a particular URL or domain."
date: "2021-01-18T19:08:21+00:00"
categories: ["seo"]
tags: ["google", "SEO", "tip"]
image: "/blog/media/2021/01/Google-SEO-1.jpg"
---

Sometimes it’s convenient when looking at Google search results, to know the position in the ranking order for a particular URL or domain.

You can [use this link as a bookmarklet](javascript:(function()%20{var%20h3%20=%20document.getElementsByClassName('r');%20var%20len%20=%20h3.length;%20for(var%20rank%20=%200;rank%20<%20len;rank++)%20{var%20str%20=%20(rank%20+%201)%20+%20'%20%E2%80%94%20'%20+%20h3[rank].innerHTML;%20h3[rank].innerHTML%20=%20str;%20}})();), and click on the bookmarklet while viewing Google search results in order to see numbered rankings. Simply drag the link into your bookmark toolbar to save it.

I’ve found myself counting from number 1 downwards once too often and this little bit of Javascript has saved me the time and hassle, especially so when the one you’re looking for is further down the ranks!
