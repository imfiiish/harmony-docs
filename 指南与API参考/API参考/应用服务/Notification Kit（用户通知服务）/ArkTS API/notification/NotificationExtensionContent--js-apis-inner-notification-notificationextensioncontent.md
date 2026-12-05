---
title: "NotificationExtensionContent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-notification-notificationextensioncontent
fileName: js-apis-inner-notification-notificationextensioncontent
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Notification Kit（用户通知服务） > ArkTS API > notification"
updated: "2026-11-30 07:17:11"
---
# NotificationExtensionContent

通知扩展内容。

本模块首批接口从API version 22开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

#### NotificationExtensionContent

**系统能力**：SystemCapability.Notification.Notification

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| title | string | 否 | 否 | 通知标题。 不可为空字符串，大小不超过1024字节，超出部分会被截断。 |
| text | string | 否 | 否 | 通知正文内容。 不可为空字符串，大小不超过3072字节，超出部分会被截断。 |
