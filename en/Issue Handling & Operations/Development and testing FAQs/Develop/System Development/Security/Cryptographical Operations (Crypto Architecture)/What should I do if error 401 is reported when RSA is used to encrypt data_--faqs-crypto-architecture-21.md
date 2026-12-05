---
title: "What should I do if error 401 is reported when RSA is used to encrypt data?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-crypto-architecture-21
fileName: faqs-crypto-architecture-21
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Cryptographical Operations (Crypto Architecture)"
updated: "2026-11-11 07:46:01"
---
# What should I do if error 401 is reported when RSA is used to encrypt data?

The length of the RSA key generated varies, depending on the parameters passed in during key generation. To generate a 2048-bit RSA key, pass in **RSA2048|PRIMES_2** or **RSA2048|PRIMES_3**.

**Reference**

[RSA](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/crypto-encryption-decryption)
