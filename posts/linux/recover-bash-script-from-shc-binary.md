---
title: "Recover the bash script from an shc compiled binary"
description: "A bash script was deleted and only its shc compiled binary was left. How to get the original script back with an LD_PRELOAD hook, without running it."
date: "2026-12-21T16:00:00+01:00"
categories: ["linux"]
tags: ["Bash scripting", "Security"]
---

If you lost a bash script but still have the binary made with [shc](https://github.com/neurobin/shc), you can get the original script back. shc only encrypts the script, and when the binary runs it gives the plain text to `bash -c`. A small `LD_PRELOAD` hook catches it there, before anything from the script runs.

I needed it when someone deleted `start.sh` on one of our Redis servers and only the compiled `start` was left. Tested on Ubuntu 20.04.

## Check that it is an shc binary

```bash
file start
strings -n 6 start | grep -E 'execvp|argv\[0\]'
```

You should see `execvp` and the shc error message:

```
execvp
E: neither argv[0] nor $_ works.
```

If you see the text of the script, it isn't shc and you can just copy it.

## How shc runs the script

It calls `execvp()` twice:

1. First it starts itself again through `bash -c "exec './start' ..."`.
2. Then it decrypts the script and runs `/bin/bash -c "<spaces + script>"`.

So the whole script is an argument of the second call. The spaces are there to hide it in the `ps` output.

## Make the hook

Work on a copy, in a new directory:

```bash
mkdir -p ~/shc-dump/empty && cd ~/shc-dump
cp /path/to/start ./start_bin && chmod +x start_bin
```

The hook lets the first call through, writes the second one to a file and exits:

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

## Run the binary with the hook

```bash
env -i PATH=$PWD/empty DUMP_OUT=$PWD/dump.txt LD_PRELOAD=$PWD/hook.so ./start_bin PASS MEM USER
```

`PASS MEM USER` are just placeholders for the arguments of the script. `PATH` points to an empty directory on purpose: if the hook misses, commands like `mysql` or `redis-server` are not found by name. If you don't know what the script does, run this on a test machine.

`dump.txt` looks like this:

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

Take the part between `argv[2]` and `argv[3]` and remove the spaces from the start:

```bash
awk '/^=== argv\[2\] ===$/{f=1;next} /^=== argv\[3\] ===$/{f=0} f' dump.txt | sed '1s/^ *//' > start.sh
chmod +x start.sh
```

## Check that it works

```bash
head -3 start.sh
bash -n start.sh && echo syntax-ok
```

The first line should be the original `#!/bin/bash`, and the second command should print `syntax-ok`.

In our case it was worth it. We thought that `restart.sh` was the same script, but the binary had a newer version, which reads the existing password and doesn't overwrite it.

## Don't use shc to hide passwords

Anyone who can run the binary can read the script. While it runs, `ps auxww` can show it too. Ours had database credentials and an encryption key inside.

Keep passwords in a separate file that only root can read (`chmod 600`), and keep the script in git.
