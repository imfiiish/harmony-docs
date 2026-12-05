---
title: "How do I resolve the 'This project is in the FA model and does not allow for external dependencies.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-153
fileName: faqs-compiling-and-building-153
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "This project is in the FA model and does not allow for external dependencies." error?

**Symptom**

The "This project is in the FA model and does not allow for external dependencies." error is reported during compilation.

**Possible Causes**

In the **build-profile.json5** file of the project developed in the FA model, the value of the **srcPath** field contains a reference to an external project module.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/zN-WE8aXRAul3F6YGP5EBA/en-us_image_0000002194318412.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=58C2CF8B5A196975AFE88991D7B66C2005B85239C4EB554FD3A01D7AD6F380E4)

**Solution**

In the **build-profile.json5** file located in the project root directory, identify and remove any references to external project modules from the **srcPath** field.
