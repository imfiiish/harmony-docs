---
title: "How do I resolve the 'The required attribute module-srcPath is missing' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-137
fileName: faqs-compiling-and-building-137
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:41"
---
# How do I resolve the "The required attribute module-srcPath is missing" error?

**Symptom**

The "The required attribute module-srcPath is missing" error is reported during compilation.

**Possible Causes**

The **build-profile.json5** file does not contain the relative path of the module, that is, the **module-srcPath** field is missing.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/07Vu0_v8S6-y21JgSE23oQ/en-us_image_0000002229758669.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3DCCC7930C4123A1E6EC705B479E6EFDD0FF9D8DD6B1DF0D15D1E9ED81E0B0E)

**Solution**

Open the **build-profile.json5** file in the root directory of the project and ensure that the **srcPath** field exists under **module** and is not empty.
