---
title: "如何解决Could not find Node.js.Please install Node.js first"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-command-line-tool-30
fileName: faqs-command-line-tool-30
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 命令行工具"
updated: "2026-10-27 03:15:00"
---
# 如何解决Could not find Node.js.Please install Node.js first

#### 问题现象

codelinter在Linux环境执行报错：Could not find Node.js.Please install Node.js first。

#### 背景知识

[codelinter](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-codelinter)同时支持使用命令行执行代码检查与修复，可将codelinter工具集成到门禁或持续集成环境中。

#### 解决方案

1. 通过命令行工具排查是否安装node，并配置环境变量。
2. 检查当前环境是否支持which命令，若不支持请安装，或者通过如下规避方式：通过修改command-line-tools\codelinter\bin路径下的脚本，将which命令替换为当前系统支持的命令即可。
