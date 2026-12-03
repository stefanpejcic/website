---
title: "Bash script to check broken links in a website or 404 messages"
description: "I needed to check a website , because some links doesn’t exist and when you open some web pages you get a “404”. Explaining the messy code:"
date: "2022-01-16T00:56:00+00:00"
updated: "2022-01-01T00:56:58+00:00"
categories: ["linux"]
image: "/blog/media/2022/01/404-broken-link-check-bash.png"
tags: ["Bash scripting"]
---

I needed to check a website , because some links doesn’t exist and when you open some web pages  you get a “404”.

```
#!/bin/bash
echo  "Checking broken links on " $1
echo "Extract all links in the main page..."
wget --spider -r -nd -nv -H -l 1 -w 2 -o weblinks.log $1
echo "Identify lines that contains sub-pages and drop to dirs.log file..."
cat weblinks.log | grep "index.html" > dirs.log
echo " Extracting URLs..."
awk -F " " '{print $3}' dirs.log > dirs2.log
sed s/"URL:"/""/g dirs2.log > dirs3.log
sort dirs3.log | uniq > dirs4.log
echo " checking every sub-page..."
while read line; do echo "processing $line";fn=$(date +%s).log;echo $line > summary.log; wget --spider -r -nd -nv -H -l 1 -w 2 -o $fn "$line"; echo "$fn done" ; tail -n 15 > summary.log; done <dirs4.log > process_results.log
echo "Done"
```

---

#### Explaining the messy code:

<table><tbody><tr><td>$1</td><td>pass the website url as an argument</td></tr><tr><td>wget –spider -r -nd -nv -H -l 1 -w 2 -o weblinks.log $1</td><td>check the main page ($1) and will scan 1 depth level (-l 1) waiting 2 seconds between every request (-w 2) and will dump its results (weblinks.log file)</td></tr><tr><td>cat weblinks.log | grep “index.html” &gt; dirs.log</td><td>extract all the subpages ( identified with index.html in the previous file) and will drop in another file ( dirs.log)</td></tr><tr><td>awk -F ” ” ‘{print $3}’ dirs.log &gt; dirs2.log<br/>sed s/”URL:”/””/g dirs2.log &gt; dirs3.log<br/></td><td>extract only the url from the list</td></tr><tr><td>sort dirs3.log | uniq &gt; dirs4.log</td><td>sort the list and remove duplicates.</td></tr><tr><td>while read line; do echo “processing $line”;fn=$(date +%s).log;echo $line &gt; summary.log; wget –spider -r -nd -nv -H -l 1 -w 2 -o $fn “$line”; echo “$fn done” ; tail -n 15 &gt; summary.log; done process_results.log</td><td>– read every line of the file containing urls<br/>– set up a timestamp as a filename for a log file per every url (fn=$(date +%s).log)<br/>– add the url to a final log file (echo $line &gt; summary.log)<br/>– do a second scan on every subpage<br/>– copy the last 15 rows in the summary file<br/>– keep a paralel log file (&gt; process_results.log)<br/>– create file summary.log containing urls and broken links , and a log file process_results.log)</td></tr></tbody></table>
