---
title: "What should I do if 'FileTransfer Failed: [Fail]Error opening file: operation not permitted' is displayed during HAP installation on DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-61
fileName: faqs-app-debugging-61
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:35"
---
# What should I do if "FileTransfer Failed: [Fail]Error opening file: operation not permitted" is displayed during HAP installation on DevEco Studio?

**Symptom**

The error message "FileTransfer Failed: [Fail]Error opening file: operation not permitted" is displayed during HAP installation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/ksmphU_gSnevKnLkGvwpmg/en-us_image_0000002557334391.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECD83E9D5F07583E3F434BE874A918207D464DEE769E95AB241D247130F8CBE8)

**Solution**

The issue occurs because you do not have the permission to access the path where the HAP installation package is stored.

1. On Windows, move the project out of drive C and install it again.

2. On macOS, grant DevEco Studio the full disk access permission: go to **System Preferences** > **Security & Privacy** > **Privacy** > **Full Disk Access**, select DevEco Studio in the list, and restart it.
