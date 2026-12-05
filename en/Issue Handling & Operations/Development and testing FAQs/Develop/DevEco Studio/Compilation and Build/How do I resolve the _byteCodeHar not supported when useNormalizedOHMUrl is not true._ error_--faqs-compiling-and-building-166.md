---
title: "How do I resolve the 'byteCodeHar not supported when useNormalizedOHMUrl is not true.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-166
fileName: faqs-compiling-and-building-166
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:43"
---
# How do I resolve the "byteCodeHar not supported when useNormalizedOHMUrl is not true." error?

**Symptom**

The "byteCodeHar not supported when useNormalizedOHMUrl is not true." error is reported during compilation.

**Possible Causes**

The **byteCodeHar** field in the **build-profile.json5** file of the HAR module is set to **true**, but the **useNormalizedOHMUrl** field in the project-level **build-profile.json5** file is not set to **true**, which means bytecode HARs are not supported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/zsMNoUICQbOlLAYC7gfbMA/en-us_image_0000002194318416.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=78BD48D229D3BC64E52CE8DF907B37E7EF4F5CFE7B2A5147F80E15F7CB465FE4)

**Solution**

When the **byteCodeHar** field in the **build-profile.json5** file of the HAR module is set to **true**, set the **useNormalizedOHMUrl** field in the project-level **build-profile.json5** file to **true**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/boXdGm_4SSOiwUGt51MfAw/en-us_image_0000002308297297.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0D6DA851A8089F7143EED4DB66ACCB5D9C2A882C1673ADA642614FEDDDAE582)

**Reference**

[strictMode](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section13181758123312)
