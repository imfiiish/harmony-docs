---
title: "What should I do if 'Duplicated files found in module entry. This may cause unexpected errors at runtime.' is reported during compilation and build?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-107
fileName: faqs-compiling-and-building-107
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:39"
---
# What should I do if "Duplicated files found in module entry. This may cause unexpected errors at runtime." is reported during compilation and build?

**Symptom**

The error "Duplicated files found in module entry. This may cause unexpected errors at runtime." is reported during compilation and build.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/KyzeV0B6QWSujwS4H3liBA/en-us_image_0000002229603833.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A62D11B4D65E2D01229B0A350499905586AF2AB2D332C797FE5455CC0AC6578)

**Solution**

This error message indicates that .so packages with the same name are collected from different packages, resulting in .so package conflicts. You can set the **enableOverride** field to the module-level **build-profile.json5** file and set this field to **true**. For details, see [Module-level build-profile.json5 File](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile).

```
"buildOption": {
  "nativeLib": {
    "filter": {
      "enableOverride": true
    }
  }
},
```
