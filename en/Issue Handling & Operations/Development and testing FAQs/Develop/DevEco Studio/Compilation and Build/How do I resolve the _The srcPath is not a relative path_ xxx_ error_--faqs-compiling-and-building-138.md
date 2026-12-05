---
title: "How do I resolve the 'The srcPath is not a relative path: xxx' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-138
fileName: faqs-compiling-and-building-138
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:41"
---
# How do I resolve the "The srcPath is not a relative path: xxx" error?

**Symptom**

The value of **srcPath** must be a relative path.

**Possible Causes**

When the **includeNode** API is used in the **hvigorconfig.ts** file, **srcPath** must be a relative path.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/5RbINubNQlGZAflotqjRbg/en-us_image_0000002229604333.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=324A1D7B64C50E586A4BC351AE77D490681515BE2BC7770519060E5548DFCD53)

**Solution**

Open the **hvigorconfig.ts** file, locate the **includeNode** API used to add the target module, and ensure that **srcPath** is specified as a relative path.

**Reference**

[Hvigor Script Files](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section810245135914)
