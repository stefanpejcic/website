---
title: "Fix file ownership for all cPanel users server-wide"
description: "A small bash loop that resets the owner and group of every cPanel user's home, public_html and mail files after a bad chown or migration on the server."
date: "2020-06-26T10:30:00+00:00"
updated: "2021-06-26T10:34:35+00:00"
categories: ["cp"]
tags: ["File permissions", "Bash scripting"]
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
