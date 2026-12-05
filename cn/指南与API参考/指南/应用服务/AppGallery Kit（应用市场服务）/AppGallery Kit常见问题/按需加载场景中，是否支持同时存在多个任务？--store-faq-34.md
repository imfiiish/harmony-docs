---
title: "按需加载场景中，是否支持同时存在多个任务？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/store-faq-34
fileName: store-faq-34
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > AppGallery Kit（应用市场服务） > AppGallery Kit常见问题"
updated: "2026-11-30 07:08:55"
---
# 按需加载场景中，是否支持同时存在多个任务？

不支持，同一应用同时只能存在一个按需分发任务。

**解决措施**

1. fetchModules接口支持多个模块同时下载安装，可以将多个任务合并为一个任务。
2. 通过on接口监听上一个任务的下载安装状态，安装成功后即可发起下一个任务。
