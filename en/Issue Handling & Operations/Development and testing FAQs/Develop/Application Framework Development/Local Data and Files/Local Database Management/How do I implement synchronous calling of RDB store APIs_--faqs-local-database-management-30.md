---
title: "How do I implement synchronous calling of RDB store APIs?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-30
fileName: faqs-local-database-management-30
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:56"
---
# How do I implement synchronous calling of RDB store APIs?

To achieve synchronous calling, you are advised to use the **async/await** syntax to encapsulate the **getRdbStore()** API. For performance-sensitive scenarios, you can directly use the synchronous API. The asynchronous encapsulation applies to scenarios where UI blocking needs to be avoided.

Since API version 12, synchronous APIs are provided for adding, deleting, modifying, and querying data in an RDB store. For details, see [insertSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-data-relationalstore-rdbstore#insertsync12).
