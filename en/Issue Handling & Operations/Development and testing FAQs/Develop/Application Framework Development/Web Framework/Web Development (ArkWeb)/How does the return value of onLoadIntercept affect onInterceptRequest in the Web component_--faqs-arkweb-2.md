---
title: "How does the return value of onLoadIntercept affect onInterceptRequest in the Web component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-2
fileName: faqs-arkweb-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:47"
---
# How does the return value of **onLoadIntercept** affect **onInterceptRequest** in the **Web** component?

The operation that follows **onLoadIntercept** is subject to its return result.

- If true is returned, the URL request is intercepted.
- If false is returned, the onInterceptRequest callback is performed.

**Reference**

[onLoadIntercept](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onloadintercept10)
