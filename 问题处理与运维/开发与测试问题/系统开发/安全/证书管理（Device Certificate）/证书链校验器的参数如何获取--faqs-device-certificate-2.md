---
title: "证书链校验器的参数如何获取"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-device-certificate-2
fileName: faqs-device-certificate-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 证书管理（Device Certificate）"
updated: "2026-10-27 03:22:17"
---
# 证书链校验器的参数如何获取

可通过[getSubjectName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cert#getsubjectname)和[getPublicKey](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cert#getpublickey)接口获取CASubject和CAPubKey的字节数据，然后将值传入CertChainValidationParameters。
