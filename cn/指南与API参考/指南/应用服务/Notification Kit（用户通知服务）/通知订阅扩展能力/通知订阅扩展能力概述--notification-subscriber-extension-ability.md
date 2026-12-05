---
title: "通知订阅扩展能力概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/notification-subscriber-extension-ability
fileName: notification-subscriber-extension-ability
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Notification Kit（用户通知服务） > 通知订阅扩展能力"
updated: "2026-11-30 07:07:10"
---
# 通知订阅扩展能力概述

#### 功能简介

此扩展能力的核心作用是让三方应用接收系统通知，应用可在此扩展能力中实现与穿戴设备之间的数据传输。应用发送通知给[分布式通知](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/notification-glossary#distributed-notification分布式通知)服务后，该服务会把通知转发给三方应用实现的[NotificationSubscriberExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-notificationsubscriberextensionability)。若一定时间内无新通知发布，当前运行的[NotificationSubscriberExtensionAbility](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-notificationsubscriberextensionability)会被系统自动销毁。

#### 前提条件

- 用户已通过穿戴应用程序与穿戴设备配对。
- 用户已在穿戴应用中，通过openSubscriptionSettingsWithResult接口拉起的半模态弹窗中，开启了“允许获取本机通知”与“已获取的本机通知”的开关。
- 支持HFP连接的设备，需保证HFP连接一直处于连接状态。

#### 应用场景

- 使用场景：系统通知同步到穿戴设备
- 传输方式：支持低功耗蓝牙（Bluetooth Low Energy）和传统蓝牙两种同步方式

#### 约束条件

1. 本示例仅支持标准系统上运行，支持设备：Phone和Tablet。
2. 本示例为Stage模型，支持API22及以上版本SDK。
3. 本示例需要使用DevEco Studio 6.0.2 Release及以上版本才可编译运行。
4. 三方穿戴应用需申请ohos.permission.SUBSCRIBE_NOTIFICATION权限，权限为system_basic级别。

#### 运作机制

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/5BAezf-FQxWOXEWa6SSyEQ/zh-cn_image_0000002797992894.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BB22DFF6E021743C1EE33A5B7CCA8617C27E3478C0BD1CAE597E2727F3A2229)
