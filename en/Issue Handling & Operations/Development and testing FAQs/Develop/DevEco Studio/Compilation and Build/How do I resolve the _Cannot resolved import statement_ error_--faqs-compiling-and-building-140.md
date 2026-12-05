---
title: "How do I resolve the 'Cannot resolved import statement' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-140
fileName: faqs-compiling-and-building-140
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:41"
---
# How do I resolve the "Cannot resolved import statement" error?

**Symptom**

The error message "Cannot resolved import statement" is displayed during compilation.

**Possible Causes**

When a file is imported, the case is inconsistent. (When the file is imported to a single folder, the **index.ets** file (lowercase) is addressed by default, but only the **index.ets** file (uppercase) exists in the folder.)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/SopyimkgSpurEzWhxTHGgw/en-us_image_0000002194318384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF1C2E0C4F72E3B64B897EFD4740F2EB30D13BA545A12A1078A20ACE71F87EA6)

**Solution**

Check the actual file name in the directory. Ensure that the case matches what is specified in the import statement.
