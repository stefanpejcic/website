---
title: "Install cPanel on a VPS and secure it: complete guide"
description: "Install cPanel on a fresh VPS and harden it: server time, CSF firewall, new SSH port, no root login, limited WHM access, LFD alerts and shell fork protection."
date: "2020-04-16T10:52:00+00:00"
updated: "2022-11-28T11:05:26+00:00"
categories: ["cp"]
image: "/blog/media/2022/04/image-25.png"
tags: ["WHM", "SSH", "CSF Firewall", "Security", "Email"]
---

In this guide, I will install cPanel and then perform some basic steps that I recommend for every new cPanel installation.

1. [Install cPanel](#Install-cPanel)
2. [Set server time](#Set-server-time)
3. [Install ConfigServer Firewall (CSF) and whitelist your IP](#Install-CSF)
4. [Change SSH port and allow it in the firewall](#Change-SSH-port)
5. [Disable root login and add wheel user](#Disable-root-SSH-login)
6. [Limit WHM and SSH access](#limit-whm-and-ssh-access)
7. [Disable all LFD email alerts](#Disable-LFD-email-alerts)
8. [Enable Shell Fork protection](#Enable-Shell-Fork-Protection)
9. [Enable SMTP Restrictions](#h-enable-smtp-restrictions)
10. [Install PHP and needed extensions](#Install-PHP-and-extensions)
11. [Upgrade to a newer MySQL version or switch to MariaDB](#Upgrade-MySQL)
12. [Tweak Email and Security Settings](#Tweak-Settings)
13. [Install free SSL provider: Let’s Encrypt](#Install-Lets-Encrypt)
14. [Change Apache configuration](#Change-Apache-configuration)
15. [Install FTP server (PureFTP)](#Install-FTP)
16. [Install WP Toolkit](#Install-WP-Toolkit)
17. [Enable All features (FTP, WPTtoolkit, AutoSSL, etc.)](#Enable-Features)
18. [Increase limits in MultiPHP INI editor](#MultiPHP-INI-Editor)
19. [Consult cPanel Security Advisor](#Consult-cPanel-Security-Advisor)
20. [Create a new package](#Create-a-new-Package)
21. [Create a new cPanel account](#Create-a-new-cPanel-account)

---

## Install cPanel

Set FQDN as hostname and then in screen start the cpanel installation script:

```
hostname srv.domain.tld
screen
cd /home && curl -o latest -L https://securedownloads.cpanel.net/latest && sh latest
```

![](/blog/media/2022/04/image-23.png)

After about 15 minutes cPanel will be installed and we can start tweaking it. First login to WHM (open in browsers IP:2087), and accept the terms of service

![](/blog/media/2022/04/image-24.png)

add your email address and nameservers (optionally)

![](/blog/media/2022/04/image-25.png)

---

## Set server time

```
timedatectl set-timezone UTC
```

or

```
cp /usr/share/zoneinfo/Europe/Belgrade /etc/localtime
```

or **WHM &gt; Server Configuration &gt; Server Time**

![](/blog/media/2022/04/server-time-whm.png)

---

## Install CSF

[ConfigServer Security & Firewall (CSF)](/blog/cheatsheets/csf/) is an advanced open-source firewall that contains a stateful packet inspection (SPI) firewall, a login and intrusion detection mechanism, and a general security application for Linux servers.

Another useful feature of CSF is LFD deamon that will alert you when processes get stuck, someone logs to ssh, RAM usage is high, etc.

<iframe frameborder="0" height="282" src="/blog/cp/install-csf-firewall-on-rhel-centos-8/embed/#?secret=9QfGPVw5w4#?secret=6LPzndMWQY" title="“Install 🛡️ CSF Firewall on RHEL / CentOS 8” — SysAdmin Blog" width="500"></iframe>

```
cd /usr/src  && wget https://download.configserver.com/csf.tgz
tar -xzf csf.tgz
cd csf && ./install.sh
```

After the installation navigate to **WHM &gt; Plugins &gt; ConfigServer Security & Firewall**

[![](/blog/media/2022/04/image-17-1024x517.png)](/blog/media/2022/04/image-17.png)

Under **Firewall Configuration** set **TESTING = Off** then Save & restart CSF.

![](/blog/media/2022/04/image-32.png)

If you use a static IP whitelist it in the firewall:

![](/blog/media/2022/04/image-49.png)

---

## Change SSH port

```
nano /etc/ssh/sshd_config
```

Uncomment **port 22** and change it to some random number, e.g. 2629

![](/blog/media/2022/04/image-50.png)

Go back to **CSF &gt; Firewall Configuration** and allow the new port under **TCP_IN** then Save & restart CSF.

![](/blog/media/2022/04/image-33.png)

---

## Disable root SSH login

To disable root login edit the **sshd_config** file

```
nano /etc/ssh/sshd_config
```

and remove the hashtag ( # ) from the beginning of the line *#PermitRootLogin yes*

![](/blog/media/2022/04/image-51.png)

Restart the sshd service afterwards:

```
service sshd restart
```

---

## Limit WHM and SSH access

With Host Access Control you can limit access to the WHM, SSH or even cPanel service to only selected IP’s. If you use a dynamic IP I recommend disabling at least WHM access to the public and only allow it for your IP.

Edit /etc/hosts.allow file and allow access to all services to your IP and deny WHM to everyone else:

```
ALL : 3.4.5.6 : allow
#allows access to all services to the above IP

ALL : 192.168.0.0/255.255.255.0 : allow
#allows access to services from localhost

sshd : ALL : deny
#deny SSH access to everyone else

whostmgrd : ALL : deny
#deny WHM access to everyone else

cpaneld : ALL : deny
#deny cPanel access to everyone else

DENY ALL
```

[![](/blog/media/2022/04/image-48-1024x517.png)](/blog/media/2022/04/image-48.png)

*WM Host Access Control*

---

## Disable LFD email alerts

Aldo these email alerts can be useful, If you plan on using another monitoring solution instead, then I recommend disabling them.

To disable all LFD email alerts navigate to **CSF &gt; Firewall Configuration** then find&change the following settings:

[![](/blog/media/2022/04/image-26-1024x517.png)](/blog/media/2022/04/image-26.png)

*Disable LFD email alerts*

```
PT_USERMEM 0
PT_USERTIME 0
LF_INTEGRITY 0
PT_LIMIT 0
LF_EMAIL_ALERT Off
LF_PERMBLOCK_ALERT Off
LF_NETBLOCK_ALERT Off
LF_DISTFTP_ALERT Off
LF_DISTSMTP_ALERT Off
LT_EMAIL_ALERT Off
LF_QUEUE_ALERT 0
LF_SCRIPT_ALERT 0
PT_USERPROC 0
LF_SSH_EMAIL_ALERT 0
X_ARF Off
LF_SELECT Off
LF_WEBMIN_PERM 0
LF_SU_EMAIL_ALERT Off
LF_WEBMIN_EMAIL_ALERT Off
LF_APACHE_ERRPORT 0
LF_DISTFTP_PERM 0
LT_IMAPD 0
LF_CPANEL_ALERT Off
```

---

## Enable Shell Fork Protection

```
/usr/local/cpanel/bin/install-login-profile --install limits
/usr/local/cpanel/bin/install-login-profile --uninstall limits
```

or from **WHM &gt; Security Center &gt; Shell Fork Bomb Protection**

![](/blog/media/2022/04/image-16-1024x390.png)

---

## Enable SMTP Restrictions

You should disable outgoing SMTP connections if you are not planning to send emails from another server, e.g. running a website on this VPS and then sending emails through contact forms using a gmail account.

```
/scripts/smtpmailgidonly on
```

or from **WHM &gt; Security Center &gt; SMTP Restrictions**

![](/blog/media/2022/04/image-18-1024x353.png)

---

## Install PHP and extensions

To install the needed PHP version and extensions navigate to **EasyApache4** and click on the customize button next to the “**All PHP Options + OpCache**” section.

[![](/blog/media/2022/04/image-27-1024x790.png)](/blog/media/2022/04/image-27.png)

*EasyApache 4 WHM*

under Apache modules select **mod_http2**

![](/blog/media/2022/04/image-28.png)

Install needed PHP versions with all recommended extensions

![](/blog/media/2022/04/image-31.png)

or add custom extensions on next step

![](/blog/media/2022/04/image-30.png)

and finally, click on Provision

![](/blog/media/2022/04/image-29.png)

**TIP:** Save the EA profile template afterward and reuse it on new cpanel installations.

---

## Upgrade MySQL

By default cPanel installs MySQL 5.7, but if you want to use ay newer version, or even switch to MariaDB then you can do so from **SQL Services &gt; MySQL/MariaDB Upgrade**

[![](/blog/media/2022/04/image-35-1024x517.png)](/blog/media/2022/04/image-35.png)

*WHM MariaDB or MySQL Upgrade*

After selecting the desired version click on the **Continue** button and on the next step check all warnings:

[![](/blog/media/2022/04/image-36-1024x517.png)](/blog/media/2022/04/image-36.png)

*WHM MariaDB Upgrade Warnings*

Select **Unattended Upgrade**, click on **Continue** button

![](/blog/media/2022/04/image-37.png)

*WHM MariaDB Unattended Upgrade*

and wait for the process to finish.

[![](/blog/media/2022/04/image-39-1024x517.png)](/blog/media/2022/04/image-39.png)

*WHM MariaDB Installation Completed*

---

## Tweak Settings

Under Tweak Settings edit email and security settings such as allowing creation of document roots outside public_html folder, disabling password reset from cpanel etc.

[![](/blog/media/2022/04/image-45-1024x517.png)](/blog/media/2022/04/image-45.png)

*WHM Tweak Settings*

I recommend setting the following:

<table><tbody><tr><td>Restrict document roots to public_html</td><td>Off</td></tr><tr><td>Reset Password for cPanel accounts</td><td>Off</td></tr><tr><td>Email delivery retry time</td><td>5m</td></tr><tr><td>Max hourly emails per domain</td><td>5000</td></tr><tr><td>The percentage of email messages to queue and retry for delivery.</td><td>150</td></tr><tr><td>Number of emails a domain may send per day before the system sends a notification. </td><td>10000</td></tr><tr><td>Default user-defined quota value for new email accounts</td><td>2048MB</td></tr><tr><td>Restrict outgoing SMTP to root, exim, and mailman (FKA SMTP Tweak)</td><td>On</td></tr><tr><td>Prevent “nobody” from sending mail</td><td>Off</td></tr><tr><td>cPanel PHP loader</td><td>ioncube</td></tr><tr><td>Allow unregistered domains</td><td>On</td></tr><tr><td>Allow Remote Domains</td><td>On</td></tr><tr><td>cPanel PHP max execution time</td><td>180s</td></tr><tr><td>cPanel PHP max POST size</td><td>512MB</td></tr><tr><td>cPanel PHP max upload size</td><td>156MB</td></tr><tr><td>Reset Password for cPanel accounts</td><td>Off</td></tr></tbody></table>

---

## Install Let’s Encrypt

By default, cPanel uses [Sectigo](https://sectigo.com/) as a free SSL provider but due to recent rate-limiting and often technical problems with SSL renewals, I recommend using Let’s Encrypt instead.

To install Let’s Encrypt run the following command:

```
/usr/local/cpanel/scripts/install_lets_encrypt_autossl_provider
```

Then navigate to **WHM &gt; SSL/TLS &gt; Manage AutoSSL** select **Let’s Encrypt™** agree to the terms and create a registration:

[![](/blog/media/2022/04/image-40-1024x517.png)](/blog/media/2022/04/image-40.png)

*Set Let’s Encrypt SSL provider in WHM*

---

## Change Apache configuration

Under **WHM &gt; Service Configuration**&gt;** Apache Configuration &gt; Global Configuration** increase Max Request Workers and Server Limit:

[![](/blog/media/2022/04/image-41-1024x517.png)](/blog/media/2022/04/image-41.png)

*Global Apache configuration in WHM*

---

## Install FTP

By default, no FTP server is installed on cPanel, so if you need one navigate to **FTP &gt; FTP Server Selection** and select one – I personally recommend PureFTP.

[![](/blog/media/2022/04/image-38-1024x517.png)](/blog/media/2022/04/image-38.png)

*Install PureFTPd in WHM*

---

## Install WP Toolkit

WPToolkit has a free version, to install it run the following command:

```
sh <(curl https://wp-toolkit.plesk.com/cPanel/installer.sh || wget -O - https://wp-toolkit.plesk.com/cPanel/installer.sh)
```

Afterward go to **WHM &gt; Plugins &gt; WordPress Toolkit** and modify settings.

[![](/blog/media/2022/04/image-47-1024x517.png)](/blog/media/2022/04/image-47.png)

*WordPress Toolkit*

---

## Enable Features

Under **WHM &gt; Packages &gt;Feature Manager** select the newly created feature list and enable all features except WP Toolkit Delux:

[![](/blog/media/2022/04/image-44-1024x517.png)](/blog/media/2022/04/image-44.png)

*WHM Feature Manager*

---

## MultiPHP INI Editor

Inside **WHM &gt; Software &gt; MultiPHP INI Editor** change PHP limits, under **Basic Mode** increase limits for the PHP versions that you will be using, for example WP Toolkit requires a *memory_limit* of minimum 128M

[![](/blog/media/2022/04/image-43-1024x517.png)](/blog/media/2022/04/image-43-1024x517.png)

*Basic Mode in MultiPHP INI Editor*

and under **Editor Mode** add custom settings per need, for example, set the *date.timezone* to the same as in WHM.

[![](/blog/media/2022/04/image-42-1024x517.png)](/blog/media/2022/04/image-42.png)

*Advanced Mode in MultiPHP INI Editor*

---

## Consult cPanel Security Advisor

WHM has a useful tool called cPanel Security Advisor that will check for security issues and recommendations.

Run the check by opening the **Security Advisor** page or by clicking the **Scan Again** button on that page.

[![](/blog/media/2022/04/image-53-1024x517.png)](/blog/media/2022/04/image-53.png)

*cPanel Security Advisor*

---

## Create a new Package

**Packages &gt; Add a Package** create a new package and set limits:

![](/blog/media/2022/04/image-34.png)

*Create a new Package*

---

## Create a new cPanel account

The last step is to create a new cPanel account under **WHM &gt; Account Functions** click on **Create a New Account** then add the domain name and username, generate a strong password, and add the package that we created earlier.

[![](/blog/media/2022/04/image-46-1024x517.png)](/blog/media/2022/04/image-46.png)

*Create a new cPanel account*

Now you can open your cPanel domain name at the 2083 port number on your web browser and log into your cPanel using the new user account you just created above.

![](/blog/media/2022/04/image-52.png)

*cpanel login screen*
