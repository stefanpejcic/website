---
title: "Verify a cPanel license and read the activation error codes"
description: "Check your cPanel license from SSH and on verify.cpanel.net, and what the license activation error codes 500, 600 and 666 mean and how to resolve each of them."
date: "2019-02-13T05:44:00+00:00"
updated: "2021-03-06T08:00:44+00:00"
categories: ["cp"]
image: "/blog/media/2021/02/cpanel-license-verification.png"
---

If you suspect that your cPanel and WHM license is not functioning:

Run either of the following commands from your server’s command line interface:

```
curl -L http://cpanel.net/showip.cgi
```

```
lynx -dump http://cpanel.net/showip.cgi
```

Next, visit [http://verify.cpanel.net](https://verify.cpanel.net/app/verify).

![](/blog/media/2021/02/cpanel-license-verification-1024x573.png)

*cPanel license verification*

**Enter the IP address you obtained in step 1.**

The website will display the status of your license.

If your server’s IP (from step 1) does not match the IP address on your license, contact cPanel Customer Service for further assistance.

If your IP address matches the license, and you are still experiencing problems, run the following script to verify your license:

```
/usr/local/cpanel/cpkeyclt
```

Once the script runs, you should be returned promptly to the command line with no messages if it works properly. If it takes longer than a few seconds, you may be experiencing connectivity issues.

A successful cPanel license verification will display an output as below:

![](/blog/media/2021/02/update-cpanel.png)

If cpkeyclt fails, ensure that you are able to resolve cPanel licensing servers. To test that you can resolve cpanel servers. use the following command:

```
host auth.cpanel.net
```

You may also need to ensure that the time and date of the server are not set too far into the future or past. 🙂

## cPanel license activation error codes:

The below given are some status codes returned when running cPanel license check:

**Code-666**

1. License is expired
2. License is suspended
3. hostname must be a FQDN
4. Machine does not qualify for VPS license

**Code-500**

1. License is inactive
2. License is invalid
3. License version you are requesting is too old-Update cPanel

**Code-600**

1. License has been activated too many times on different machines. Contact Billing for resolution to this!
