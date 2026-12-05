---
title: "What should I do if 'Unsupported restricted ACL permission exist in the configuration' is displayed during automatic signing of a HarmonyOS application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-5
fileName: faqs-app-debugging-5
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-11-20 03:44:05"
---
# What should I do if "Unsupported restricted ACL permission exist in the configuration" is displayed during automatic signing of a HarmonyOS application?

**Symptom**

When **Automatically generate signature** is selected in the HarmonyOS application project, the error message "Unsupported restricted ACL permission exist in the configuration" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/N1mtHYioQVGmIpfedn8cpg/en-us_image_0000002622844067.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=456491E97C46B9452F409D9983867DE4404CAE1BC6E5B5D278C21E38F0F87D9A)

**Solution**

The DevEco Studio automatic signature supports only some ACL permissions. The current project uses ACL permissions that are not supported. You are advised to use manual signing.

**Reference**

[ACL Permissions Supported by Automatic Signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-auto#section5301916183411)

[Signing Your App/Service Manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual)
