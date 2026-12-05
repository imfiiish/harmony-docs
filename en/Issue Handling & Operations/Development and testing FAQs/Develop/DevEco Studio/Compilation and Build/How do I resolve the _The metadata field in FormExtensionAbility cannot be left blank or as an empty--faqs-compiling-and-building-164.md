---
title: "How do I resolve the 'The metadata field in FormExtensionAbility cannot be left blank or as an empty array.' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-164
fileName: faqs-compiling-and-building-164
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:43"
---
# How do I resolve the "The metadata field in FormExtensionAbility cannot be left blank or as an empty array." error?

**Symptom**

The "The metadata field in FormExtensionAbility cannot be left blank or as an empty array." error is reported during compilation.

**Possible Causes**

The **metadata** field in the ExtensionAbility of the form type in the **module.json5** file is either empty or set as an empty array.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/nU8cxQ59QTiXuL1U__blkw/en-us_image_0000002194158712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=076651B705533172C96A988FDCD16D102BB8A07064800B8312EA589F7773E9EE)

**Solution**

Make sure the **metadata** field is not empty and is not set as an empty array. For details about the configuration instructions, see [Configuring ArkTS Widget Configuration Files](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration).
