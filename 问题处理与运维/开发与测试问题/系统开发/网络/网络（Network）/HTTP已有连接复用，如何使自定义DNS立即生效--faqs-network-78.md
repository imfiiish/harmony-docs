---
title: "HTTP已有连接复用，如何使自定义DNS立即生效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-78
fileName: faqs-network-78
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:27"
---
# HTTP已有连接复用，如何使自定义DNS立即生效

本地DNS缓存默认超时时间为10分钟，对于HTTP1.1协议，可以通过发起一个超时时间为1ms的请求，当请求超时后会结束所复用的TCP流，再发起的请求将使用自定义DNS规则。
