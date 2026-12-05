---
title: "汇编调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-disassembly
fileName: ide-hmos-debug-native-disassembly
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 应用调试 > 代码调试 > Native代码调试"
updated: "2026-11-28 01:36:16"
---
# 汇编调试

鸿蒙电脑DevEco Studio支持查看汇编代码并进行调试，此外，当程序中断到没有源码的位置时（如step into到一个没有调试信息的函数中），DevEco Studio会打开汇编视图，让您了解程序当前停住的地址及对应的汇编码。

#### 汇编视图

在某一个堆栈处右键，在弹出菜单中选择**打开反汇编视图**，可以查看该栈帧对应的汇编码。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/ZjlTtIFrSaiL1j-Tt11Elg/zh-cn_image_0000002820681167.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3F1466F0E56333CB4F38345144DAE95F01DE6EED1AA5628156AB2DB210776B7)

汇编视图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/5gamwBd3Rf6QcaSAYPYldw/zh-cn_image_0000002792001204.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=906450F029A023C377C9D971ADF827687098D2D7A697E39B7D649A6EC98A910A)

#### 单步调试

汇编视图下，单步按钮默认以汇编指令级别进行单步调试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/PCNJXE37QLyT3HPcpELVPg/zh-cn_image_0000002791841230.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=063266D2F7C99AAD2FABC611CBE2715C94E40B0FD140C60195CB26297F179919)
