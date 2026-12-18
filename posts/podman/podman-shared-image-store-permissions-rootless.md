---
title: "Podman shared image store: rootless users exit 125 after every root pull"
description: "A read-only Podman image store shared with rootless users breaks after each root pull because images.json is rewritten as 0600. Why it happens and the fix."
date: "2026-12-18T12:00:00+01:00"
categories: ["podman", "linux", "openpanel"]
tags: ["File permissions", "Ubuntu", "Debian"]
---

If root pulls images into a store that rootless Podman users read through `additionalimagestores`, every pull makes that store unreadable for them again, and their Podman exits with code 125 until someone fixes the permissions. The fix is to make the store world-readable **after every pull**, not once after setup.

OpenPanel runs one rootless Podman per hosting account, and pulling Apache, PHP-FPM, MariaDB and the rest once per account would waste gigabytes. So root pulls them once into `/var/lib/containers/shared-storage` and every account uses it read-only. This post is about the permission bug that comes with that setup and how the installer and `opencli` deal with it.

## The setup

Root pulls into the shared store with its own `--root`:

```bash
podman --root /var/lib/containers/shared-storage pull docker.io/library/alpine:latest
```

Users see those images through `additionalimagestores` in `/etc/containers/storage.conf`:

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

An additional image store is read-only for Podman: it can run containers from those images but never writes there. The user's own containers and any images the user pulls go into the user's own storage under `~/.local/share/containers/storage`. See [containers-storage.conf(5)](https://github.com/containers/container-libs/blob/main/storage/docs/containers-storage.conf.5.md).

For this to work, the user needs read access to the store's metadata (`overlay-images/images.json`, `overlay-layers/layers.json`), the layer directories, and the `*.lock` files next to the metadata.

## What breaks it

You run `chmod -R o+rX` on the store once, everything works, a user is created, their containers start. Then root pulls one more image (an update, a new PHP version, the installer prefetching images in the background) and the next user created fails, or existing users' Podman stops starting.

The reason is in [containers/storage](https://github.com/containers/container-libs/tree/main/storage), the library Podman uses for images and layers:

- `images.json` and `layers.json` are written with `ioutils.AtomicWriteFile(..., 0o600)`. Atomic write means a new temporary file is created and renamed over the old one, so the `o+r` you set earlier is gone. The new file is `0600 root:root`.
- New layer and image directories are created with `os.MkdirAll(..., 0o700)`.

So every write by root (pull, `rmi`, tag, prune) puts back root-only permissions on exactly the files every user needs. `umask` does not help (the mode is already 0600 before the umask is applied), and neither does a default ACL on the folder (the 0600 mode caps what the ACL can grant).

### What users see

The rootless Podman cannot read `images.json` in the shared store and exits with code 125 (Podman's "error in Podman itself" exit code). How that shows up:

- `opencli user-add` fails when it starts the new user's Podman for the first time.
- For existing users, Podman runs through socket activation (`podman.socket` starts `podman.service` on each API call). When the service keeps exiting with 125, systemd stops the socket with `trigger-limit-hit`, and it stays down after the permissions are fixed. Every compose or API call for that user fails until the socket is started again.

## The fix

Make the store readable again, right after every operation that writes to it:

```bash
SHARED_STORE=/var/lib/containers/shared-storage
chmod -R o+rX "$SHARED_STORE"
find "$SHARED_STORE" -name '*.lock' -exec chmod o+rw {} + 2>/dev/null || true
command -v restorecon &>/dev/null && restorecon -R "$SHARED_STORE" >/dev/null 2>&1 || true
```

What each line does:

| Command | Why |
|---|---|
| `chmod -R o+rX` | read on files, read and enter (`X`) on directories, without making regular files executable |
| `chmod o+rw` on `*.lock` | Podman takes a read lock on `images.lock` and `layers.lock` before it reads the metadata. The read-only lock opens the file with `O_RDONLY\|O_CREATE`, so the lock files must already exist and be readable. Read is the minimum; the installer also adds write |
| `restorecon -R` | on SELinux systems, new files and directories from the pull get the right container label (does nothing without SELinux) |

In the OpenPanel [PODMAN_INSTALL.sh](https://github.com/stefanpejcic/OpenPanel/blob/main/PODMAN_INSTALL.sh) these lines are the `open_shared_store()` function. It is called:

- once when the store is created, before `storage.conf` points to it,
- after the system images (alpine, bind9) are pulled,
- after **each** image in the background prefetch, not once at the end. The prefetch runs while the installer continues, and a user can be created while it is still pulling. A fix at the end of the batch would leave a window where the store is broken.

`opencli` does the same in its own code: `FixSharedPerms()` runs after every image `opencli docker-update` copies into the shared store, when a user is added and when containers are started on boot. The image cleanup in Sentinel runs `chmod -R o+rX` after every image it deletes from the shared store.

### Bring the users' sockets back

After the permissions are fixed, sockets that hit `trigger-limit-hit` do not come back by themselves. For each affected user:

```bash
systemctl --user -M USERNAME@ is-failed podman.socket
systemctl --user -M USERNAME@ reset-failed podman.socket podman.service
systemctl --user -M USERNAME@ start podman.socket
```

`is-failed` prints `failed` for a socket that gave up. On OpenPanel, Sentinel's socket check fixes the shared store permissions first and then does this for every user whose socket is down, so you do not have to loop over users by hand.

## If you build something similar

Set the store up on a clean Podman state: if the server came from a VPS template with Podman already used, reset it before writing `storage.conf`, see [Fix: Podman database graph driver does not match our graph driver](/blog/linux/podman-graph-driver-database-mismatch/).


- Wrap every root command that writes to the shared store (pull, rmi, prune, tag) in a function that fixes the permissions afterwards. A cron job every few minutes is not enough: a user created in between fails.
- Pull into the shared store with its own run root, so cleanup there does not touch root's own running containers. `opencli` uses `/run/containers/shared-storage` for this.
- Do not give users write access to the whole store to make the problem go away. Any user could then change images every other account runs.

## Check that it worked

Nothing in the store should be unreadable for other users:

```bash
find /var/lib/containers/shared-storage ! -perm -o+r | head
find /var/lib/containers/shared-storage -type d ! -perm -o+x | head
```

Both commands should print nothing. Then check that a user's socket is up:

```bash
systemctl --user -M USERNAME@ is-active podman.socket
```

```
active
```

Pull one more image into the shared store, run the two `find` commands again, and you will see `images.json` show up until the fix runs. That is the quickest way to confirm the fix runs after every pull in your scripts.
