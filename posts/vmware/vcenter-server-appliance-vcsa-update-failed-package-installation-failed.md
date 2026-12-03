---
title: "vCenter Server Appliance (VCSA) update failed: package installation failed"
description: "When VCSA (vCenter Server Appliance) update failed during a package installation, it is impossible to start/stop VAMI operation. Also rebooting VSCA VM…"
date: "2022-05-30T10:27:00+00:00"
updated: "2022-04-28T10:49:17+00:00"
categories: ["vmware"]
image: "/blog/media/2022/04/image-119.png"
---

![](/blog/media/2022/04/image-116.png)

When [VCSA](https://docs.vmware.com/en/VMware-vSphere/7.0/com.vmware.vcenter.install.doc/GUID-022D8664-FD06-4FC1-88B7-D076B9D5DEE9.html) (vCenter Server Appliance) update failed during a package installation, it is impossible to start/stop VAMI operation. Also rebooting VSCA VM will not solve the issue as vCenter will no longer work.

To solve this, log in to the VCSA appliance via console or SSH and check software_update_state.conf file for pending updates.

```
cat /etc/applmgmt/appliance/software_update_state.conf
```

![](/blog/media/2022/04/image-119.png)

Delete the file and VCSA will resume normal operation and the update is ready to be installed.

```
rm -f /etc/applmgmt/appliance/software_update_state.conf
```
