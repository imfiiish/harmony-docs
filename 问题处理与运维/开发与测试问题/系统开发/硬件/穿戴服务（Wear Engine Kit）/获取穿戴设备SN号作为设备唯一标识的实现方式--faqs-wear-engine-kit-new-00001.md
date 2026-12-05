---
title: "获取穿戴设备SN号作为设备唯一标识的实现方式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-wear-engine-kit-new-00001
fileName: faqs-wear-engine-kit-new-00001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 硬件 > 穿戴服务（Wear Engine Kit）"
updated: "2026-10-27 03:22:19"
---
# 获取穿戴设备SN号作为设备唯一标识的实现方式

#### 问题现象

运动表GT系列如何获取设备ID？

#### 背景知识

穿戴设备不支持OAID、AAID等设备唯一标识。

#### 解决方案

当前没有直接获取穿戴设备唯一ID的接口。可通过手机获取连接穿戴设备的SN号，调用[wearengine_api#getSerialNumber](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#getserialnumber)接口实现。
