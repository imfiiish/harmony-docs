---
title: "What should I do if uninstalling an application on the local Emulator shows success, but it was not actually uninstalled?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-4
fileName: faqs-app-running-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:19"
---
# What should I do if uninstalling an application on the local Emulator shows success, but it was not actually uninstalled?

**Symptom**

Uninstalling an application on the local Emulator shows success, but it was not actually uninstalled.

**Solution**

The application cannot be uninstalled if the Emulator disk space is full. The disk space may be insufficient when the **hdc file send local remote** command is frequently used to push files to the Emulator.

You can use the following two methods:

- Method 1: Delete the files that are no longer used from the Emulator. You can run the hdc shell [COMMAND] command to delete related files. For details about hdc, see hdc.
- Method 2: Delete the local Emulator and create a new one. If the local Emulator is used to push large files or applications, you are advised to increase the internal storage (ROM) when creating the Emulator.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/f2-lF_VbTUiD7viweokcdA/en-us_image_0000002194318364.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E84F89EB0D22A0E0A7789720B5FC25C4D6544E8A429184D4C23A98653DB58F8)
