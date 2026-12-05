---
title: "跨设备协同通知概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/notification-distributed-overview
fileName: notification-distributed-overview
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Notification Kit（用户通知服务） > 跨设备协同通知"
updated: "2026-11-30 07:07:10"
---
# 跨设备协同通知概述

[跨设备协同](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/notification-glossary#cross-device-collaboration跨设备协同)通知旨在以手机为中心，实现与手表等其他设备的通知消息协同交互。典型场景如下：

- 清除跨设备场景下的重复通知：清除跨设备协同消息和本地设备发布的重复消息，避免多源通知重复打扰用户。

#### 约束条件

- 跨设备协同支持的设备：从API version 18开始，支持Phone与Wearable之间通知消息的协同；从API version 20开始，支持Phone与Tablet、PC/2in1设备之间通知消息的协同。
- 跨设备协同支持的通知渠道：
  - Wearable：带快捷回复的社交通讯类通知（社交通讯）、实况窗。
  - Tablet：社交通讯、服务提醒、实况窗、客服消息。
  - PC/2in1：社交通讯、服务提醒、客服消息。

#### 运作机制

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/-W83H_VbTLWQKBfmdCkV6A/zh-cn_image_0000002826512817.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=F94B197D710D48EB7D890BA17B68AD10E7E339666582A40024E6978B4B416FCC)
