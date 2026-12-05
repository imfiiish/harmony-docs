---
title: "如何解决Web组件加载的HTML页面内检测网络状态失败"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkweb-8
fileName: faqs-arkweb-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > Web框架 > Web开发（ArkWeb）"
updated: "2026-10-27 10:01:10"
---
# 如何解决Web组件加载的HTML页面内检测网络状态失败

**问题现象**

在HTML页面中，使用window.navigator.onLine获取网络状态，在联网/断网情况下返回值均为false。

**解决措施**

配置应用以获取网络信息权限：ohos.permission.GET_NETWORK_INFO

**参考链接**

[ohos.permission.GET_NETWORK_INFO](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissionget_network_info)
