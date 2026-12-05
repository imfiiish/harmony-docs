---
title: "How do I ensure that only one write operation is performed at a time in an SQLite-based database? How do I create an index?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-14
fileName: faqs-local-database-management-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:51"
---
# How do I ensure that only one write operation is performed at a time in an SQLite-based database? How do I create an index?

You can use transactions to ensure that only one write operation is performed at a time. To create an index, refer to the index creation syntax specifications in the SQLite official document.

1. Define constants of the SQL statement.

const SQL_CREATE_TABLE = 'CREATE TABLE IF NOT EXISTS employee (id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT NOT NULL,age INTEGER,salary REAL)';

const CREATE_INDEX = 'CREATE INDEX idx_name ON employee (name)';

2. Use **executeSql** to execute the SQL statement that contains specified parameters but does not return values.

this.rdbStore.executeSql(SQL_CREATE_TABLE);

this.rdbStore.executeSql(CREATE_INDEX);

**Reference**

[beginTransaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-data-relationalstore-rdbstore#begintransaction)
