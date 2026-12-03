---
title: "How to fix cpanel user ownership issues serverwide"
description: "Here is a small script from Seemab Saleem that will fix cpanel user ownership issues serverwide"
date: "2020-06-26T10:30:00+00:00"
updated: "2021-06-26T10:34:35+00:00"
categories: ["cp"]
image: "/blog/media/2021/06/chrome_xIkczL3Sv4.png"
---

Here is a small script from [Seemab Saleem](https://cpanelplesk.com/author/cmb/) that will fix cpanel user ownership issues serverwide

```
# echo -e “Checking ownership of /home/user n”
for i in `ls /var/cpanel/users/`
do
if [ “$i” != “root” ]; then
chown -R $i:$i /home/$i
chown $i:nobody /home/$i/public_html /home/$i/.htpasswds
chown $i:mail /home/$i/etc /home/$i/etc/*/shadow /home/$i/etc/*/passwd
echo $i
fid
one
```
