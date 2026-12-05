---
title: "How do I resolve the 'The reason attribute are mandatory for user_grant permissions.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-159
fileName: faqs-compiling-and-building-159
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "The reason attribute are mandatory for user_grant permissions." error?

**Symptom**

The "The reason attribute are mandatory for user_grant permissions." error is reported during compilation.

**Possible Causes**

The **reason** field is not configured as expected for permissions of the user_grant type in the **module.json5** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/xCGy-AEhRcKqL-7xgXGBkg/en-us_image_0000002229758313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2A604B0CD5E647F17EA7CB3E3401232DAA6584F64DD7B23B05AF6CBC6D264A3)

**Solution**

For HAP modules, make sure both the **reason** and **usedScene** fields are configured under **requestPermissions** in the **module.json5** file.

For HAR and HSP modules, make sure the **reason** field is configured under **requestPermissions** in the **module.json5** file.
