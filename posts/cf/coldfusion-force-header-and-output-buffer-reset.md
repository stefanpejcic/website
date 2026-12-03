---
title: "ColdFusion: reset the output buffer and force headers"
description: "Clear all output ColdFusion has generated so far, such as whitespace or output from code you don't control, by resetting the page's output and header buffer."
date: "2020-06-12T13:37:00+00:00"
updated: "2021-03-06T07:53:14+00:00"
categories: ["cf"]
image: "/blog/media/2021/02/images.png"
---

This will remove all html/text output in your page execution prior to running it. Handy if you need to get rid of some white space or, in my case today, output from code that is outside your control.

```
<cfscript>out = getPageContext().getOut();
method = out.getClass().getDeclaredMethod("initHeaderBuffer",arrayNew(1));
method.setAccessible(true); method.invoke(out,arrayNew(1));</cfscript>
```

Note: This will not work if a &lt;cfflush&gt; has been executed.

An alternative way is to use &lt;cfcontent reset=”yes”&gt;, which clears the buffer.
