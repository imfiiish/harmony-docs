---
title: "What are OAID, AAID, and ODID and how do I obtain the unique identifier of a device?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faq-basics-service-kit-14
fileName: faq-basics-service-kit-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Basic Functions > Basic Services"
updated: "2026-05-15 01:46:51"
---
# What are OAID, AAID, and ODID and how do I obtain the unique identifier of a device?

Open Anonymous Device Identifier (OAID): a non-permanent device identifier. You can use OAIDs to provide personalized ads for users while protecting their privacy. In addition, conversion attribution analysis for ads is supported. To be specific, an OAID has the following features:

- As a device-level identifier, OAIDs obtained by different applications on the same device are the same.
- Whether an application can obtain a valid OAID is determined by the application's tracking switch: When the switch is enabled, the application can obtain a valid OAID; when the switch is disabled, the application can obtain an OAID that contains only zeros.
- An OAID is generated when any application on the device enables tracking for the first time.

Anonymous Application Identifier (AAID): identifies an application instance. The AAID is involved only in application installation and contains 32 digits. The AAID features higher privacy. To be specific, an AAID has the following features:

- Anonymous, no privacy risk: An AAID is not associated with any existing identifiers. Besides, each application can only access its own AAID.
- The applications from the same developer on a device have the different AAIDs.
- The applications from different developers on a device have different AAIDs.
- The applications from the same developers on different devices have different AAIDs.
- The applications from different developers on different devices have different AAIDs.

Open Device Identifier (ODID): a developer-level non-permanent device identifier. The ODID helps you better understand user behaviors in different applications so that you can provide more personalized services and recommendations on your applications. To be specific, an ODID has the following features:

- The applications from the same developer on a device have the same ODID.
- The applications from different developers on a device have different ODIDs.
- The applications from the same developer on different devices have different ODIDs.
- The applications from different developers on different devices have different ODIDs.

For obtaining the unique device identifier, you can use the AAID. For advertising, you can use the OAID. For analyzing user behaviors based on applications, you can use the ODID.

**Reference**

[Obtaining the AAID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-get-aaid), [Open Anonymous Device Identifier Service](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/oaid-service), [@ohos.deviceInfo (Device Information)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-device-info#constants)
