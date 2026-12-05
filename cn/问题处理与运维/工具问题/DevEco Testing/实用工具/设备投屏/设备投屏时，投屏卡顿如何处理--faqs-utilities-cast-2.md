---
title: "设备投屏时，投屏卡顿如何处理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-utilities-cast-2
fileName: faqs-utilities-cast-2
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 实用工具 > 设备投屏"
updated: "2026-10-27 03:15:29"
---
# 设备投屏时，投屏卡顿如何处理

1. 设备内置的UITest框架可能存在性能问题，建议刷机至最新版本后，再尝试设备投屏。
2. 当前PC上的hdc通道占用过多，请退出客户端，停止所有本地hdc进程，然后重启客户端再使用。
