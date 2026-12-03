---
title: "Vimattack: Get database credentials when changing config files on a 🐧 Linux server"
description: "When you edit files using Vim, it makes .swp files in the same directory as the files you are editing, and these files contain all changes you've made."
date: "2020-07-18T07:48:21+00:00"
updated: "2021-03-06T07:50:45+00:00"
categories: ["linux", "wp"]
tags: ["linux", "vim", "vulnerabilities"]
image: "/blog/media/2020/07/vim.png"
---

[Vim](https://www.vim.org/) is the favorite editor for most Linux users out there, but the .swp file that it creates while you are editing a file can be used by a third-party to get your database credentials.

So, as al long as the webserver allows requests to dotfiles and you know the location (directory) of the file that will be edited with Vim, you can exploit this vulnerability.

### Proof of concept

Imagine a scenario when a Linux user whos favorite editor is Vim, just bought NewDomainName.com and you know they will be installing WordPress on it.

If you are familiar with WordPress, you’ll know that the credentials for the database are stored in a file called wp-config.php located in the public directory.

You can easily make a python script that will try to download https://newdomainname.com/-wp-config.php.swp every second. Leave the script running, and as soon as someone starts editing the wp-config file using Vim, you will succesfully download the swap file.

After downloading, to open the file you can use: **vim -r .wp-config.php.swp**

## PoC Video from [WebDevEtc.com](https://webdevetc.com/blog/how-to-get-someones-database-credentials-while-they-are-editing-config-files-on-a-live-server)

<iframe allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen="" frameborder="0" height="281" src="https://www.youtube.com/embed/nK3cmmuIoYQ?feature=oembed" title="Vimattack: How to get database credentials from vim&amp;apos;s .swp files" width="500"></iframe>

**NOTE:** In the example above, I’ve used WordPress just as an example, but this vulnerability has nothing to with WordPress but with Vim editor’s swap files. WordPress is used for this example just because it stores its configuration file inside the public directory.

🤯 Taking the above example one step further:

One can easily grab a BuiltWith list of the [30M websites running WordPress](https://trends.builtwith.com/websitelist/WordPress) and make a python script that will scan them for **.wp-config.php.swp** files.
