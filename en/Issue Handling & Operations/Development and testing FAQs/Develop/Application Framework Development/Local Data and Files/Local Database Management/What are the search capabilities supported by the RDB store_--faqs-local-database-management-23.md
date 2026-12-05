---
title: "What are the search capabilities supported by the RDB store?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-23
fileName: faqs-local-database-management-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:55"
---
# What are the search capabilities supported by the RDB store?

SQL query: The RDB store leverages the SQLite underlying, which supports standard SQL query syntax and can perform operations such as **SELECT**, **INSERT**, **UPDATE**, and **DELETE**.

Index: You can create indexes for columns to improve query performance. You can use the **CREATE INDEX** statement to create an index in SQLite.

Join query: You can use the **JOIN** keyword to perform multi-table join query.

Full-text search: SQLite support full-text search through the FTS3 extension module.
