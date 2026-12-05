---
title: "How do I resolve the 'CMake task execution failed' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-160
fileName: faqs-compiling-and-building-160
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "CMake task execution failed" error?

**Symptom**

During CMake task execution, the error message "CMake task execution failed" appears.

**Possible Causes**

The **.cxx** directory need to be manually removed, and the **--version** parameter need to be configured under the **arguments** field in the **build-profile.json5** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/xgna--z2TmeobQajQVZcyA/en-us_image_0000002229604133.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=44BA64C242F90AACD65E90AABED738E6525164A7F26D0DD4074B42C043A9E171)

**Solution**

Delete the **--version** parameter from the **arguments** field.
