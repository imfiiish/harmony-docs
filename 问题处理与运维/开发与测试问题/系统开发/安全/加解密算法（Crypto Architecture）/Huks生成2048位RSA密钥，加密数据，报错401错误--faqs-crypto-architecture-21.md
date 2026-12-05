---
title: "Huks生成2048位RSA密钥，加密数据，报错401错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-crypto-architecture-21
fileName: faqs-crypto-architecture-21
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 加解密算法（Crypto Architecture）"
updated: "2026-10-27 03:22:20"
---
# Huks生成2048位RSA密钥，加密数据，报错401错误

生成RSA密钥长度与生成密钥时传入参数有关，例如生成2048位RSA密钥参数可以传'RSA2048|PRIMES_2'或者'RSA2048|PRIMES_3'。

**参考链接**

[RSA](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/crypto-asym-encrypt-decrypt-spec#rsa)
