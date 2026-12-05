---
title: "What should I do if exception occurs when I run the hdc file send command?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-74
fileName: faqs-compiling-and-building-74
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# What should I do if exception occurs when I run the hdc file send command?

**Symptom**

Run the **hdc file send** command to send HAP and HSP files to the mobile phone, but these files turn into 3.4 KB folders on the phone. A parsing error is reported when the **install** command is run. Click the green triangle button in the upper right corner in DevEco Studio. After the application is built, run the **hdc file send "./entry/build/default/outputs/default/entry-default-signed.hap" "data/local/tmp/app/entry-default-signed.hap"** command in the root directory of the project. However, the file passed to the phone is still not a single HAP file. The directory structure is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/cn6waE6vTOGeQ28s85Mg6g/en-us_image_0000002229758677.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=06816B6D9C584AD6F66646328FBBCC6C50DC568BEC51D26E71D2AB077E5EC67D)

**Solution**

The path used in the command must be an absolute path (separated with back slashes) instead of a relative path (separated with forward slashes).

Copy the absolute path in DevEco Studio. Copy the path as follows:

Right-click the file to be sent and choose **Copy Path**/**Reference...** > **Absolute Path**, or press **Ctrl+Shift+C**.
