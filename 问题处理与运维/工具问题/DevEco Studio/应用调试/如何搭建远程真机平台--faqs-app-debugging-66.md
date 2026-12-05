---
title: "如何搭建远程真机平台"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-66
fileName: faqs-app-debugging-66
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试"
updated: "2026-10-27 03:15:01"
---
# 如何搭建远程真机平台

#### 问题现象

开发者在内网环境下，无法连接远程真机，需要搭建远程真机平台，实现类似于华为对外提供的云调试能力，开发者如何搭建远程真机平台？

#### 解决方案

[远程真机工具](https://gitcode.com/OpenHarmonyToolkitsPlaza/HOScrcpy)：该工具主要提供HarmonyOS NEXT系统下基于视频流的投屏功能，帧率基本持平真机帧率，达到远程真机的效果。

- SDK使用指南：开发者使用hoscrcpy API可以实现HarmonyOS NEXT设备投屏工具、远程真机平台等能力。
- hosscrcpy-1.0.13-beta.jar：获取Harmony NEXT设备屏幕数据SDK，支持开发者集成。
