---
title: "What should I do if 'Operation not permitted' is reported during compilation in DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-78
fileName: faqs-compiling-and-building-78
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# What should I do if "Operation not permitted" is reported during compilation in DevEco Studio?

**Symptom**

After the DevEco Studio is installed, "Operation not permitted" is reported multiple times. The error message is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/gDMo6ra2RlqvuKAhe9s6Vg/en-us_image_0000002194158416.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BF634FE396B198E7E354A0266441FAB687B1980BC923304767E6B6A3AAE6BE8)

**Root Cause**

The macOS has restrictions on file access.

**Solution**

Run the following command to check whether the **com.example.myapplication** identifier exists:

**xattr -l /path/to/es2abc**

Run the following command to delete the identifier:

**xattr -d com.example.myapplication/path/to/es2abc**
