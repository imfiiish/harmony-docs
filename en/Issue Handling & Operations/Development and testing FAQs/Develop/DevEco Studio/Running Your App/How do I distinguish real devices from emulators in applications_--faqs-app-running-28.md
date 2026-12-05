---
title: "How do I distinguish real devices from emulators in applications?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-28
fileName: faqs-app-running-28
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-11-13 02:32:09"
---
# How do I distinguish real devices from emulators in applications?

**Symptom**

When debugging applications, you may need to distinguish real devices from emulators. In this case, you can check specific system attributes or environment variables.

**Solution**

In applications, you can use the **productModel** attribute of the [@ohos.deviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-device-info) module to distinguish real devices from emulators. For emulators, the value of **productModel** is **emulator**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/PlMXN-nBRp6yysVatkJiyg/en-us_image_0000002592204554.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F4E5A63D8B714EFAD656BF671E5363B3F81EC66D6F05E28985521A4972F890F)
