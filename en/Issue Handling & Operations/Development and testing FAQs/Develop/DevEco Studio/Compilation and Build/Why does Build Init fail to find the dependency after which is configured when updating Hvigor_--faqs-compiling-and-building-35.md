---
title: "Why does Build Init fail to find the dependency after which is configured when updating Hvigor?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-35
fileName: faqs-compiling-and-building-35
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:35"
---
# Why does Build Init fail to find the dependency after which is configured when updating Hvigor?

**Symptom**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/aqnF2RGdSfGzEYswGKbsTA/en-us_image_0000002194158852.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=810BEDF73AE51472D647DB8DA91921FC150D67DD570F388E4826F1E8EA9CDC5D)

**Solution**

This issue occurs because the project uses Hvigor 3.3.0 or a later version, but the **hvigor-wrapper.js** version is too old and incompatible with Hvigor. The incompatibility scenarios are as follows:

- Scenario 1: For DevEco Studio earlier than 4.0 Canary2, only Hvigor is downloaded during synchronization while the dependencies listed under dependencies (hvigor-ohos-plugin) are not downloaded. If you want to update Hvigor without updating DevEco Studio, only Hvigor rather than hvigor-ohos-plugin can be downloaded. In this case, update DevEco Studio to DevEco Studio NEXT Developer Preview1 or a later version.
- Scenario 2: For projects created using DevEco Studio earlier than 4.0 Beta1, you need to update Hvigor. In this case, use DevEco Studio NEXT Developer Preview1 or a later version to open a historical project, modify Hvigor and the plugin version numbers in hvigor-config.json5, and click Sync. During the synchronization, the system will remind you to update Hvigor and its plugin. After you click the update button, Hvigor and its plugin will be automatically downloaded.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/qm_PklUBSCm6GyEq72VZKg/en-us_image_0000002229758729.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=25011A6CEEC592BFC5A1DEA47E41602D053BF868FBE45F2150EA99898732F334)
