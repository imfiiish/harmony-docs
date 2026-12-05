---
title: "How do I resolve the 'The reason and usedScene attributes are mandatory for user_grant permissions.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-158
fileName: faqs-compiling-and-building-158
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "The reason and usedScene attributes are mandatory for user_grant permissions." error?

**Symptom**

The "The reason and usedScene attributes are mandatory for user_grant permissions." error is reported during compilation.

**Possible Causes**

The **reason** and **usedScene** field is not configured as expected for permissions of the user_grant type in the **module.json5** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/aU-WT6oxSdycOZheKMt7tw/en-us_image_0000002194158708.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=8885A0400B5B01ED37E7995F8239BC3BBB6E8F78E19BEE5503913C6D5DD43069)

**Solution**

For HAP modules, make sure both the **reason** and **usedScene** fields are configured under **requestPermissions** in the **module.json5** file.

For HAR and HSP modules, make sure the **reason** field is configured under **requestPermissions** in the **module.json5** file.
