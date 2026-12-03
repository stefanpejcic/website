---
title: "vCenter: Host Remediation Failed, failed to download vibs"
description: "vCenter Update Manager failed to remediate ESXi hosts with 'Failed to download vibs'. Add .vib as a MIME type on the web server and set the patch source."
date: "2021-02-14T09:18:31+00:00"
updated: "2021-02-14T09:18:31+00:00"
categories: ["vmware"]
image: "/blog/media/2020/08/import-vmware-1.jpg"
tags: ["Tomcat", "Windows"]
---

If you have recently set-up a new vSphere environment with vCenter Server, you may encounter an error stating that Remediation Failed because a host Failed to download vibs. In our case, the vCenter Server was installed on Server 2008 R2 and the hosts were all ESXi 4.1

This error can be fixed by adding “.vib” files as a MIME type, which makes them able to be downloaded to the host.

It seems as though vCenter has defaulted to using Apache Tomcat Server for most things, including a patch source for Update Manager. So to add the MIME type, you will need to do the following:

Navigate to “Program Files/vmware/infrastructure/tomcat/conf/web.xml” and insert the following:

```
<mime-mapping>
  <extension>vib</extension>
  <mime-type>application/octet-stream</mime-type>
</mime-mapping>
<mime-mapping>
  <extension>sig</extension>
  <mime-type>application/octet-stream</mime-type>
</mime-mapping>
```

After you make the changes, restart the Apache Tomcat service. Re-run the remediation and it should now succeed. You should not need to make any other changes in the environment.

If you want to use IIS instead of Apache, or you need to do more in-depth troubleshooting on patch sources, the KB info below should point you in the right direction.

## Configure an Apache or an IIS Web server as a patch source for vCenter Update Manager

### Details

You can configure either Apache or Internet Information Services (IIS) as a third-party patch source for VMware vCenter Update Manager.

### Solution

To create a third-party patch source for use by the Update Manager server, perform the following steps:

1. Install and set up the Web server software on a machine that the Update Manager server can access.
   For information about setting up an IIS Web server, see the [Microsoft IIS Web site](https://www.iis.net/). For information about setting up an Apache Web server, see the [Apache HTTP Server Project Web site](https://httpd.apache.org/).
2. Create a folder for the patch data under the document root of the Web server, and copy the patches in the folder.
   For example, C:\inetpub\*patch_data*, or C:\Program Files\Apache Software Foundation\Apache2.2\htdocs\*patch_data*.
3. For IIS only, add .vib, .sig, and .xml as allowed MIME types for the Web server.
   For Apache, you can use the default settings and continue with step 6 from the procedure.
   1. Click **Start &gt; Programs &gt; Administrative Tools &gt; Internet Information Services (IIS) Manager**.
   2. In the Internet Information Services (IIS) Manager window, select **IIS Manager Information &gt; *computer_name* (local computer) &gt; Web Sites &gt; Default Web Site**.
   3. Right-click the the patch data folder and select **Properties**.
   4. Click **HTTP Headers &gt; MIME Types**.
   5. Click **New** to add the MIME Types.
   6. In the **Extension** text field, enter .vib, .sig, and .xml. Enter one file extension for each MIME type entry.
   7. In the **MIME Type** field, enter application/octet-stream for .vib and .sig. For .xml, enter text/xml in the **MIME Type** field.
   8. Save the changes.
4. For IIS only, set appropriate permission for the patch data folder.
   For Apache, you can use the default settings and continue with step 6 from the procedure.
   1. In the Internet Information Services (IIS) Manager window, right-click the patch data folder and select **Permissions**.
   2. In the **Advanced Security Settings** dialog box, select the **Allow inheritable permissions from the parent to propagate to this object and all child objects. Include these with entries explicitly defined here** and **Replace permission entries on all child objects with entries shown here that apply to child objects** check boxes.
5. For IIS only, restart the IIS Admin Service in the Services Control Manager.
6. Optionally, verify that you can access the patch data directory in a Web browser.
7. Using the vSphere Client, connect to a vCenter Server system with which Update Manager is registered and select **Home &gt; Solutions and Applications &gt; Update Manager** in the navigation bar.
8. Click the **Configuration** tab in the Update Manager Administration view.
9. Under Patch Download Settings, click **Add Patch Source**.
10. Enter the URL of the patch data folder on the Web server and, optionally, a description for the new patch source.
    For example, http://*ip_address_or_hostname*/*patch_data*/index.xml
11. Click **Validate URL** to validate that Update Manager can access the patch source.
12. Click **OK**.

The new URL is added to the list of patch sources.
