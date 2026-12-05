---
title: "App进入后台，是否会回收网络权限"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-104
fileName: faqs-network-104
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:29"
---
# App进入后台，是否会回收网络权限

#### 问题现象

App进入后台，是否会回收网络权限，导致后台的长时任务无法运行？

#### 解决方案

在ArkTS中，当应用[进入后台](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability#onbackground)时，系统会回收部分权限，包括网络权限。此机制旨在优化系统资源分配，确保前台应用能够正常运行。如果应用需要在后台继续进行网络活动，需要申请[长时任务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/continuous-task)权限，以避免被系统终止。
