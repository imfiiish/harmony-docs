---
title: "智能步入"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-smart-step-into
fileName: ide-smart-step-into
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:34:26"
---
# 智能步入

进行C++调试时，当前代码行有多个函数调用时，开发者可以使用Smart Step Into功能![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/El0w6_TjSZSoTXenPH5JUg/zh-cn_image_0000002821822455.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3727F56FEFDC038E6848F1BBE57329888AA583397754A9FE50EBC1A68745714)直接Step Into到其中某一个函数的实现中。

#### 操作步骤

通过点击调试窗口“entry-Native”调试器下的Debugger窗格中的按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/sHjXsY8_ROWInokrTMZp3w/zh-cn_image_0000002793022516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4A55633F51D067635E101A7D9BD24F2B4A2A9B74CD7596949C65B47EA4C20A7)（或使用快捷键**Shift+F7**）触发Smart Step Into功能后，DevEco Studio会将当前代码中可以进行跳转的函数进行高亮显示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/JqrSUZEGTKeJaOLv_4XC6w/zh-cn_image_0000002793022520.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C67136B1ADDAE73C1644FABC31C0EB3F66FEE7A3CA6857AC7D8F689A9FA63BF)

开发者点击需要跳转的函数，程序会运行到目标函数的实现内。

已经执行完毕的函数不会高亮显示。
