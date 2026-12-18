---
title: "Fix: Podman database graph driver does not match our graph driver"
description: "Why Podman refuses to start with a graph driver mismatch on a fresh VPS cloned from a template, and how to reset its storage state before writing storage.conf."
date: "2024-09-12T10:00:00+02:00"
updated: "2026-12-18T10:00:00+01:00"
categories: ["linux", "podman", "openpanel"]
tags: ["Ubuntu", "Debian", "Bash scripting"]
---

Podman stores the storage driver it was first run with in its own database, and if `storage.conf` later says something else, every `podman` command fails with a "graph driver does not match" error. The fix is `podman system reset -f`, run **before** you change `storage.conf`, and on servers cloned from a VPS template you need it even on the very first install.

I hit this while testing the OpenPanel installer on VPS providers: a brand new server, Podman never touched by me, and `podman info` still failed. This post explains where the old state comes from and why `PODMAN_INSTALL.sh` now resets Podman storage unconditionally.

## The error

On current Podman (5.x and 6.x, SQLite database) it is a hard error:

```
Error: database graph driver "vfs" does not match our graph driver "overlay": database configuration mismatch
```

Older Podman with the BoltDB database (and some code paths in current versions) logs it like this and silently uses the driver from the database instead of yours:

```
ERRO[0000] User-selected graph driver "overlay" overwritten by graph driver "btrfs" from database - delete libpod local files ("/var/lib/containers/storage") to resolve.  May prevent use of images created by other tools
```

The driver names change (`vfs`, `btrfs`, `overlay`), the cause is the same. Both messages are in [libpod/sqlite_state.go](https://github.com/containers/podman/blob/main/libpod/sqlite_state.go) and [libpod/runtime.go](https://github.com/containers/podman/blob/main/libpod/runtime.go).

## Why it happens

The first time Podman runs, it writes a row into its database with the OS, static dir, tmp dir, graph root, run root, **graph driver** and volume path. On every later run it compares that row with the current configuration and refuses to continue if any field differs. This protects you from Podman looking for images and layers in a driver that never created them.

The database lives in the `libpod` folder inside the graph root:

| Mode | Database |
|---|---|
| rootful | `/var/lib/containers/storage/libpod/db.sql` |
| rootless | `~/.local/share/containers/storage/libpod/db.sql` |

Podman before 6.0 could also use `bolt_state.db` in the same folder. Podman 6 dropped BoltDB and migrates it to SQLite automatically.

So you get the mismatch when:

- You change `driver` in `/etc/containers/storage.conf` after Podman was already used (the classic case, btrfs to overlay, or vfs to overlay once `fuse-overlayfs` is installed).
- A rootless user ran Podman before `fuse-overlayfs` or kernel overlay support was available, so Podman picked `vfs`.
- **The server was cloned from a template that already had Podman state in it.** This is the one that surprised me.

### Fresh VPS, old Podman state

Many VPS providers do not install the OS on each new server, they clone a golden image. If whoever built that image installed Podman and ran anything (even `podman info` from a test script), the database in `/var/lib/containers/storage/libpod/` was cloned too, with whatever driver that machine had. I have seen databases where the graph driver field is an empty string.

Your install script then writes its own `storage.conf`, runs Podman for the first time (as far as you know), and it fails on a server that is ten minutes old. You cannot detect this with "is Podman installed?" or "is this a repair run?" checks, because the state was there before your script ran.

## The fix

Run the reset with the configuration the old state was created with, then write your new `storage.conf`:

```bash
podman system reset -f
```

`podman system reset` removes all containers, pods, images, networks, volumes and build cache, and deletes the configured `graphroot` and `runroot` directories, database included. On a new server there is nothing to lose. On a server in use, this deletes everything Podman owns, so back up volumes first (`podman volume export`).

The order matters. From the [podman-system-reset man page](https://docs.podman.io/en/latest/markdown/podman-system-reset.1.html): reset reads the **current** configuration to know what to delete, and it must run before you change `driver`, `static_dir`, `tmp_dir` or `volume_path`. If you edit `storage.conf` first and point it to a new graph root, reset cleans the new (empty) location and the old database stays where it was.

For a rootless user, run the same command as that user (not with sudo):

```bash
podman system reset -f
```

### If reset itself fails

When the configuration was already changed, or the state is too broken for Podman to load, remove the storage by hand. Rootful:

```bash
umount /var/lib/containers/storage/overlay 2>/dev/null
umount /var/lib/containers/storage/btrfs 2>/dev/null
rm -rf /var/lib/containers/storage/* /run/containers/storage/*
```

Rootless, as the user:

```bash
rm -rf ~/.local/share/containers/storage /run/user/$(id -u)/containers
```

Some older guides tell you to delete `~/.local/share/containers/libpod`. On current Podman that folder is not where the database is (it is under `storage/libpod`), so deleting it changes nothing.

Do not try to "fix" it by setting `driver` in `storage.conf` to whatever the database says. That makes the error go away, but you end up on a driver you did not choose (often `vfs`, which copies every layer in full and eats disk space).

## How the OpenPanel installer handles it

`podman_setup()` in the OpenPanel [PODMAN_INSTALL.sh](https://github.com/stefanpejcic/OpenPanel/blob/main/PODMAN_INSTALL.sh) does it in this order:

1. `podman system reset -f` at the very start, on every install, not only with `--repair`. Inherited template state is the reason.
2. Recreate `/var/lib/containers` with the default SELinux context (`install -d -Z`).
3. Empty `/var/lib/containers/storage` and `/run/containers/storage`.
4. Only then write `/etc/containers/storage.conf` with `driver = "overlay"` and the graph root.
5. Run `podman info`. If it still fails with `graph driver ... does not match` or `database configuration mismatch`, reset again, wipe both storage folders and retry once before giving up.

The relevant part:

```bash
run podman system reset -f
install -d -Z /var/lib/containers
# ...
find /var/lib/containers/storage /run/containers/storage -mindepth 1 -delete 2>/dev/null || true
cat > /etc/containers/storage.conf <<EOF
[storage]
driver = "overlay"
graphroot = "/var/lib/containers/storage"
runroot = "/run/containers/storage"
EOF
# ...
if ! podman_info_err=$(podman info 2>&1 >/dev/null); then
    if [[ "$podman_info_err" == *"graph driver"*"does not match"* || "$podman_info_err" == *"database configuration mismatch"* ]]; then
        run podman system reset -f
        rm -rf /var/lib/containers/storage/* /run/containers/storage/* 2>/dev/null || true
        podman info >/dev/null 2>&1 || die 1 "podman failed to initialize"
    fi
fi
```

If you write your own installer on top of Podman, copy the idea, not just the command: reset first, configure second, verify third.

## Check that it worked

Podman should start without errors and report the driver from your `storage.conf`:

```bash
podman info --format '{{.Store.GraphDriverName}} {{.Store.GraphRoot}}'
```

```
overlay /var/lib/containers/storage
```

To see what the database recorded (handy when the error comes back after a provider migration or restore), read the config row directly:

```bash
sqlite3 /var/lib/containers/storage/libpod/db.sql 'SELECT GraphDriver, GraphRoot FROM DBConfig;'
```

```
overlay|/var/lib/containers/storage
```

Both should match `storage.conf`. If the database row shows a different driver or an empty value, the state is from somewhere else and needs the reset above.
