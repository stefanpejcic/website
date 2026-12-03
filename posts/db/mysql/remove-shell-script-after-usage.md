---
title: "Remove shell script after usage"
description: "Here is a small script that does two things: Determinate script’s location Delete the file"
date: "2022-01-06T16:15:00+00:00"
updated: "2022-01-02T16:26:14+00:00"
categories: ["mysql", "linux"]
image: "/blog/media/2022/01/remove-script.png"
tags: ["Bash scripting", "Malware"]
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
