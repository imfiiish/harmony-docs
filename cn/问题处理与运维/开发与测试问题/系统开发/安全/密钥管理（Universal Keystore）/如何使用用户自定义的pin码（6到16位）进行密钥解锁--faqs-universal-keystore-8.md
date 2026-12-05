---
title: "如何使用用户自定义的pin码（6到16位）进行密钥解锁"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-universal-keystore-8
fileName: faqs-universal-keystore-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 密钥管理（Universal Keystore）"
updated: "2026-10-27 03:22:19"
---
# 如何使用用户自定义的pin码（6到16位）进行密钥解锁

支持该能力，使用PIN时需将HUKS_TAG_USER_AUTH_TYPE属性设置为HUKS_USER_AUTH_TYPE_PIN。

对于密钥验证，只支持锁屏密码和生物特征验证，支持密钥的用户身份认证和访问控制。

1. 对于高安全敏感的业务密钥，在使用时需重新要求用户验证锁屏密码或生物特征。验证通过后，方可使用业务密钥。

2. 对于非高安全敏感的业务密钥，通过单独的密码验证（非锁屏密码）进行保护，需要应用自行实现该验证功能。

**参考链接**

[HuksAuthAccessType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#huksauthaccesstype9)
