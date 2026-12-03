---
title: "Restart a VPS in Virtualizor"
description: "Three ways to reboot a Virtualizor VPS: Manage > Restart in the panel, virsh shutdown and start on the node, or shutdown -r now inside the VPS."
date: "2021-02-22T12:35:37+00:00"
updated: "2022-02-22T12:45:20+00:00"
categories: ["virtualizor"]
image: "/blog/media/2022/02/image-2.png"
---

To restart a VPS from Virtualizor GUI, locate the VPS and click on Manage &gt; Restart

![](/blog/media/2022/02/image-1.png)

![](/blog/media/2022/02/image-3.png)

---

To restart VPS from the Virtualizor node terminal, run:

```
virsh shutdown VM_ID
virsh start VM_ID
```

---

To restart VPS from it’s terminal, run:

```
shutdown -r now
```
