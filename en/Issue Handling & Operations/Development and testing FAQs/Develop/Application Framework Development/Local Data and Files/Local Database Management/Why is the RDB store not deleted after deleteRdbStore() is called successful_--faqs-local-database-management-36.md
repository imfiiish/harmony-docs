---
title: "Why is the RDB store not deleted after deleteRdbStore() is called successful?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-36
fileName: faqs-local-database-management-36
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:58"
---
# Why is the RDB store not deleted after deleteRdbStore() is called successful?

If a custom path is set in **StoreConfig** when an RDB store is created, the RDB store can be deleted only by [deleteRdbStore10+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-data-relationalstore-f#relationalstoredeleterdbstore10). After the database is deleted, you are advised to set the RDB store object to **null** to avoid memory leakage.

**Reference**

[@ohos.data.relationalStore (RDB Store)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-relationalstore)
