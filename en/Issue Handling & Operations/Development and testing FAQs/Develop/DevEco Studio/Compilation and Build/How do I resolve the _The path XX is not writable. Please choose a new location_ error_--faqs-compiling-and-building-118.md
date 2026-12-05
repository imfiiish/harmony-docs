---
title: "How do I resolve the 'The path XX is not writable. Please choose a new location' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-118
fileName: faqs-compiling-and-building-118
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:40"
---
# How do I resolve the "The path XX is not writable. Please choose a new location" error?

**Symptom**

When DevEco Studio is opened from a .dmg file on macOS, any attempt to build a project results in the error message "The path XX is not writable. Please choose a new location."

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/xlLT-aS8S1WteWi-6mzucA/en-us_image_0000002229604193.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=A06EDF24C2C83EBA7D093A5BA2CB9274AAA5F20EE08170558E85A53050AB9CE0)

**Possible Causes**

Opening DevEco Studio on macOS from the .dmg file launches it in read-only mode, and the files built into DevEco Studio do not have write permissions.

**Solution**

Drag **DevEco-Studio.app** to **Applications** and install DevEco Studio by following the onscreen instructions.
