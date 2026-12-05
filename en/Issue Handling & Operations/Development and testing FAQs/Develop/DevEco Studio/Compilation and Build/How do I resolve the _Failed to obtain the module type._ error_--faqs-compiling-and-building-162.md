---
title: "How do I resolve the 'Failed to obtain the module type.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-162
fileName: faqs-compiling-and-building-162
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:43"
---
# How do I resolve the "Failed to obtain the module type." error?

**Symptom**

The "Failed to obtain the module type." error is reported during compilation.

**Possible Causes**

In projects developed using the FA model, the **module/distro/moduleType** field is missing or incorrectly configured in the **config.json** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/tuIKViD0SuOQ_whaQRiwaA/en-us_image_0000002229604177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=0487DA646BD058652569D7B584C9E85B4FD3AF6F94AD769D3305EDFCB13B3F9A)

**Solution**

For projects developed using the FA model, make sure the **config.json** file contains a correctly configured **module/distro/moduleType** field.
