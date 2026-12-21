---
title: "Recover the bash script from an shc compiled binary"
description: "A bash script was deleted and only its shc compiled binary was left. How to get the original script back with an LD_PRELOAD hook, without running it."
date: "2026-12-21T16:00:00+01:00"
categories: ["linux"]
tags: ["Bash scripting", "Security"]
---

Someone deleted `start.sh` on one of our Redis manager servers, and the only copy left was `start`, the same script compiled with [shc](https://github.com/neurobin/shc). shc does not compile anything: it encrypts the script into an ELF binary and at runtime hands the plain text to `bash -c`. Catch that hand-off and you have the original script back, byte for byte.

Tested on Ubuntu 20.04 (Zorin OS 16) with a binary built by shc on Ubuntu 20.04 (GCC 9.4).

## Check that it is an shc binary

```bash
file start
strings -n 6 start | grep -E 'execvp|argv\[0\]'
```

`file` shows a normal dynamically linked ELF. The giveaway is in `strings`: `execvp` in the imports and the shc error message:

```
execvp
E: neither argv[0] nor $_ works.
```

If the script text itself shows up in `strings`, it was not shc and you are done already.

## How shc runs the script

An shc binary does two `execvp()` calls:

1. It re-executes itself as `bash -c "exec './start' \"\$@\""` (an anti-debug trick).
2. The second run decrypts the script and calls `execvp("/bin/bash", ["./start", "-c", "<padding + script>", "./start", args...])`.

So the whole script is `argv[2]` of the second `execvp()`. shc puts a few hundred spaces in front of it so that it does not show in `ps` output at first glance.

## Hook execvp with LD_PRELOAD

The hook lets the first (self re-exec) call through, writes the arguments of the second call to a file and exits before bash ever starts. Nothing from the script runs.

Work in an empty directory, not where the binary lives:

```bash
mkdir -p ~/shc-dump/empty && cd ~/shc-dump
cp /path/to/start ./start_bin && chmod +x start_bin
```

```bash
cat > hook.c <<'EOF'
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <dlfcn.h>

int execvp(const char *f, char *const argv[]) {
  /* first exec: shc re-launching itself, let it through */
  if (argv[1] && argv[2] && !strcmp(argv[1], "-c") && !strncmp(argv[2], "exec '", 6)) {
    int (*real)(const char *, char *const[]) = dlsym(RTLD_NEXT, "execvp");
    return real(f, argv);
  }
  /* second exec: dump the script and stop */
  FILE *o = fopen(getenv("DUMP_OUT"), "w");
  fprintf(o, "FILE=%s\n", f);
  for (int i = 0; argv[i]; i++) fprintf(o, "=== argv[%d] ===\n%s\n", i, argv[i]);
  fclose(o);
  _exit(0);
}
EOF
gcc -shared -fPIC -o hook.so hook.c -ldl
```

Run the binary with the hook and an empty `PATH`. The empty `PATH` is the second safety net: if the hook ever missed, `mysql`, `redis-server` or whatever the script calls would not be found.

```bash
env -i PATH=$PWD/empty DUMP_OUT=$PWD/dump.txt LD_PRELOAD=$PWD/hook.so ./start_bin PASS MEM USER
```

The arguments (`PASS MEM USER`) are placeholders, they only end up in the dump. `dump.txt` now looks like this:

```
FILE=/bin/bash
=== argv[0] ===
./start_bin
=== argv[1] ===
-c
=== argv[2] ===
                              ...spaces...#!/bin/bash

DB_USER="..."
...
=== argv[3] ===
./start_bin
```

## Save the script

Take everything between `argv[2]` and `argv[3]` and strip the leading padding:

```bash
awk '/^=== argv\[2\] ===$/{f=1;next} /^=== argv\[3\] ===$/{f=0} f' dump.txt | sed '1s/^ *//' > start.sh
chmod +x start.sh
```

## Verify the result

```bash
head -3 start.sh
bash -n start.sh && echo syntax-ok
```

The first line should be the original shebang (`#!/bin/bash`) and `bash -n` should print `syntax-ok`. In our case the recovered script was not the same as `restart.sh`, which we had thought was its twin: the binary held a newer version that read and decrypted the existing password instead of overwriting it. A rewrite from memory would have lost that.

## What this means for shc

shc is obfuscation, not protection. Anyone who can run the binary can read the script, and on a busy server a plain `ps auxww` or `cat /proc/<pid>/cmdline` while it runs shows it too. Our script had database credentials and an encryption key in it, which is exactly what shc is often used to "hide". Keep secrets in a root-only config file (`chmod 600`) that the script sources, and keep the script itself in git, so a deleted file is one `git checkout` away.
