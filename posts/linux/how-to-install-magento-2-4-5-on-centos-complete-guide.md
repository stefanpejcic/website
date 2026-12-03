---
title: "Install Magento 2.4.5 on CentOS with cPanel"
description: "Install Magento 2.4.5 on a CentOS cPanel server with Elasticsearch: get the Marketplace keys, create the project with Composer and a database, then install."
date: "2022-11-14T12:24:00+00:00"
updated: "2022-11-16T14:28:02+00:00"
categories: ["linux"]
tags: ["CentOS", "PHP", "cPanel"]
image: "/blog/media/2022/11/image-1.png"
---

In this guide, I will be installing Magento 2.4.5 on a cPanel server where ElasticSearch has been installed. Before proceeding to the next step make sure that you are using a supported PHP version and have all [required extensions enabled](https://experienceleague.adobe.com/docs/commerce-operations/installation-guide/prerequisites/php-settings.html).

- Step 1. Get Private and Public keys
- Step 2. Create a new project
- Step 3. Create a database
- Step 4. Install Magento

---

## Get Private and Public keys

Login to <https://marketplace.magento.com/customer/accessKeys/> to get private and public access key:

![](/blog/media/2022/11/image-1.png)

- Public Key = **Username**
- Private Key = **Password**

![](/blog/media/2022/11/image-2.png)

---

## Create a project

On the server where Magento 2.4.5 will be installed run the following command:

```
sudo composer create-project --repository-url=https://repo.magento.com/ magento/project-community-edition=2.4.5 magento2
```

![](/blog/media/2022/11/image-1024x173.png)

Change file permissions:

```
find var generated vendor pub/static pub/media app/etc -type f -exec chmod g+w {} +
find var generated vendor pub/static pub/media app/etc -type d -exec chmod g+ws {} +
chown -R user_name:www-data .
chmod u+x bin/magento
```

---

## Create a new database

Then create a new Database to be used by Magento.

<https://docs.cpanel.net/cpanel/databases/mysql-database-wizard/>

Save the database name, username and password for the next step.

---

## Install Magento

After the database has been created run the following to install Magento:

```
php bin/magento setup:install --base-url=<your-domain> --db-host=localhost --db-name=magento2 --db-user=magento2 --db-password=<your-db-password-of-magento2-user> --admin-firstname=Admin --admin-lastname=Admin --admin-email=admin@admin.com --admin-user=admin --admin-password=<your-admin-password> --language=en_US --currency=USD --timezone=America/Chicago --backend-frontname=admin --search-engine=elasticsearch7 --elasticsearch-host=localhost --elasticsearch-port=9200
```

![](/blog/media/2022/11/image-3.png)

Next, you will need to run these commands to upgrade the database and deploy static view files

```
php bin/magento indexer:reindex && php bin/magento se:up && php bin/magento se:s:d -f && php bin/magento c:f && php bin/magento module:disable Magento_TwoFactorAuth
```
