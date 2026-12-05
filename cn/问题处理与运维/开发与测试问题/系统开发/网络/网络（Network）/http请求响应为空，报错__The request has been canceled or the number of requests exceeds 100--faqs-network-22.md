---
title: "http请求响应为空，报错:'The request has been canceled or the number of requests exceeds 100'"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-22
fileName: faqs-network-22
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:21"
---
# http请求响应为空，报错:"The request has been canceled or the number of requests exceeds 100"

这条错误信息是判断当前不存在httpRequest对象，原因则可能是httpRequest请求次数超过100次，导致创建失败，或者是被调用了destroy方法删掉了导致请求失败。
