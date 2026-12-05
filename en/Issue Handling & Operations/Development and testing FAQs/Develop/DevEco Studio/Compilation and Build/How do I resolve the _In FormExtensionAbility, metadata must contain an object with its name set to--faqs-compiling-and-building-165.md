---
title: "How do I resolve the 'In FormExtensionAbility, metadata must contain an object with its name set to 'ohos.extension.form' and resource set to a second-level resource reference.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-165
fileName: faqs-compiling-and-building-165
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:43"
---
# How do I resolve the "In FormExtensionAbility, metadata must contain an object with its name set to 'ohos.extension.form' and resource set to a second-level resource reference." error?

**Symptom**

The "In FormExtensionAbility, metadata must contain an object with its name set to 'ohos.extension.form' and resource set to a second-level resource reference." error is reported during compilation.

**Possible Causes**

The **metadata** field in the ExtensionAbility of the form type in the **module.json5** file does not contain an object with the name **ohos.extension.form** or does not include the **resource** field.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/Ji_orWV5SRGgVCA7GsRo3w/en-us_image_0000002229758517.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E997E2CD557DBCAF90AA57D7234409822D76D6C61986D0FA5CC605C2ABA2779)

**Solution**

Make sure the **metadata** field contains an object with the name **ohos.extension.form** and a valid **resource** field. For details about the configuration instructions, see [Configuring ArkTS Widget Configuration Files](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration).
