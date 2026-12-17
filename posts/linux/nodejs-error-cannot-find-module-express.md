---
title: "Node.js Error: Cannot find module 'express'"
description: "Fix Node.js Error: Cannot find module 'express': install it in the right folder, and what to do when it is already installed, global or in package.json."
date: "2023-04-29T11:00:34+00:00"
updated: "2026-12-17T16:09:44+00:00"
categories: ["linux"]
tags: ["Node.js"]
image: "/blog/media/2023/04/slika-1.png"
---

`Error: Cannot find module 'express'` means that Node.js did not find the express package in the project's `node_modules` folder. Install it in the folder where your `package.json` is:

```
npm install express
```

Then start the application again.

![Error: Cannot find module express](/blog/media/2023/04/slika-1.png)

If the error is still there, go through these causes.

## You are in the wrong folder

Node looks for `node_modules` next to the file that calls `require('express')`, and then in every folder above it. A package installed in another project is not visible. Go to the project folder and check:

```
cd /path/to/project
npm ls express
```

If express is installed, it prints the version:

```
└── express@5.3.0
```

If it prints `(empty)`, install it there.

## express is in package.json but not installed

This happens after `git clone` or after copying a project without `node_modules`. Install everything from `package.json`:

```
npm install
```

On a server, when the project has a `package-lock.json`, use `npm ci`. It installs exactly the versions from that file.

## express is installed globally

`npm install -g express` does not help. `require()` does not look in the global folder, so install the package in the project, without `-g`.

## node_modules is broken

Delete the folder and install again:

```
rm -rf node_modules
npm install
```

## Cannot find package 'express' imported from

This is the same problem in a project that uses `import` instead of `require`:

```
Error [ERR_MODULE_NOT_FOUND]: Cannot find package 'express' imported from /app/index.mjs
```

The fix is the same: `npm install express` in the project folder.

## Check that it works

```
node -e "require('express'); console.log('ok')"
```

If it prints `ok`, Node finds the package from that folder.
