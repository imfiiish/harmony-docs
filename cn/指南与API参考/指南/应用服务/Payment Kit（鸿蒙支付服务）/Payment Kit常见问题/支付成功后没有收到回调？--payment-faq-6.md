---
title: "支付成功后没有收到回调？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-faq-6
fileName: payment-faq-6
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Payment Kit（鸿蒙支付服务） > Payment Kit常见问题"
updated: "2026-11-30 07:08:44"
---
# 支付成功后没有收到回调？

- 检查预下单传入的callbackUrl接口地址是否有效。
- 检查服务器是否有允许清单等网络限制。
- 加密套件不一致，目前华为支付支持的加密套件如下：

```
TLS_DHE_RSA_WITH_AES_128_GCM_SHA256
TLS_DHE_RSA_WITH_AES_256_GCM_SHA384
TLS_DHE_DSS_WITH_AES_128_GCM_SHA256
TLS_DHE_DSS_WITH_AES_256_GCM_SHA384
TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
TLS_AES_128_GCM_SHA256
```
