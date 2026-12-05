---
title: "How do I obtain the parameters of the certificate chain validator?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-device-certificate-2
fileName: faqs-device-certificate-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Device Certificate"
updated: "2026-05-15 01:46:48"
---
# How do I obtain the parameters of the certificate chain validator?

You can use [getSubjectName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#getsubjectname) and [getPublicKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#getpublickey) to obtain **CASubject** and **CAPubKey**, and then pass their values to **CertChainValidationParameters**.
