---
title: "Regarding relationalStore.RdbStore, how do I query a database? Do I need to create a child thread to query the database?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-47
fileName: faqs-local-database-management-47
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:47:01"
---
# Regarding relationalStore.RdbStore, how do I query a database? Do I need to create a child thread to query the database?

You can use [query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-data-relationalstore-rdbstore#query10) provided by the [@ohos.data.relationalStore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-relationalstore) module to query the database. This API is asynchronous, and you do not need to start a child thread for querying the database.
