---
title: "游戏资源加速ExtensionAbility方法中使用static静态变量为什么不生效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-4
fileName: graphics-accelerate-assetdownload-faq-4
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > Graphics Accelerate Kit常见问题 > 游戏资源加速服务"
updated: "2026-11-30 07:05:09"
---
# 游戏资源加速ExtensionAbility方法中使用static静态变量为什么不生效

资源加速ExtensionAbility的进程可能会切换，避免在ExtensionAbility方法使用应用自身的上下文变量，例如类成员变量、全局static静态变量。

若想在资源加速ExtensionAbility方法中共享变量，应使用[数据持久化技术](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-data-persistence-overview)，在不同方法中共享变量。
