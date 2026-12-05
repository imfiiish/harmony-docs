---
title: "How do I resolve the 'useNormalizedOHMUrl can be true only when Compatible SDK Version is 5.0.0 (12) or later' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-142
fileName: faqs-compiling-and-building-142
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:41"
---
# How do I resolve the "useNormalizedOHMUrl can be true only when Compatible SDK Version is 5.0.0 (12) or later" error?

**Symptom**

The "useNormalizedOHMUrl can be true only when Compatible SDK Version is 5.0.0 (12) or later" error is reported during compilation.

**Possible Causes**

This is because **useNormalizedOHMurl** is incorrectly set to **true** when **compatibleSdkVersion** is earlier than 5.0.0(12).

**Solution**

Check the **compatibleSdkVersion** configuration in the project-level **build-profile.json5** file. If it is 4.1.0(11) or an earlier version, set [useNormalizedOHMUrl](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section13181758123312) to **false**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/8kGxs7WRQRqojil3DwaKIA/en-us_image_0000002363676020.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8D616908CECCA369E354FD68723C6C54206E90C53FE7BEF991D7B516E5804CD)
