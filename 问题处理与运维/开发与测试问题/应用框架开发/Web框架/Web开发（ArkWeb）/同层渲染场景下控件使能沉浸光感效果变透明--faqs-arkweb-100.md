---
title: "同层渲染场景下控件使能沉浸光感效果变透明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-100
fileName: faqs-arkweb-100
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:28"
---
# 同层渲染场景下控件使能沉浸光感效果变透明

**问题现象**

同层渲染场景下将ArkUI的控件设置沉浸光感效果时，发现控件背景变透明。

**解决措施**

API 23及以前SDK在同层渲染场景下暂不支持沉浸光感效果，建议在影响业务场景的对应控件上关闭沉浸光感或者关闭同层渲染。

**参考链接**

[同层渲染](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/web-same-layer)
