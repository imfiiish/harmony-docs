---
title: "What should I do if 'ERROR: Failed:entry:default@CompileResource' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-5
fileName: faqs-compiling-and-building-5
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:23"
---
# What should I do if "ERROR: Failed:entry:default@CompileResource" is reported during compilation?

**Symptom**

When the HAP module that depends on the HSP is built, the error "ERROR: Failed :entry:default@CompileResource" is reported, indicating that a resource file does not exist. However, the resource file actually exists in the HSP.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/ojGtzWNTT_6fGhb4cpgX-A/en-us_image_0000002194318592.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF5367F336564988420FE9BDA72657FB84092C224424A8F2D72EF7BF4EDAB7F4)

**Possible Causes**

The **module.json5** file of the HSP declares configuration items such as permission request and references the resource files from the HSP. During the build, the HSP resource configuration is merged into the HAP. However, the HAP cannot directly access the HSP resource file during the running.

**Solution**

- Search for the corresponding resources in each module.json5 file of the referenced HSP and check where the resources come from.
- Add corresponding resources to the referencing HAP or appScope.
- Declare the same content in the module.json5 file of the referencing HAP. In this way, the content in the referencing HAP is preferentially used during combination conflicts. As shown in the preceding figure, the error is caused by the HSP permission declaration. Request the same permission in the referencing HAP to avoid content combination with the HSP.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/qDHPsXHQQJOWY3YL5TfBfA/en-us_image_0000002229758857.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=45147389A948ED26291C130F7AE894529291BA70F15FA1E4B69D12A44CAFEDA4)
