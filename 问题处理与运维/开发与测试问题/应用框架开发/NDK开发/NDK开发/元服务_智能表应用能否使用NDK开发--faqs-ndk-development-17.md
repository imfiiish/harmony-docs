---
title: "元服务/智能表应用能否使用NDK开发"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-development-17
fileName: faqs-ndk-development-17
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:46"
---
# 元服务/智能表应用能否使用NDK开发

#### 问题现象

HarmonyOS是否支持在元服务/智能穿戴应用中使用NDK进行开发？

#### 背景知识

- 元服务：元服务是HarmonyOS提供的一种轻量应用程序形态，与传统应用相比，具备免安装、秒开直达、自动更新、开发成本较低等特点。
- 穿戴应用：穿戴应用分为智能穿戴应用和轻量级智能穿戴应用。相比手机应用，穿戴应用具备屏幕尺寸较小、随腕携带，查看表盘屏幕更为便捷、支持更为丰富的传感器等特点。
- NDK：NDK是HarmonyOS SDK提供的Native API、相应编译脚本和编译工具链的集合，方便开发者使用C或C++语言实现应用的关键功能。

#### 解决方案

- 元服务不支持Native开发方式，因此无法使用NDK开发元服务。
- 轻量级智能穿戴应用仅支持JS开发语言，不支持使用C/C++以及ArkTS语言，因此无法使用NDK开发轻量级穿戴应用。
- 智能穿戴应用与普通手机应用的开发过程一致，支持C/C++、JS、ArkTS多语言开发，可以使用NDK进行智能穿戴应用开发。

#### 常见FAQ

Q：轻量级智能穿戴应用是否支持动态链接库集成？

A：轻量级智能穿戴应用不支持动态链接库集成，智能穿戴应用支持动态链接库集成。穿戴开发指南可参考[智能穿戴应用开发](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-smartwatch)。
