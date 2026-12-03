---
title: "DadaMail error: SQL Server Connection (Can't locate DBD/mysql.pm)"
description: "DadaMail installed with Softaculous wouldn't load and logged 'Can't locate DBD/mysql.pm'. Installing the DBD::mysql Perl module fixed the connection."
date: "2022-03-30T10:39:00+00:00"
updated: "2022-04-15T15:20:41+00:00"
categories: ["linux"]
image: "/blog/media/2022/03/image-16.png"
tags: ["MySQL", "Softaculous"]
---

After installing DadaMail via Softaculous auto-installer on cPanel the application is not accessible:

![](/blog/media/2022/03/image-15.png)

![](/blog/media/2022/03/image-16.png)

DadaMail application error log file can be found at as discussed here

```
grep errors.txt cgi-bin/APPLICATION_FOLDER/DADA/Config.pm
```

Inside that error.txt file the following error message is recorded:

```
install_driver(mysql) failed: Can't locate DBD/mysql.pm in @INC (@INC contains: ../../ ../../perllib /home/XXXXX/public_html/cgi-bin/ewrerwerwerw/../DADA/perllib /home/s22nesto/public_html/cgi-bin/ewrerwerwerw/../../ ./ ../DADA ../ ../../DADA ../perllib ./DADA/perllib ../../DADA/perllib ../../../ ../../../DADA/perllib ../../../perllib ./../../DADA me/XXXXXXX/perl/usr/share/perl5/vendor_perl.) at (eval 18) line 3, <CONFIG> line 1.
Perhaps the DBD::mysql perl module hasn't been fully installed,
or perhaps the capitalisation of 'mysql' isn't right.
Available drivers: DBM, ExampleP, File, Gofer, Proxy, SQLite, Sponge.
 at DADA/App/DBIHandle.pm line 127.
```

Dadamail is a PERL application and requires DBD::MySQL to be installed in order to connect to the database.

```
apt-get install libdbd-mysql-perl
```

After installing DBD::MySQL the DadaMail application will load as expected.

More information on installing DBD::MySQL can be found here: <https://metacpan.org/dist/DBD-mysql/view/lib/DBD/mysql/INSTALL.pod>
