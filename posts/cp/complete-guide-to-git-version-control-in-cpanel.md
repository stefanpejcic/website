---
title: "Complete guide to Git Version Control in cPanel"
description: "Use Git Version Control in cPanel: clone a GitHub repository to your account or create one on cPanel and push to it from your PC, with the steps the docs skip."
date: "2022-05-12T14:09:00+00:00"
updated: "2022-04-08T12:16:04+00:00"
categories: ["cp"]
image: "/blog/media/2022/04/cpanel-git-tutorial.png"
tags: ["Git"]
---

On cPanel Git can be used in two ways:

1. clone a remote repository (e.g. from GitHub) to cPanel
2. create a repository on cPanel and use it in a remote location (e.g. your pc)

Here I will cover both ways and highlight some important steps that are not mentioned in cPanel docs. Before we start, here are some terms that I will be using in this guide:

<table><tbody><tr><td><strong>git</strong></td><td>an open-source, distributed version control system</td></tr><tr><td><strong>clone</strong></td><td>create a local copy of some repository</td></tr><tr><td><strong>remote</strong></td><td>a common repository on another site, e.g. GitHub</td></tr><tr><td><strong>gitweb</strong></td><td>an interface that allows browsing a git repository using a web browser</td></tr></tbody></table>

---

## Create a Git Repository in cPanel

**Q**: Why would you create a Git repository in cPanel?

A: You can create a git repo from your WordPress files on cPanel, then edit them locally on your PC. When you’re finished, simply submit changes back to cpanel. This gives you a free staging copy of your website to work on locally.

### How to create a Git Repository in cPanel

**Step 1.** From cPanel go to **Files &gt; Git**

![](/blog/media/2022/04/image-54.png)

**Step 2.** Click on **Create** button

[![](/blog/media/2022/04/image-55-1024x517.png)](/blog/media/2022/04/image-55.png)

**Step 3.** By default, cPanel toggles the git clone option, but because We want to create a new repository We will toggle off the **Clone a Repository** button.

![](/blog/media/2022/04/image-58.png)

**Step 4.** Fill in the file path to the new repository. In this example, I will use the public_html folder where I have a WP site installed.

![](/blog/media/2022/04/image-57.png)

**Step 5.** Provide a name for the repository as it will appear in your cPanel interface, e.g. wp-site.

![](/blog/media/2022/04/image-59.png)

**Step 6.** Click on the Create button.

![](/blog/media/2022/04/image-60.png)

cPanel will create the repository and provide you with some helpful Git commands that you can use.

[![](/blog/media/2022/04/image-61-1024x517.png)](/blog/media/2022/04/image-61.png)

In this screen cPanel states commands for two cases:

1. For an existing project
2. To start a new project

But, if you like me already have files in the directory (WordPress files) and now want to download those files to your computer using git clone, you first have to run the following commands in cPanel terminal:

**1.** enter the repository

```
cd /home/domain/public_html
```

**2.** Set your email address

```
git config --global user.email "you@example.com"
```

**3.** Set your Name (will be shown in git history)

```
git config --global user.name "Your Name"
```

**4.** Aldo you have *physical* files in the git repository (public_html folder), git still doesn’t know that these files exist and if you now clone the repository on your PC you will get an error: “*You appear to have cloned an empty repository.*“

To include all files from this folder to Git, run the following command:

```
git add .; git commit
```

This will open a screen that will ask you to set a commitment message and show you all files that are going to be included in git:

![](/blog/media/2022/04/image-62.png)

**5.** Type the commit message, for example, *initial commit,* and then type **:quit** + enter to exit Vim editor.

Now all files have been added to Git and you can clone/pull the repo to your local computer.

```
git clone ssh://user@example.com:22/home/domain/public_html
```

**NOTE:** If your hosting provider has disabled password logins for SSH and only allows access with SSH keys, then you first need to [register an SSH key](https://docs.cpanel.net/knowledge-base/web-services/guide-to-git-set-up-access-to-private-repositories/) first.

---

## Clone a Git Repository in cPanel

Aside from creating a new repository, you can also clone another git repo from sites like giuthub.com

**Q**: Why would you clone a Git repository from GitHub to cPanel?

**A**: This is a quick way to test some repositories, for example, you could test my [JS terminal](https://github.com/stefanpejcic/terminal) in less than a minute.

### How to Clone a Git Repository in cPanel

**Step 1.** From cPanel go to **Files &gt; Git**

![](/blog/media/2022/04/image-54.png)

**Step 2.** Click on **Create** button

[![](/blog/media/2022/04/image-55-1024x517.png)](/blog/media/2022/04/image-55.png)

**Step 3.** Copy the URL into the **Clone URL** field

In this example I will use: https://github.com/stefanpejcic/terminal

![](/blog/media/2022/04/image-63.png)

**Step 4.** cPanel will suggest a path, but you can alter it if you want.

![](/blog/media/2022/04/image-64.png)

**Step 5.** Provide a name for the repository as it will appear in your cPanel interface, e.g. terminal.

![](/blog/media/2022/04/image-65.png)

**Step 6.** Click **Create** button

![This image has an empty alt attribute; its file name is image-60.png](/blog/media/2022/04/image-60.png)

You will be redirected back to the Git™ Version Control page and after cloning is done you will see the newly cloned repository:

[![](/blog/media/2022/04/image-66-1024x517.png)](/blog/media/2022/04/image-66.png)

---

**TIP:** Gitweb, a Git web interface is available in cPanel. It allows browsing a git repository using a web browser.

To lunch Gitweb for your repository, simply click on **History** button next to it.

![](/blog/media/2022/04/image-67.png)

You will be redirected to another page where you can browse the repository

[![](/blog/media/2022/04/image-68-1024x517.png)](/blog/media/2022/04/image-68.png)

---

For more useful Git commands check my [Git CheatSheet](/blog/cheatsheets/git-cheatsheet/) – a practical git tutorial for beginners, focusing on the commands that are used daily by every programmer.
