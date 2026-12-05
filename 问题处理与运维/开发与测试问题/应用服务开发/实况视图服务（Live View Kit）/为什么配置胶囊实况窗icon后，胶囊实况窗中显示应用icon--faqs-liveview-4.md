---
title: "为什么配置胶囊实况窗icon后，胶囊实况窗中显示应用icon"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-liveview-4
fileName: faqs-liveview-4
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 实况视图服务（Live View Kit）"
updated: "2026-10-27 03:02:21"
---
# 为什么配置胶囊实况窗icon后，胶囊实况窗中显示应用icon

#### 问题现象

在liveViewData.capsule胶囊实况窗的icon参数中，配置指定的icon图片名称，为什么运行时胶囊实况窗中显示为应用的icon。

#### 解决方案

liveViewData.capsule中icon参数配置的图片，需保证在工程的“/resources/rawfile”路径下，如果“/resources/rawfile”路径下没有该文件，则会默认显示应用icon。
