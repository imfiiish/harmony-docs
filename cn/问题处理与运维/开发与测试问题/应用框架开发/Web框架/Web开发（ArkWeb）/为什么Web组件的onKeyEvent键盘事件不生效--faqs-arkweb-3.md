---
title: "为什么Web组件的onKeyEvent键盘事件不生效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-3
fileName: faqs-arkweb-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:10"
---
# 为什么Web组件的onKeyEvent键盘事件不生效

**问题现象**

Web组件设置onKeyEvent监听键盘事件，该事件不触发。

**解决措施**

onKeyEvent为通用键盘事件API，当前Web组件不支持该事件。Web组件监听键盘事件可以使用onInterceptKeyEvent回调函数。

**参考链接**

[onInterceptKeyEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-events#oninterceptkeyevent9)
