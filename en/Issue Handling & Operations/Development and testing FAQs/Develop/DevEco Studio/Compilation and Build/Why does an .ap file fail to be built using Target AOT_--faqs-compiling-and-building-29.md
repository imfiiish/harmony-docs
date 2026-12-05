---
title: "Why does an .ap file fail to be built using Target AOT?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-29
fileName: faqs-compiling-and-building-29
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:34"
---
# Why does an .ap file fail to be built using Target AOT?

**Symptom**

An .ap file fails to be built using Target AOT and "errno: 13" is reported, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/TKX3K2BOStqJa47AZrZJ8Q/en-us_image_0000002229758617.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AE53E3773626FE796B60E244D460AC0A44A67CED956C0DB7ED7AE3544A47A1B)

**Solution**

"errno: 13" indicates that the permission is insufficient. Resolve this issue as follows:

Open the command line tool and run the following command to disable SELinux permission control.

```
hdc shell
setenforce 0
```

The preceding settings will be invalid after a restart. If the device is restarted, perform the above settings again.
