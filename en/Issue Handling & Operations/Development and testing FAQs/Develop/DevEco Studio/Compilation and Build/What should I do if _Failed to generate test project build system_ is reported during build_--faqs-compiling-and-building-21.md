---
title: "What should I do if 'Failed to generate test project build system' is reported during build?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-21
fileName: faqs-compiling-and-building-21
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:32"
---
# What should I do if "Failed to generate test project build system" is reported during build?

**Symptom**

When multiple native modules are being built, "Failed to generate test project build system." is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/KsPMTKFoTqa7AxbYCf1SJg/en-us_image_0000002194158584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6CFD80F5C30C013921C1F776DE47F4B86B311D6EB4534AB74E2F9B9694BDFA1)

**Solution**

Delete the .cxx folder under the module that reports the error, select the module to be built, and run the **Make Module {moduleName}** command to build the module separately. Do not build multiple modules at the same time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/R2P7-jPiSWiYKPBft8OK2w/en-us_image_0000002229758457.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=849F28AC8C8DFB646EBC85931CE79E7D39FC5DA92B8A6FB22C11596B1429AF49)
