---
title: "Webview如何设置HTTP代理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-93
fileName: faqs-network-93
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:28"
---
# Webview如何设置HTTP代理

#### 问题现象

如何给Webview设置HTTP代理？

#### 解决方案

可以使用[connection.setAppHttpProxy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#connectionsetapphttpproxy11)方法，设置应用级HTTP代理配置信息，此配置会作用到Web组件里的请求。
