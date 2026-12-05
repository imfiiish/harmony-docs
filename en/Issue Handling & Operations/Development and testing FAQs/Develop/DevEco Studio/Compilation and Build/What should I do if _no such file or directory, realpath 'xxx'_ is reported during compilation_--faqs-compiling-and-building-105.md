---
title: "What should I do if 'no such file or directory, realpath 'xxx'' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-105
fileName: faqs-compiling-and-building-105
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:39"
---
# What should I do if "no such file or directory, realpath 'xxx'" is reported during compilation?

**Symptom**

The error "no such file or directory, realpath 'xxx'" is reported during compilation in DevEco Studio.![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/ZUET_2EnTUi-YWBuXtnWIQ/en-us_image_0000002229758637.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=F82564E38D233A30FEB94219A978C0BD7413A3EA6903BE59151E8E20839D2AD8)

**Solution**

"no such file or directory" is a common error message, indicating that the specified file or directory cannot be found in the current project. The possible causes are as follows:

1. The path where the error is reported does not exist.
2. The file or directory is incorrect, including the file name, directory name, and letter case.
3. The project does not have required permissions to access the file or directory.
