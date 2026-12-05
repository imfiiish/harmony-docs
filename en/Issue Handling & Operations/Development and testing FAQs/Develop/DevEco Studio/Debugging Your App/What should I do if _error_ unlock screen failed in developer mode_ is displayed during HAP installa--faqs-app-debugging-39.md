---
title: "What should I do if 'error: unlock screen failed in developer mode' is displayed during HAP installation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-39
fileName: faqs-app-debugging-39
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:27"
---
# What should I do if "error: unlock screen failed in developer mode" is displayed during HAP installation?

**Symptom**

The error message "error: failed to start ability. error: unlock screen failed in developer mode" is displayed during HAP installation.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/W7xR07uuR8OSWXYwMsY5BA/en-us_image_0000002194317996.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAB14608184659A1BE917931853021CF8F8BDE40232850E819DE6D8A6750F4FF)

**Solution**

This issue occurs when the device is locked and has a lock screen password set. To resolve this, use either of the following methods:

- Method 1: Choose Settings > Display & brightness > SCREEN > Sleep to extend the automatic sleep time.
- Method 2: During application development, avoid setting a lock screen password. This way, the device will automatically wake up and launch the application when it starts.
