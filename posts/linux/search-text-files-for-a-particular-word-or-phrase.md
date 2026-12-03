---
title: "Search files for a word or phrase with grep"
description: "Use grep to find a word or phrase in one file or a whole folder, ignore case, save the matches to a file and count how often a word appears."
date: "2021-03-06T08:16:08+00:00"
updated: "2021-03-06T08:16:08+00:00"
categories: ["linux"]
tags: ["Bash scripting"]
image: "/blog/media/2020/11/linux.jpg"
---

**grep**can search one or many files for a word or phrase.

To search one file for the phrase “Libby the dog”, try this:

```
grep "Libby the dog" file.txt
```

Note that you use quotation marks around your phrase because you are searching for a phrase. If you’re searching for a word, you don’t need quotation marks.

To search in a directory of text files for the phrase “Libby the dog”, try this:

```
grep "Libby the dog" *.txt
```

By default, grep searches are case-sensitive. If you grep for “dog”, you will NOT see results for “Dog”. To search in a directory of text files for the word “dog” or “Dog”, try this:

```
grep -i dog *.txt
```

To search in a directory of text files for word “dog” or “Dog” and then automatically have the results of that search entered into a text file called “dogsearch.txt”, try this:

```
grep -i dog *.txt > dogsearch.txt
```

To find out how many times the word “dog” is used in a text file, try this:

```
grep -c dog file.txt
```
