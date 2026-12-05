---
title: "Can the HTTP module ignore certificate verification?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-75
fileName: faqs-network-75
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:47:02"
---
# Can the HTTP module ignore certificate verification?

Since API 18, the HTTP module supports ignoring the SSL certificate authentication process. You can skip server certificate verification by setting **remoteValidation** in **HttpRequestOptions** to **skip**.

**Reference**

[RemoteValidation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-http#remotevalidation18)
