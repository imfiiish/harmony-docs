---
title: "What is the difference between batchInsert() and insert()?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-18
fileName: faqs-local-database-management-18
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:52"
---
# What is the difference between **batchInsert()** and **insert()**?

**batchInsert()** offers 100 times higher efficiency than **insert()**. When 100 records need to be inserted, 100 operations are required for transaction insertion, but only one operation is required for batch insertion. The **batchInsert()** API writes data in a single operation, and the internal transaction processing mechanism is included.
