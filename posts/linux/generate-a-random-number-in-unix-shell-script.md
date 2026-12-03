---
title: "Generate a random number in a bash script"
description: "Get a random number in a bash shell script with the built-in $RANDOM variable, print it with echo or store it in a variable to use later in the script."
date: "2020-06-19T20:59:00+00:00"
updated: "2021-03-13T16:31:48+00:00"
categories: ["linux"]
image: "/blog/media/2021/02/image-1.png"
tags: ["Bash scripting"]
---

Here is how to generate a random number in a bash shell script. In the bash shell we have environmental variable $RANDOM that can generate a unique random number each time it is referenced.

```
echo $RANDOM
```

And to assign this value to a variable :

```
var=$RANDOM
```

![](/blog/media/2021/02/image-1.png)
