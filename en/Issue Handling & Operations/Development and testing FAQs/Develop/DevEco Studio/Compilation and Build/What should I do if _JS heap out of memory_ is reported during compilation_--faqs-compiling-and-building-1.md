---
title: "What should I do if 'JS heap out of memory' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-1
fileName: faqs-compiling-and-building-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:17"
---
# What should I do if "JS heap out of memory" is reported during compilation?

**Symptom**

"JS heap out of memory" is reported during compilation and build.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/1YyjF1OAT_CDskvox4ktmA/en-us_image_0000002194158628.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=5495A35A8129B5E5E97BEA151A17EFBE1ECAF49AEB79DCB9F75A31B863116D73)

**Solution**

This error occurs due to insufficiency memory when Hvigor is running. If Hvigor 3.1.0 or later is used, you can perform the following operations to change the maximum runtime memory size of Hvigor:

Select **Enable the Daemon for tasks**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/fjn15YIHSWyC5PcVAlDGOQ/en-us_image_0000002194318244.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=F04346625A710CC75F237E9688AD2F38C5F1DC9EDF525F19F9433EA4DCB78B38)

Increase the value of **maxOldSpaceSize** in **hvigor-config.json5** according to the project size, for example, set it to **8192**.
