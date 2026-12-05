---
title: "How do I resolve the 'The local dependency below in module %s is invalid.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-143
fileName: faqs-compiling-and-building-143
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "The local dependency below in module %s is invalid." error?

**Symptom**

The local dependency added to the module is invalid.

**Possible Causes**

When **harLocalDependencyCheck** is set to **true**, external dependencies outside of the module directory are added to the HAR module and the compilation error is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/9qk5cgn0Sp66bRqyy3xjtw/en-us_image_0000002194158324.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADE1BF5AADFADF8C4598EA9B8A2333F198D8B49D9F0DE04D02C626F03643A327)

**Solution**

Open the **oh-package.json5** file in the module directory and make sure the dependencies listed under **dependencies** and **dynamicDependencies** are located within the current module directory.
