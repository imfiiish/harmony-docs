---
title: "DevEco Profiler Terms"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-glossary
fileName: ide-profiler-glossary
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Appendixes"
updated: "2026-12-03 06:50:54"
---
# DevEco Profiler Terms

#### Asynchronous Stack Stitching

During asynchronous stack unwinding, you can click the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/TfUZEFOyRVuaERxAC51O6Q/en-us_image_0000002792863540.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=98B80D0C6F979ED4D91C8FF060DE87EB5BF43B8D4A123295FA3A268E41B2A632) button on the toolbar to configure the number of asynchronous stack nesting depth and asynchronous stack unwinding depth.

As shown in the following figure, **start_malloc_xxx_work** asynchronously calls **malloc_xxx_work**. When this feature is disabled, only the **malloc_xxx_work** stack frame can be unwound; when this feature is enabled, both the **malloc_xxx_work** and **start_malloc_xxx_work** stack frames can be unwound.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/uYDbiC2tQd2HVL58bhkjIg/en-us_image_0000002821743447.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=E200F92A898C55CCCDDEAAD05B7FF3BB16588D34CFE6ED7CBD6EC6AC33863C55)
