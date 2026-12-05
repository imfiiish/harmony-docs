---
title: "http请求结束后是否需要进行销毁"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-29
fileName: faqs-network-29
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:22"
---
# http请求结束后是否需要进行销毁

http请求对象，在请求成功或者失败后，都需要调用destroy()接口进行销毁，以节省资源消耗。详细请参见[使用HTTP访问网络](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/http-request)。
