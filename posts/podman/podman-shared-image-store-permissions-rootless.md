---
title: "Podman shared image store: rootless users exit 125 after every root pull"
description: "A read-only Podman image store shared with rootless users breaks after each root pull because images.json is rewritten as 0600. Why it happens and the fix."
date: "2026-12-18T12:00:00+01:00"
categories: ["podman", "linux", "openpanel"]
tags: ["File permissions", "Ubuntu", "Debian"]
---

If rootless Podman users read images from a shared store (`additionalimagestores`), every `podman pull` by root makes that store unreadable for them, and their Podman exits with code 125. The fix is to repair the permissions **after every pull**, not only once after the setup.

On OpenPanel every hosting account has its own rootless Podman. Root pulls Apache, PHP-FPM, MariaDB and the other images once, and all accounts use them read-only, which saves gigabytes. That is where I ran into this.

## The setup

Root pulls into a separate store:

```bash
podman --root /var/lib/containers/shared-storage pull docker.io/library/alpine:latest
```

Users get it through `/etc/containers/storage.conf`:

```ini
[storage]
driver = "overlay"
graphroot = "/var/lib/containers/storage"
runroot = "/run/containers/storage"

[storage.options]
additionalimagestores = [
  "/var/lib/containers/shared-storage"
]
```

Podman never writes to an additional store. Containers and images of the user stay in `~/.local/share/containers/storage`.

## Why every pull breaks it

You run `chmod -R o+rX` once and everything works. Then root pulls one more image and users get errors again.

Podman doesn't edit `images.json` and `layers.json`, it writes a new file with `0600` permissions and renames it over the old one. New layer directories are created with `0700`. So every pull, `rmi`, tag or prune by root brings back root-only permissions.

`umask` and default ACLs don't help, because the mode is set in the [Podman storage library](https://github.com/containers/container-libs/tree/main/storage).

## What users see

- Podman exits with code 125. On OpenPanel, `opencli user-add` fails when it starts Podman for the new user.
- For existing users `podman.socket` stops with `trigger-limit-hit`, and it stays down even after you fix the permissions.

## The fix

Run this after everything that writes to the shared store:

```bash
SHARED_STORE=/var/lib/containers/shared-storage
chmod -R o+rX "$SHARED_STORE"
find "$SHARED_STORE" -name '*.lock' -exec chmod o+rw {} + 2>/dev/null || true
command -v restorecon &>/dev/null && restorecon -R "$SHARED_STORE" >/dev/null 2>&1 || true
```

- `o+rX` lets users read files and enter directories, without making files executable.
- The `*.lock` files are needed because Podman locks them before it reads the store. Read permission is the minimum, our installer adds write too.
- `restorecon` sets the right labels on servers with SELinux.

Then start the sockets that stopped, for each affected user:

```bash
systemctl --user -M USERNAME@ is-failed podman.socket
systemctl --user -M USERNAME@ reset-failed podman.socket podman.service
systemctl --user -M USERNAME@ start podman.socket
```

## If you build something similar

- **Put the fix in the same function as the pull.** A cron job is not enough, a user created between two runs still fails.
- **Pulling many images? Fix after each one**, not at the end.
- **Use a separate `--runroot` for the shared store**, so a cleanup there doesn't touch root's own containers. We use `/run/containers/shared-storage`.
- **Don't give users write access to the whole store.** Any of them could change the images that others run.
- **Start with a clean Podman.** VPS templates sometimes come with old Podman data, see [Podman database graph driver does not match](/blog/linux/podman-graph-driver-database-mismatch/).

## On OpenPanel

You don't have to do anything. The [installer](https://github.com/stefanpejcic/OpenPanel/blob/main/PODMAN_INSTALL.sh) and `opencli` fix the permissions after each image, when a user is added and on boot. Sentinel, our health check, also starts the sockets that are down.

## Check that it works

Pull an image into the shared store, run the fix, then look for files that users can't read:

```bash
find /var/lib/containers/shared-storage ! -perm -o+r | head
find /var/lib/containers/shared-storage -type d ! -perm -o+x | head
```

Both commands should print nothing. The user's socket should be `active`:

```bash
systemctl --user -M USERNAME@ is-active podman.socket
```
