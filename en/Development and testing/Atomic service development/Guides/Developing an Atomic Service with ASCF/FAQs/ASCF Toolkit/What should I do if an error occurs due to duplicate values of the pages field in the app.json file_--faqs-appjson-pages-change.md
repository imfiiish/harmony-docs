---
title: "What should I do if an error occurs due to duplicate values of the pages field in the app.json file?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-appjson-pages-change
fileName: faqs-appjson-pages-change
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Toolkit"
updated: "2026-11-19 02:50:16"
---
# What should I do if an error occurs due to duplicate values of the pages field in the app.json file?

**Symptom**

Starting from ASCF Toolkit version 1.0.13, a duplication check is performed on the **pages** field in the **app.json** file. If there are duplicate values in the **pages** field, compilation will fail with an error message that states which two values are duplicated.

Compilation error:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/snVI4AN5Qda1ZYSFzNGlLg/en-us_image_0000002818315061.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=228B2E171C9D53773AEC45E547FBA11CB1EEA3CDC6CF18FD9E51DB99FE152280)

**Solution**

Locate the duplicate items according to the error message, remove the duplicates, and recompile the project.
