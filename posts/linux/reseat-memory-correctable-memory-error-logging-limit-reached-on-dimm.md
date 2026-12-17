---
title: "Dell: Correctable memory error logging limit reached on DIMM"
description: "What Correctable memory error logging limit reached on DIMM means on a Dell PowerEdge, and how to find out if the module, the slot or the motherboard is bad."
date: "2025-06-20T11:11:00+00:00"
updated: "2026-12-17T16:11:08+00:00"
categories: ["linux", "hardware"]
image: "/blog/media/2022/09/chrome_9vA0BiJoTd.jpg"
---

**Correctable memory error logging limit reached** means that one memory module (DIMM) had so many corrected errors that the server stopped logging them. The server still works and no data was lost, because ECC memory fixed the errors, but the module may fail completely. Update the BIOS, then swap the module with another one to see if the problem is in the module or in the slot.

On a [Dell PowerEdge R630](https://www.dell.com/en-us/shop/productdetailstxn/poweredge-r630) server the following error is displayed:

**A3. Reseat memory. Correctable memory error rate exceeded.**

Similar error is displayed on iDRAC:

**Correctable Memory Error Log Limit Reached**

![](/blog/media/2022/09/image-1024x595.png)

The letter and number in the message, here **A3**, are the slot on the motherboard.

## Check that all memory is visible

The first thing to check is if all the RAM is visible on the server:

![](/blog/media/2022/09/image-1.png)

If all RAM is visible and usable, then the problem was detected on time and you should perform the following steps to resolve it.

On Linux you can check it without opening iDRAC:

```
free -h
sudo dmidecode -t memory | grep -E 'Locator|Size|Serial'
```

The second command also prints the serial number of each module, which you need for the warranty.

## Update BIOS and IPMI

Update the service processor firmware (iDRAC) and BIOS for the server. This alone sometimes solves it.

On newer PowerEdge servers (14th generation, like the R640, and later) the BIOS can also repair DDR4 memory by itself. After this error it schedules the repair for the next restart, so [Dell recommends](https://www.dell.com/support/kbdoc/en-us/000053203/what-is-ddr4-self-healing-on-dell-poweredge-servers-with-intel-xeon-scalable-processors) restarting the server first and replacing the module only if the error comes back. The R630 is older and doesn't have this.

Related: [How to upgrade BIOS on Supermicro servers](/blog/hardware/how-to-upgrade-bios-on-supermicro-servers/)

---

## Swap or Replace DIMM

Turn off the server, unplug the power cables and swap the faulty DIMM with another one of the same type. Write down which one went where. Then turn it on and wait to see where the error appears:

- **The error moved to the new slot:** the DIMM is faulty, replace it.
- **The error stayed in the old slot:** the problem is in the slot or in the processor. Check the slot for dust and bent contacts, and if that doesn't help, the motherboard should be replaced.
- **The error is gone:** the DIMM only wasn't seated well. Watch the server for a few more days.

## Clear the log

After the repair clear the log in iDRAC, so you notice if the error comes back:

```
racadm getsel
racadm clrsel
```

`getsel` prints the log and `clrsel` deletes it, so save the output first if you plan to contact Dell support.
