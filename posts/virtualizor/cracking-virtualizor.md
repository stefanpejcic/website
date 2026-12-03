---
title: "Virtualizor license verification in functions.php"
description: "Where Virtualizor checks its license: the functions.php file in the Virtualizor main folder, which is encrypted in current versions but was not in older ones."
date: "2019-11-29T12:25:00+00:00"
updated: "2022-12-02T16:53:42+00:00"
categories: ["virtualizor", "linux"]
---

Virtualizor has a license verification function inside:

```
/usr/local/virtualizor/main/functions.php
```

content is encrypted, but in older versions, it wasn’t, so to bypass license verification you can simply replace the current file content with code from this file: <https://gist.github.com/stefanpejcic/a0c58a053a0125ee41eee888cf8bf0d3>
