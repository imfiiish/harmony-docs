---
title: "http模块是否支持忽略证书认证"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-75
fileName: faqs-network-75
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:27"
---
# http模块是否支持忽略证书认证

在API18及以上版本中，http模块支持忽略SSL证书认证过程。可通过设置参数HttpRequestOptions中的remoteValidation为skip，以跳过验证服务端证书。

**参考链接**

[RemoteValidation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-http#remotevalidation18)
