---
title: "ohpm ERROR: JSON5: invalid end of input at 1:1"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-command-line-tool-5
fileName: faqs-command-line-tool-5
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 命令行工具"
updated: "2026-10-27 03:14:39"
---
# ohpm ERROR: JSON5: invalid end of input at 1:1

**问题描述**

电脑无网络，升级到600后出现错误：ohpm ERROR: JSON5: invalid end of input at 1:1。

**解决方案**

删除工程下的oh-package-lock.json5文件后，执行ohpm clean、ohpm cache clean和ohpm install --all。
