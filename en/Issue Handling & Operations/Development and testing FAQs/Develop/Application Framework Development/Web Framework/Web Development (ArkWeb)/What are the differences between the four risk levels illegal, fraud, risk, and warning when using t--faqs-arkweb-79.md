---
title: "What are the differences between the four risk levels illegal, fraud, risk, and warning when using the Web component to access a page? Does the risk levels can be customized?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-79
fileName: faqs-arkweb-79
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:47:01"
---
# What are the differences between the four risk levels illegal, fraud, risk, and warning when using the Web component to access a page? Does the risk levels can be customized?

- THREAT_ILLEGAL and THREAT_FRAUD indicate that the access is forbidden and the Continue button is unavailable.
- THREAT_RISK indicates that the access is forbidden, but the Continue button is available.
- THREAT_WARNING indicates that the Web kernel does not intercept the request, displays a warning message, and there is no Continue button.

Currently, the risk-based access control cannot be customized, and no related callback is provided.

**Reference**

[ThreatType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-e#threattype11)
