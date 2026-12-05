---
title: "What should I do if 'ArkTS:WARN: For details about ArkTS syntax errors' is reported during compilation and build?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-30
fileName: faqs-compiling-and-building-30
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:34"
---
# What should I do if "ArkTS:WARN: For details about ArkTS syntax errors" is reported during compilation and build?

**Symptom**

What should I do if ArkTS syntax alarms are reported during project building?

Error message:

1. ERROR: ArkTS:ERROR File: C:/Users/... ,Use "let" instead of "var" (arkts-no-var)
2. ERROR: ArkTS:ERROR File: D:/DTS/MyApplicationAPI12/... ,The "@Sendable" decorator can only be used on "class", "function" and "typeAlias" (arkts-sendable-decorator-limited)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/5vLNJcTNSbS3UeoVQJ2vaA/en-us_image_0000002429325678.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=880D6213AE78F6B6822A47CA6E83A52D172F3FA1EE3637FE825A1D9FA42A7EAF)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/4YwFgQEoT9yUEO16uQvj1g/en-us_image_0000002429485750.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=837DDABBB0E30DC14F912B808D8584228E509D61E5FD8A00BAC48B140173CF7A)

**Solution**

This error indicates that the code contains elements that do not comply with the ArkTS syntax specifications. To address this, refer to the information in the error message to identify the specific issues, or search for corresponding explanations on this website based on the provided syntax rules (such as arkts-no-var and arkts-sendable-decorator-limited), and modify the code to conform to the ArkTS syntax specifications. For details about ArkTS, see [ArkTS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts).
