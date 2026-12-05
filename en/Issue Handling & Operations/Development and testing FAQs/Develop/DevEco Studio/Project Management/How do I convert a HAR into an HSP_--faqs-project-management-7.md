---
title: "How do I convert a HAR into an HSP?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-project-management-7
fileName: faqs-project-management-7
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Project Management"
updated: "2026-05-15 01:46:23"
---
# How do I convert a HAR into an HSP?

To convert a [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package) into an [HSP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/in-app-hsp), perform the following steps:

1. Create an HSP, copy the HAR to the lib directory, and configure the HAR under dependencies in the oh-package.json5 file of the HSP.
  ```
  "dependencies": {
    "myhar": "file:./lib/myHar.har" // MyHar.Har path: oh-package.json5 file in the same directory as the lib folder
  },
  ```
2. Export the HAR content from the Index.ets file of the HSP.
  ```
  export * as myhar from 'myhar';
  ```
3. Compile the HSP.
