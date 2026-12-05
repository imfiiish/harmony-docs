---
title: "导入和引用模块"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-import-module
fileName: ide-import-module
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理"
updated: "2026-11-28 01:33:38"
---
# 导入和引用模块

DevEco Studio支持通过以下两种方式导入其他工程下的模块：

1. 通过Import Module功能，将其他HarmonyOS模块的功能代码复制到当前工程中；当前仅支持FA模型的模块导入到FA模型，Stage模型的模块导入到Stage模型。不支持FA模型的模块导入到Stage模型，或Stage模型的模块导入到FA模型。
2. 通过在srcPath字段下配置相对路径的方式引用其他工程下的模块，该方式仅引用模块相关信息，不会将模块代码完全复制至本地。当前支持引用其他工程下的HAR和HSP模块。

#### 导入模块

1. 在菜单栏单击**File > New > Import... > Import Module。**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/372FyfY6Sw-xoEiSVdE7ww/zh-cn_image_0000002821822977.png?HW-CC-KV=V1&HW-CC-Date=20261205T121121Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D79426559EBC76AAF317CAC6CA8EC744E8718DE5A2712F9F6C2BC55C76BE986)
2. 选择导入的模块。
  在指定路径下，选择导入的模块，单击**OK**。导入的模块可以为文件夹，也可以为zip格式。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/vCOl3ItvSGyFQftSJFydyw/zh-cn_image_0000002793023030.png?HW-CC-KV=V1&HW-CC-Date=20261205T121121Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EB01625C71B0B30029DE6A76D150F44200FFA140FF625272ECE6FD328101E9E)

#### 引用模块

在工程级build-profile.json5文件中，如下图所示在modules > srcPath字段下配置工程外模块的相对路径，即可引用模块相关信息，不会将模块代码完全复制至本工程中。当前支持引用其他工程下的HAR和HSP模块。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/ScnzfLWySTqRDatARGscnQ/zh-cn_image_0000002793023026.png?HW-CC-KV=V1&HW-CC-Date=20261205T121121Z&HW-CC-Expire=31536000000&HW-CC-Sign=285FB2003D84A1288602DBADEA3C408E25A140BBD5FCE4A612599A2DB500B12E)
