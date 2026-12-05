---
title: "设备支持类型"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-emulator-devicetype
fileName: ide-emulator-devicetype
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 使用模拟器运行应用 > 概述"
updated: "2026-11-28 01:33:38"
---
# 设备支持类型

模拟器在不同系统上支持的设备类型见下表。

| 系统类型 | 设备类型 | 产品类型 | 备注 |
| --- | --- | --- | --- |
| Windows(X86) macOS(ARM) | Phone | Phone直板机 | 仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。 从6.1.0(23)开始，阔折叠品类下新增Pura X Max设备型号。 从26.0.1版本开始，三折叠品类下新增Mate XT2设备型号。 |
| Foldable双折叠 |  |  |  |
| WideFold阔折叠 |  |  |  |
| TripleFold三折叠 |  |  |  |
| Tablet | Tablet | 仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。 |  |
| 2in1 | 2in1 | 仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。 |  |
| 2in1 Foldable | 仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。 从26.0.1版本开始，2in1 Foldable品类下新增MateBook Fold S设备型号。 |  |  |
| Wearable | Wearable | - |  |
| WearableKid | - |  |  |
| TV | TV | 仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。 |  |
| Car | Car | 从26.0.0版本开始，仅支持中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）。 |  |

使用x86模拟器时，C++工程及三方库需要编译出x86_64版本的so，请在工程级或模块级build-profile.json5的externalNativeOptions/abiFilters的值中增加"x86_64"，具体编译配置请参见[externalNativeOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-cpp#section0721057575)。
