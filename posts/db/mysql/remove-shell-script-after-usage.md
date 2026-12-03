---
title: "Make a bash script delete itself after it runs"
description: "A small bash snippet that finds the directory the script runs from and deletes the script file when it finishes, useful for one-time setup scripts."
date: "2022-01-06T16:15:00+00:00"
updated: "2022-01-02T16:26:14+00:00"
categories: ["mysql", "linux"]
image: "/blog/media/2022/01/remove-script.png"
tags: ["Bash scripting"]
---

Here is a small script that does two things:

1. Determinate script’s location
2. Delete the file

```
#!/usr/bin/env bash

// determinate where the script is
SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )

// delete the script
rm -f $SCRIPT_DIR/test.sh
```
