---
title: "调试场景说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-worker-taskpool
fileName: ide-debug-arkts-worker-taskpool
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > ArkTS代码调试"
updated: "2026-11-28 01:34:06"
---
# 调试场景说明

DevEco Studio支持对ArkTS代码进行调试，包括以下场景。

- 在Worker/TaskPool代码中添加断点进行调试。
- 对Extension Ability生命周期函数进行调试，具体请参考extension调试。
- 部分设备上，UIAbility支持以独立进程的方式运行并调试，具体请参考多进程调试。
- 在Native代码中，通过创建ArkTS运行时的方式调用ArkTS方法，在ArkTS代码中添加断点即可进行调试。（设备系统版本需要升级到6.0.0.35及以上）
