---
title: "What should I observe in RDB store thread-safe development?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-16
fileName: faqs-local-database-management-16
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:52"
---
# What should I observe in RDB store thread-safe development?

1. An RDB store supports a maximum of four read connections and multithreaded read is not restricted. Only one write connection is supported at a time, which allows only one thread to modify the database. When multiple threads attempt to obtain write connections, the write connection is not released. Other threads that apply for write connections enter the waiting state. If they wait for more than 2 seconds, error code 14800048 will be reported, indicating that the number of idle connections has been used up.
2. In multithreaded scenarios, if a thread has gained exclusive access to an object, other threads cannot access this object. Otherwise, an error may occur.
3. In multithreaded scenarios, do not start a transaction in any thread. A transaction affects the entire database. If a transaction is started in thread 1, and thread 2 inserts data and queries the data before the transaction is committed, the uncommitted data may fail to be queried.
