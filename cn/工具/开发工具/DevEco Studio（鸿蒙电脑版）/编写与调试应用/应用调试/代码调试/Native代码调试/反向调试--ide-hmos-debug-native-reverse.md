---
title: "反向调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-reverse
fileName: ide-hmos-debug-native-reverse
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:36:16"
---
# 反向调试

针对C/C++开发场景，鸿蒙电脑DevEco Studio在提供基础调试能力的基础上，同时提供反向调试能力，帮助开发者更好地理解代码和更迅速定位问题。

反向调试是指在调试过程中可以回退到历史行和历史断点，查看历史调试信息，包括线程、堆栈和变量信息。支持的调试操作为：

- 进入/退出反向调试模式。
- 反向Step Over回退到历史行。
- 反向Resume执行到历史断点。
- 在程序执行历史的记录点上查看全局、静态、局部变量值。

#### 前提条件

在**文件 > 设置 > 扩展 > C++调试**界面，勾选**开启反向调试**后点击**应用**，开启C++反向调试开关。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/_zsz63czRRSs5UszfIvnKQ/zh-cn_image_0000002820680965.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=D13E12BE55E1F954ABE93BA3B6C24DBE33743D18048786B39C22479E3EC5A9F1)

#### 操作步骤

1. 设置断点，进入调试模式。
2. 开启反向调试开关后，在调试器中会出现反向调试相关按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/ip0hZXePTeWgEDkGjJ6C_w/zh-cn_image_0000002820720977.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A32A124771CD5F47698C0895B783BB45C7158233233D6B89ED05266F6FA257BE)
  需要查看历史调试信息时，点击“Open Reverse Mode”按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/QhaSj8HvRGqgh47rWO4yyA/zh-cn_image_0000002792001014.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A312486EE632448E5E1C3CEF82B69DDA53E879DD1E778E1A45348CA965416A89)进入反向调试模式，您可以在此模式下进行调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/tYd6AihgQJSJbQSZLGup6g/zh-cn_image_0000002791841030.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F346D7F002E68705698FB53C72AF37457203E24FCADF50B86707DFD4E74F33A)
  其中，操作按钮说明如下：
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/fRaAbUDGRuKS7gUPCbFTow/zh-cn_image_0000002791841038.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=82BF9E1C2AE7A896D7DF42E09CBEB9EF97563792B5031C9E6D1A51FF93DC9788)：退出反向调试模式。
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/bCnL-u5gQYa2sp3VAc-H6A/zh-cn_image_0000002820680967.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F3E9AB76A7F79DDE30AB5EF7884D65D600E2F806EA64CAA0C253D1754233C3D)：切换当前高亮行到下一个历史断点，并显示断点相关信息。
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/PpQU11d0SrGP3d0EUhxlRw/zh-cn_image_0000002791841034.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=234CABFB6C9A7E238704E89334160E59BFF3DA7DA363F1C75E5A6B10C3CF1685)：切换当前高亮行到上一个历史断点，并显示断点相关信息。
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/cS4bJBKPTOa0kfrwPsOU0g/zh-cn_image_0000002820680971.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DC858D097076A29F4309AE1FEC01C35FE4A83A5E06592AC2AD89033C0099B6C)：切换当前高亮行到下一个历史行，并显示历史行相关信息。
  - ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/obZP1URiQgmWrK7UzUIB0A/zh-cn_image_0000002791841036.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=152CF363CE0F7B7B0EF956BBBEF19DD7005052C87771985FBA19B6F244F6E645)：切换当前高亮行到上一个历史行，并显示历史行相关信息。

#### 时间线视图

进入反向调试模式后，支持C++调试流程中停留过的历史断点和历史行之间的跳转和调试信息查看。

图中的红点表示历史停留过的断点或行，点击跳转到对应断点或行，并显示相关栈帧信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/D0XLZUbQTki1aXTOw5itAQ/zh-cn_image_0000002792001012.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=D301193EC6FBD4CDB6166C0D88CA0C8AF9DBAC606BED9DA0181ADDB1828DB51F)
