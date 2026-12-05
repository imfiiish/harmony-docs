---
title: "Is a synchronous Hash.hash API available?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-13
fileName: faqs-local-file-manager-13
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:52"
---
# Is a synchronous Hash.hash API available?

**Answer**

[@ohos.file.hash](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-hash) provides the file hash processing capability.

Currently, only the asynchronous [Hash.hash](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-hash#hashhash) method is available. To implement the synchronous logic, call the **Hash.hash** method in a callback.
