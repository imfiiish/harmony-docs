---
title: "HarmonyOS编译构建时如何指定编译架构信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-57
fileName: faqs-ndk-57
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > NDK开发 > NDK开发"
updated: "2026-10-27 03:20:36"
---
# HarmonyOS编译构建时如何指定编译架构信息

**问题现象**

webrtc gn里面通过binary_prefix来区分不同架构下的编译工具。HarmonyOS系统如何设置target指定架构信息？

**解决措施**

HarmonyOS通过–target 来设置架构。--target aarch64-linux-ohos 和--target arm-linux-ohos 分别对应64位和32位的架构。
