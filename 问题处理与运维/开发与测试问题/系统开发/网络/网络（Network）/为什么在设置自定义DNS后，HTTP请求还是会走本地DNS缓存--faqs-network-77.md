---
title: "为什么在设置自定义DNS后，HTTP请求还是会走本地DNS缓存"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-77
fileName: faqs-network-77
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:27"
---
# 为什么在设置自定义DNS后，HTTP请求还是会走本地DNS缓存

HTTP请求存在连接复用，而连接复用基于域名匹配，如果已经有指向相同域名的连接可以复用，那么请求会直接复用已有连接，导致自定义规则不生效。
