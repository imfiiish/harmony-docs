---
title: "How do I resolve the 'The required attribute: module-name is missing' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-136
fileName: faqs-compiling-and-building-136
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:41"
---
# How do I resolve the "The required attribute: module-name is missing" error?

**Symptom**

The "The required attribute: module-name is missing" error is reported during compilation.

**Possible Causes**

1. The module name is missing in the build-profile.json5 file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/hOsu2F2PQvKTIjk-zy1VVw/en-us_image_0000002229758649.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=86A69E9A20874EE391A6F1AED95E9CA709F649096D60B962E82DB91CFCE1B2B1)
2. The module name is not set when the module is dynamically added to the hvigorconfig.ts file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/Eeavrg7EQgqOwTAGjwQCtA/en-us_image_0000002194158776.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=91A8D57EB9E2415E3E5DA2409ABF4111692D66B05424290FC059F8EA0BB5BCB3)

**Solution**

1. Open the build-profile.json5 file in the root directory of the project, and ensure that the name field exists under module and is not empty.
2. Open the hvigorconfig.ts file in the root directory of the project and ensure that the name parameter of includeNode exists and is not empty.

**Reference**

[Hvigor Script Files](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-life-cycle#section810245135914)
