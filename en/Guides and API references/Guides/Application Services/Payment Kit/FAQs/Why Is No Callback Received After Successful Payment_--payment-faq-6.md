---
title: "Why Is No Callback Received After Successful Payment?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-6
fileName: payment-faq-6
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > FAQs"
updated: "2026-12-02 11:49:13"
---
# Why Is No Callback Received After Successful Payment?

- Check whether **callbackUrl** passed during pre-ordering is valid.
- Check whether the server has network restrictions such as a trustlist.
- Check whether the cipher suite is inconsistent. Currently, Huawei Pay supports the following cipher suites:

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
