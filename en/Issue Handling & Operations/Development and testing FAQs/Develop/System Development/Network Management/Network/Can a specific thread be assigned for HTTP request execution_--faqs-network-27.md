---
title: "Can a specific thread be assigned for HTTP request execution?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-27
fileName: faqs-network-27
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:53"
---
# Can a specific thread be assigned for HTTP request execution?

**Question**

Can a specific thread be assigned to execute the HTTP request initiated by a third-party application?

**Answer**

Each time an application sends a request, the underlying system obtains a thread from the thread pool to execute the request. The thread execution process is controlled by the underlying system. Third-party applications can obtain data throughout the execution process through event listening. They can control the creation and destruction of HTTP requests, but not the execution process.

**Reference**

[@ohos.net.http (Data Request)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-http)
