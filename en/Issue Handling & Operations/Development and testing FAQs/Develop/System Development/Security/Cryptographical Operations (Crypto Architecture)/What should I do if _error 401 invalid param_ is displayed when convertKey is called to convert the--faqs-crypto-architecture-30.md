---
title: "What should I do if 'error 401 invalid param' is displayed when convertKey is called to convert the public key in RSA encryption?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-crypto-architecture-30
fileName: faqs-crypto-architecture-30
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Cryptographical Operations (Crypto Architecture)"
updated: "2026-05-15 01:46:53"
---
# What should I do if "error 401 invalid param" is displayed when convertKey is called to convert the public key in RSA encryption?

The input parameter is converted to a string using Base64 encoding, but the output parameter is not converted using Base64 decoding.
