---
title: "How to install Gridsome on cPanel shared hosting"
description: "Gridsome is a Vue.js static site generaqtor that requires yarn, nodejs and NPM in order to generate website files. I recommend using two separate devices…"
date: "2021-01-25T10:50:46+00:00"
updated: "2022-06-20T13:41:36+00:00"
categories: ["cp"]
tags: ["cp", "cpanel", "gridsome", "node", "node.js"]
image: "/blog/media/2022/06/chrome_2DFRuxe6qV.png"
---

[Gridsome](https://gridsome.org/) is a Vue.js static site generaqtor that requires yarn, nodejs and NPM in order to generate website files.

I recommend using two separate devices, one on which you develop the site and another where it will bi published. But, if you for some reason want to use cPanel to both develop the website and publish it, here is how to do it:

### 1. Create a new Node.js app in cPanel

Make sure to select Node.js **&gt;=14**

![](/blog/media/2022/06/chrome_OYj66duk6t.png)

### 2. Upload Gridsome files to the folder

In this case, I will use the [Gridsome docs website](https://github.com/gridsome/gridsome.org) and upload it to the application root/public:

![](/blog/media/2022/06/chrome_MaJW7dPYJh.png)![](/blog/media/2022/06/chrome_qBt3z9FANL.png)

### 3. Open the terminal

Enter terminal and paste the command that you see on top of the Node.js create app page:

```
source /home/XXXX/nodevenv/plugins.club/app/10/bin/activate && cd /home/XXXXX/plugins.club/app
```

Install yarn with the command:

```
curl -o- -L https://yarnpkg.com/install.sh | bash
```

Enter the public folder:

```
yarn global add @gridsome/cli
```

Install required modules

```
npm install
```

Enter the public folder and run yarn build

```
cd public/ && yarn build
```

This will create a new directory /dist and output all the static files in it.

![](/blog/media/2022/06/chrome_6u2HXJHXA3.png)

---

I recommend using [Git + Netlify](https://gridsome.org/docs/deploy-to-netlify/) for easier publishing. 🙂
