---
title: "执行PGA优化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pga-execute-optimization-0000002062918986
fileName: pga-execute-optimization-0000002062918986
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏加速器（PGA）"
updated: "2026-10-26 08:58:38"
---
# 执行PGA优化

PGA内部使用了自研的毕昇编译器，可以在开发态就将IL格式的DLL文件（C#源码的中间产物）转换成更为高效的目标架构本地代码，从而改善程序运行时的性能与功耗，解锁游戏体验。

将IL格式的DLL文件转换成架构相关本地代码的流程如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/M6hEVnxhRTWbfYY_RCc7HQ/zh-cn_image_0000002063077346.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0F56E46C4874BA344D32769BB993BC13EC48A745CB5FC9996EF31B0553CE1D3)
