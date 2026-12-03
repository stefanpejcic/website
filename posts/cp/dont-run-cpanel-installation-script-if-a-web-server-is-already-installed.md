---
title: "The cPanel installer doesn't check for an existing web server"
description: "Reading the cPanel install script showed it doesn't stop when Apache, Nginx, PHP or MySQL are already installed, unlike aaPanel's installer. Why that matters."
date: "2021-04-29T14:32:00+00:00"
updated: "2022-03-24T15:32:08+00:00"
categories: ["cp"]
tags: ["Security"]
image: "/blog/media/2022/02/image-4.png"
---

I was recently looking into [the source code of the cpanel installation script](https://securedownloads.cpanel.net/latest) in order to gain a better grasp of the installation process and possibly examine the security of all the sources that this script takes from the cpanel.net website. While the majority of the code is encrypted, the readable portion confirms that it has been audited and upgraded during the years that cpanel has been around.

However, one thing I found during the cpanel installation process that I think is worth addressing is checking if a webserver is already installed and operating. This is important because installing cpanel on a system with websites operating under another hosting panel or even a basic web server would result in downtime or even conflicts.

to be fair, cpanel installation script does alert you:

![](/blog/media/2022/03/image.png)

But, hold on, why would anyone put cPanel on a server that is already hosting websites?

The first thing that comes to mind is ignorance: users attempting to transfer from one hosting panel to another, e.g. plesk to cpanel, without uninstalling the latter. Yes, I’ve seen it.

Okay, what can we do about it? cPanel is not an opensource project that we can just fork, add code to, and submit a pull request for. All we can do is make a suggestion on their website and leave it at that.

Later I went trough some other popular hosting panels and noticed this excellent example from the Aapanel installation script:

```
Install_Check(){
	if [ "${INSTALL_FORCE}" ];then
		return
	fi
	echo -e "----------------------------------------------------"
	echo -e "Web service is alreday installed,installing aaPanel may affect existing sites."
	echo -e "----------------------------------------------------"
	echo -e "Enter [yes] to force installation"
	read -p "Enter yes to force installation: " yes;
	if [ "$yes" != "yes" ];then
		echo -e "------------"
		echo "Installation canceled"
		exit;
	fi
	INSTALL_FORCE="true"
}
System_Check(){
	MYSQLD_CHECK=$(ps -ef |grep mysqld|grep -v grep|grep -v /www/server/mysql)
	PHP_CHECK=$(ps -ef|grep php-fpm|grep master|grep -v /www/server/php)
	NGINX_CHECK=$(ps -ef|grep nginx|grep master|grep -v /www/server/nginx)
	HTTPD_CHECK=$(ps -ef |grep -E 'httpd|apache'|grep -v /www/server/apache|grep -v grep)
	if [ "${PHP_CHECK}" ] || [ "${MYSQLD_CHECK}" ] || [ "${NGINX_CHECK}" ] || [ "${HTTPD_CHECK}" ];then
		Install_Check
	fi
}
```

Kudos to the pagoda team!
