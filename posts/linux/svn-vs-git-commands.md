---
title: "SVN vs Git: command comparison table"
description: "Git commands next to their SVN equivalents: clone, commit, status, diff, revert, branch, switch, merge, update and ignore, for Git users who must use SVN."
date: "2019-05-11T19:34:00+00:00"
updated: "2021-05-11T19:45:11+00:00"
categories: ["linux"]
image: "/blog/media/2021/01/git.png"
tags: ["Git"]
---

Back in 2017 when I built [my very first WordPress plugin](https://profiles.wordpress.org/stefanpejcic/#content-plugins) I had trouble uploading it to WordPress.org because I’ve never used SVN before. As a [Git](/blog/cheatsheets/git-cheatsheet/) guy I’ve never worked with SVN before and at the time I was searching all over the web for some Git to SVN command reference.

I’m sharing this now mostly for me, but also in hope that someone else might find this reference useful also. 🙂

<table><thead><tr><th>Description</th><th>GIT Command</th><th>SVN Command</th></tr></thead><tbody><tr><td>Copy a repository</td><td>git clone</td><td>svn checkout</td></tr><tr><td>Record changes to file history</td><td>git commit</td><td>svn commit</td></tr><tr><td>View commit details</td><td>git show</td><td>svn cat</td></tr><tr><td>Confirm status</td><td>git status</td><td>svn status</td></tr><tr><td>Check differences</td><td>git diff</td><td>svn diff</td></tr><tr><td>Check log</td><td>git log</td><td>svn log</td></tr><tr><td>Addition</td><td>git add</td><td>svn add</td></tr><tr><td>Move</td><td>git mv</td><td>svn mv</td></tr><tr><td>Delete</td><td>git rm</td><td>svn rm</td></tr><tr><td>Cancel change</td><td>git reset</td><td>svn revert</td></tr><tr><td>Make a branch</td><td>git branch</td><td>svn copy</td></tr><tr><td>Switch branch</td><td>git checkout</td><td>svn switch</td></tr><tr><td>Merge</td><td>git merge</td><td>svn merge</td></tr><tr><td>Update</td><td>git pull</td><td>svn update</td></tr><tr><td>Update</td><td>git fetch</td><td>svn update</td></tr><tr><td>It is reflected on the remote</td><td>git push</td><td>svn commit</td></tr><tr><td>Ignore file list</td><td>.gitignore</td><td>.svnignore</td></tr></tbody></table>
