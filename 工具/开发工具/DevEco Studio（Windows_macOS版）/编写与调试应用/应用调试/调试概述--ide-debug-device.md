---
title: "调试概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-device
fileName: ide-debug-device
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试"
updated: "2026-11-28 01:32:44"
---
# 调试概述

DevEco Studio提供了丰富的HarmonyOS应用/元服务调试能力，支持JS、ArkTS、C/C++单语言调试和ArkTS/JS+C/C++跨语言调试能力，并且支持三方库源码调试，帮助开发者更方便、高效地调试应用/元服务。

HarmonyOS应用/元服务调试支持使用真机设备、模拟器、预览器调试。接下来以使用真机设备为例进行说明，详细的调试流程如下图所示。关于模拟器和预览器的调试请参考[使用模拟器运行应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-run-emulator)和[使用预览器调试应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-previewer-debug)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/fjGO7RorThyzcuwz1A6_oA/zh-cn_image_0000002792863092.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=732E063CFED074F1EB15C0C4DBA763F61FC4BC90C518A12A0155E630C0A817CE)

1. 配置签名信息：使用真机设备进行调试前需要对HAP进行签名。
2. 设置调试代码类型：调试类型默认为Detect Automatically。
3. 设置HAP安装方式：选择先卸载应用/元服务后再重新安装或覆盖安装。
4. 启动调试：启动debug调试或attach调试。
