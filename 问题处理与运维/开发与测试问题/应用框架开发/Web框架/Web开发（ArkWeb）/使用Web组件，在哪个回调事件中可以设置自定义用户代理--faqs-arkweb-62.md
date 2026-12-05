---
title: "使用Web组件，在哪个回调事件中可以设置自定义用户代理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-62
fileName: faqs-arkweb-62
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:19"
---
# 使用Web组件，在哪个回调事件中可以设置自定义用户代理

建议在[onControllerAttached](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-events#oncontrollerattached10)回调事件中，使用[setCustomUserAgent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setcustomuseragent10)来设置自定义用户代理。
