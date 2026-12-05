---
title: "requestEnableNotification接口申请通知权限的机制是怎样的"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-notification-kit-6
fileName: faqs-notification-kit-6
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 用户通知服务（Notification Kit）"
updated: "2026-10-27 03:02:20"
---
# requestEnableNotification接口申请通知权限的机制是怎样的

- 首次执行requestEnableNotification时，会弹出通知权限申请弹窗，该接口的回调与用户授权状态无关。
- 当requestEnableNotification非首次执行时，不会弹出通知权限申请弹窗，并且无论是否拥有通知权限，都会直接返回 success。
