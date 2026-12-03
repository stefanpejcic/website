---
title: "Error: Unknown collation utf8mb4_0900_ai_ci when migrating from MySQL8 to MariaDB"
description: "When importing a database from MySQL8 server to MariaDB the following error is displayed: Error: Unknown collation utf8mb4_0900_ai_ci What is the meaning…"
date: "2022-11-20T15:56:00+00:00"
updated: "2022-11-07T15:56:29+00:00"
categories: ["mysql", "db"]
image: "/blog/media/2022/11/image-4.png"
tags: ["MariaDB"]
---

When importing a database from MySQL8 server to MariaDB the following error is displayed:

Error: Unknown collation utf8mb4_0900_ai_ci

![](/blog/media/2022/11/image-4.png)

What is the meaning of the MySQL collation utf8mb4_0900_ai_ci?

<table><tbody><tr><td><code>utf8mb4</code></td><td>each character is stored as a maximum of 4 bytes in the UTF-8 encoding scheme</td></tr><tr><td><code>0900</code></td><td><span>Unicode Collation Algorithm version (a method used to compare two Unicode strings that conform to the requirements of the Unicode Standard)</span></td></tr><tr><td><code>ai</code></td><td>accent insensitivity – no difference between e, è, é, ê and ë when sorting</td></tr><tr><td><code>ci</code> </td><td>case insensitivity – no difference between c and C when sorting</td></tr></tbody></table>

---

## The Solution

Use **utf8mb4_unicode_520_ci** instead of utf8mb4_0900_ai_ci, or you may even use **uca1400_as_ci** if you have a newer version of MariaDB. Don’t use any of the “general_ci” variants, as they do not correctly sort or compare according to *any* version of Unicode and have been superseded decades ago.

---

## Quick Fix

To fix this simply run a search and replace inside the dump file and replace all instances of utf8mb4_0900_ai_ci with utf8mb4_general_ci

![](/blog/media/2022/11/image-6-1024x462.png)

---

Source: [Monolune – What is the utf8mb4_0900_ai_ci collation?](https://www.monolune.com/articles/what-is-the-utf8mb4_0900_ai_ci-collation/)
