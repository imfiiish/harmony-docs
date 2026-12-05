---
title: "How do I resolve the 'Duplicate 'Module-Abilities' object names detected.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-167
fileName: faqs-compiling-and-building-167
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:43"
---
# How do I resolve the "Duplicate 'Module-Abilities' object names detected." error?

**Symptom**

The "Duplicate 'Module-Abilities' object names detected." error is reported during compilation.

**Possible Causes**

There are duplicate names among the ability objects in the **abilities** array in the **module.json5** file of the dependent HAR module.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/OovqPzaURw-Je_LqD0qkWg/en-us_image_0000002194158504.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=3631D0154913E1C708ACCB4614FB4A3DFD3C553C4DEB6DDF9BAEB4BD414BDC03)

**Solution**

Open the **module.json5** file of the dependent HAR module and make sure each ability object in the **abilities** array has a unique name.
