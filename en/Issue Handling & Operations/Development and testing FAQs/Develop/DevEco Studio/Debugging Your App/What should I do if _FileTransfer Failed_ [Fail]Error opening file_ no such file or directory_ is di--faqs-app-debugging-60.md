---
title: "What should I do if 'FileTransfer Failed: [Fail]Error opening file: no such file or directory' is displayed during HAP installation on DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-60
fileName: faqs-app-debugging-60
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:35"
---
# What should I do if "FileTransfer Failed: [Fail]Error opening file: no such file or directory" is displayed during HAP installation on DevEco Studio?

**Symptom**

The error message "FileTransfer Failed: [Fail]Error opening file: no such file or directory" is displayed during HAP installation on DevEco Studio.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/CEz9G_vOQauIblbmaye6yQ/en-us_image_0000002356774736.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCA227814AD798950EAEBE7332AD2833CD09DE09BA5631029A8FC569B3CF5E06)

**Solution**

The issue arises because the installation package at the specified path does not exist. You can check whether the signed HAP file has been built successfully, modify the signature configuration, and then install it again.

**Reference**

[Signing the HAP or APP File](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-building-app#section103321051433)
