---
title: "How do I perform preliminary performance analysis for DevEco Studio compilation and build?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-70
fileName: faqs-compiling-and-building-70
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# How do I perform preliminary performance analysis for DevEco Studio compilation and build?

Build Analyzer can visualize important information in the compilation and building process for you to analyze and check performance issues.

After application build is complete, you can open the **Build Analyzer** window in any of the following ways:

- On the toolbar at the bottom, click the Build Analyzer window.
- Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/2Uvinj5NTt-P8SeYuVNbgw/en-us_image_0000002229758897.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CD80F9CC401B869EA6DF133F4DB50734285EE61CB3E8103824D05556883C4C5) in the left pane to open the Build Analyzer window.
- When you open Build Analyzer for the first time after the build is complete, the build analysis overview is displayed, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/q31bdzV4Tb-SXnODPhCWFQ/en-us_image_0000002229604409.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9178DE3D11F5437FFAC8577FD23F14BCAB52F44E4ACEBABA89A94092D5EB397)

To view the build task timeline graph, choose **Tasks** from the drop-down list box. The build history, build task timeline graph, build logs, and log details are displayed in different blocks on the page, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/MIrIYkqWTSaMokVMldGTxw/en-us_image_0000002194159012.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AE28B40A20EDEAB042948A3B47C8D4FBDC1B4CA4BF7C645BA95DC2598A8D1A1)

Event information

|  |  |  |
| --- | --- | --- |
| **Event** | **Subevent** | **Service** |
| CompileResource |  | Resource compilation |
| PackageHap |  | Packing tool |
| SignHap |  | Signing tool |
| BuildNativeWithCmake |  | CPP compilation toolchain |
| CompileArkTS | watchChangedFiles | ArkUI |
| invalidCachePlugin | Compilation and build |  |
| oh-resolve | Compilation and build |  |
| moduleInfoMetaPlugin | Compilation and build |  |
| commonjs | Compilation and build |  |
| Language and type compiler | ArkUI Language and type compiler |  |
| ArkUI | ArkUI |  |
| buildInstrument | Test framework |  |
| Modular es2abc | Modular es2abc Language and type compiler |  |
| Compilation and build | Compilation and build |  |
| Compilation and build | Compilation and build |  |
| ignorePlugin: compilation and build tool | Compilation and build |  |
| API paradigm | API paradigm |  |
|  | commonPlugin: compilation and build tool | Compilation and build |

Reference

[Analyzing Build Performance](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-analyzer)
