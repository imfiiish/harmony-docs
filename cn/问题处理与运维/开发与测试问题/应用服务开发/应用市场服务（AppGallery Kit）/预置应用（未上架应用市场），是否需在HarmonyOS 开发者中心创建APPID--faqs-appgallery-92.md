---
title: "预置应用（未上架应用市场），是否需在HarmonyOS 开发者中心创建APPID"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-appgallery-92
fileName: faqs-appgallery-92
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 应用市场服务（AppGallery Kit）"
updated: "2026-10-27 03:02:37"
---
# 预置应用（未上架应用市场），是否需在HarmonyOS 开发者中心创建APPID

#### 问题现象

预置应用使用了自定义签名和HarmonyOS 开发者中心证书打包，同时开发中需要调用定时任务、闹钟等依赖APPID的系统能力。是否需要先在HarmonyOS 开发者中心创建应用？

#### 解决方案

是的，需要先在HarmonyOS 开发者中心创建应用以获取APPID。

APPID是应用开发与发布的关键要素，是识别应用的唯一标识。

无论应用是否上架华为应用市场，都必须在HarmonyOS 开发者中心中创建HarmonyOS应用，以此生成合法且唯一的APPID。

参考文档：[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。
