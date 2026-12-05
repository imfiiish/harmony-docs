---
title: "so信息可视化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-native-so
fileName: ide-debug-native-so
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:34:24"
---
# so信息可视化

在native调试窗口中，点击**Layout Settings**![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/4eGLnfL7TVaPmimGr50YHQ/zh-cn_image_0000002792863554.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=89DE9C74C5A82BDE2364B45E2C9C9B1BD47AF656F5225D3F5C96B968FEFDA22F)，勾选**Modules**，打开模块视图。

在native调试期间，**Modules**窗口会列出并显示有关应用使用的so信息。点击各属性可按升序/降序来排序，支持字符串匹配搜索。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/El-LJFLuQ4G7pq7HaPrBUQ/zh-cn_image_0000002821823469.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB2B7BF40419E54F16C99ADC667292FCB06BEF13940E0FD689A369C323380B76)

- 加载符号表文件
  如果符号未加载，可右键点击模块，选择**Load Module**，加载本地携带符号信息的so文件。加载成功后，Symbol Status列会显示"Symbols Loaded"。
  如需将符号恢复为初始状态，可右键点击模块，选择**Reset****Modules**。
- 添加源码地址映射
  加载的符号表文件路径默认是编译时的路径，若与本地的源码文件路径不一致时，需要关联源码文件。右键点击模块，选择**Set Source Mapping**，选择本地源码文件路径，映射成功后，Source Root Path列会显示映射后的路径。
  如需恢复为默认路径，可右键点击模块，选择**Reset****Source Mapping****s**。
