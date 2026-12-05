---
title: "How do I obtain the SQLite version supported by the system?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-10
fileName: faqs-local-database-management-10
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:50"
---
# How do I obtain the SQLite version supported by the system?

The current SQLite version is 3.40.1. The SQLite version is built in HarmonyOS, with RDB APIs encapsulated. Currently, you cannot reference the latest SQLite version.

Instead of using SQLite, you are advised to use a higher level API [@ohos.data.relationalStore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-relationalstore), which provides APIs for adding, deleting, modifying, and querying data and directly runs SQL statements passed in to handle complex data operations based on the SQLite component.
