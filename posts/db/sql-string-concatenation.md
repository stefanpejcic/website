---
title: "SQL Server: concatenate rows into one string"
description: "Join the values of a column from many rows into one string in SQL Server with a single SELECT, without cursors or loops, and why the variable must not be NULL."
date: "2021-03-10T15:20:00+00:00"
updated: "2021-02-13T15:41:07+00:00"
categories: ["db", "ms-sql"]
image: "/blog/media/2021/02/SQL-Server-2016-release-What-new-does-it-have-to-offer-Analytics-....png"
---

Have you ever wanted to retrieve a list of values from a table, storing the results in a string?

Here is simple yet effective method without having to rely on cursors, while loops, or other complex structures.

```
declare @string varchar(8000)
select @string = ''

select @string = @string + MyColumn
  from MyTable

print @string
```

It is important to initialize your string to a non-NULL value, otherwise your string will end up as NULL, which is the default behavior of NULLs and string contcatenation.

Give it a try, it works like a charm.  😎
