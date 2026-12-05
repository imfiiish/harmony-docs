---
title: "What should I do if a Build Init error is reported when Hvigor and hvigor-ohos-plugin versions are changed during synchronization?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-34
fileName: faqs-compiling-and-building-34
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:35"
---
# What should I do if a Build Init error is reported when Hvigor and hvigor-ohos-plugin versions are changed during synchronization?

**Symptom**

After configuring the Hvigor and hvigor-ohos-plugin versions, click **Sync**. If the version number is changed again, the download will be repeated, causing a version conflict. As a result, a Build init error is reported and logs are refreshed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/jmaSxiErQb-YLT7UAaTdaw/en-us_image_0000002194158832.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BE3A3B0CD8D383E6F277CC27D1621879740EAAAB03F071F6173D64AA512143A)

**Solution**

This problem occurs because the Hvigor version is changed when **build init** is executed to download Hvigor. When **hvigor.js** is executed, the dependency changes. As a result, the new version is downloaded for the second time, causing an incompatibility problem. You are advised not to change the Hvigor version when executing **Sync** and downloading Hvigor.

Choose **File** > **Sync and Refresh Project** to synchronize again.
