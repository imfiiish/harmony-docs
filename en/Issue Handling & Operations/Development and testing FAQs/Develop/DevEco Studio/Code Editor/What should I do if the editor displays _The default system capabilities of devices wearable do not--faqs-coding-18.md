---
title: "What should I do if the editor displays 'The default system capabilities of devices wearable do not include SystemCapability.ArkUI.ArkUI.Circle' when using the ArcList component on DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-coding-18
fileName: faqs-coding-18
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Code Editor"
updated: "2026-11-13 02:32:09"
---
# What should I do if the editor displays "The default system capabilities of devices wearable do not include SystemCapability.ArkUI.ArkUI.Circle" when using the ArcList component on DevEco Studio?

**Symptom**

When the **ArcList** component is used, the editor reports the following error.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/55c3faIZTve6m4HiK7MfPg/en-us_image_0000002592204358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=13D595B9A85ADEB91EA957359ACEC1C549E6C30BBBB151644E583D28D8042560)

**Solution**

1. Go to the download center to update DevEco Studio to 6.0.1 Release or later.
2. If you still need to use the current version, add the syscap.json configuration file to the src/main directory. For details, see the SysCap development guide.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/ykWnV9x0SrqftkXChtMu1g/en-us_image_0000002592364278.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=D51C6CF38C9D652E54FF9A309B815F8BDC0AFC1BE1CDF49F29CED7BFA4F96124)
