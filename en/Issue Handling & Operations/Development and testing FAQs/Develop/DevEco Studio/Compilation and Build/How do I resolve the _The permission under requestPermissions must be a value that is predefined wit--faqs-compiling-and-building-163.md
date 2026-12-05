---
title: "How do I resolve the 'The permission under requestPermissions must be a value that is predefined within the SDK or a custom one that you have included under definePermissions.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-163
fileName: faqs-compiling-and-building-163
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:43"
---
# How do I resolve the "The permission under requestPermissions must be a value that is predefined within the SDK or a custom one that you have included under definePermissions." error?

**Symptom**

The "The permission under requestPermissions must be a value that is predefined within the SDK or a custom one that you have included under definePermissions." error is reported during compilation.

**Possible Causes**

The permission name under **requestPermissions** in the **module.json5** file is invalid or the permission is not supported by the current version.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/U3khkKGjTz-0QSpmf3p4gg/en-us_image_0000002229604097.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAA5FF2578BA3F9CB22A8AD9B31617FBA6FF67AC0117EEFB5354950A92B2435C)

**Solution**

Update the value of the **name** field under **requestPermissions** to a valid permission name, either predefined in the SDK or custom-defined under **definePermissions**. If the permission is not supported by the current version, you are advised to upgrade the API version.

For example, if you use the [ohos.permission.START_WINDOW_BELOW_LOCK_SCREEN](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all#ohospermissionstart_window_below_lock_screen) permission in DevEco Studio 6.0.0 Release, but this permission is supported since API version 21, you are advised to update DevEco Studio to DevEco Studio 6.0.1 Release or later from the [download center](https://developer.huawei.com/consumer/en/download/).
