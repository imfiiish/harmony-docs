---
title: "Web组件的onLoadIntercept返回结果是否影响onInterceptRequest"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-2
fileName: faqs-arkweb-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:09"
---
# Web组件的onLoadIntercept返回结果是否影响onInterceptRequest

Web组件的onLoadIntercept的不同返回结果对应不同的操作：

- onLoadIntercept返回true时，直接拦截URL请求。
- onLoadIntercept返回false时，系统将触发onInterceptRequest回调。

**参考链接**

[onLoadIntercept](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-events#onloadintercept10)
