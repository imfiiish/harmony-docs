---
title: "Does fs.write() support encoding formats other than UTF-8?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-11
fileName: faqs-local-file-manager-11
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:51"
---
# Does fs.write() support encoding formats other than UTF-8?

**Question**

1. Does **fs.write()** support other encoding formats besides UTF-8?

2. Does it support different encoding formats like the utility class **TextEncoder**?

**Answer**

Currently, **fs.write()** supports UTF-8 only. You can write a method to convert the data into an **ArrayBuffer** object in the memory, and then save it to a file.
