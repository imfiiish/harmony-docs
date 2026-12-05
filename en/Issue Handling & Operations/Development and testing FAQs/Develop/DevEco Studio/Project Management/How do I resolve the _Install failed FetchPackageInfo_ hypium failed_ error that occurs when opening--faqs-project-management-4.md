---
title: "How do I resolve the 'Install failed FetchPackageInfo: hypium failed' error that occurs when opening a historical project?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-project-management-4
fileName: faqs-project-management-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Project Management"
updated: "2026-05-15 01:46:20"
---
# How do I resolve the "Install failed FetchPackageInfo: hypium failed" error that occurs when opening a historical project?

**Symptom**

When a historical project is opened in DevEco Studio, the dependency installation fails and the error message "Install failed FetchPackageInfo: hypium failed" is displayed.

**Solution**

The package name may be incorrect. In the project-level **oh-package.json5** file, change **hypium** in the **devDependencies** field to **@ohos/hypium**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/MLq1Q7UkTR2DTnQPitTOtw/en-us_image_0000002194158560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=29AEA99CE27E273CB89AF4B6575351122B4379879E5AEF0409292482A780D490)

You can run the **ohpm info @ohos/hypium** command in the DevEco Studio terminal to obtain the **@ohos/hypium** version number. The version number is under **dist-tags** in the command output.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/PQNdKErGT-a_JltAYJYIdA/en-us_image_0000002402257997.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=D30DAE20143146B81AD3BB181B477C26D033B84331F5CF55E8CF8705736FAE6D)
