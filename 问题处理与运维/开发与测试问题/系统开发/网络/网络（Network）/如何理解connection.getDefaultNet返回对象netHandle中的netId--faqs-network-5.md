---
title: "如何理解connection.getDefaultNet返回对象netHandle中的netId"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-5
fileName: faqs-network-5
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:18"
---
# 如何理解connection.getDefaultNet返回对象netHandle中的netId

**问题现象**

netId的值0表示未联网，100表示已联网。

**解决措施**

在正常情况下，netHandle中的netId为0表示未连接网络，大于等于100表示已连接网络。

**参考链接**

[NetHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#nethandle)
