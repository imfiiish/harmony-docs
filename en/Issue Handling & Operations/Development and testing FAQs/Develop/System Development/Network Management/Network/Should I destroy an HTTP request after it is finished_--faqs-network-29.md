---
title: "Should I destroy an HTTP request after it is finished?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-29
fileName: faqs-network-29
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:55"
---
# Should I destroy an HTTP request after it is finished?

No matter whether an HTTP request succeeds or not, call **destroy()** to destroy it to reduce resource consumption. For details, please refer to [Using HTTP for Network Access](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/http-request).
