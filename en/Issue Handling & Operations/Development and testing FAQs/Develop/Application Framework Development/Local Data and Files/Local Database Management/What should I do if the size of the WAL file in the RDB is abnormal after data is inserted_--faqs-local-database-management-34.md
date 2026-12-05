---
title: "What should I do if the size of the WAL file in the RDB is abnormal after data is inserted?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-34
fileName: faqs-local-database-management-34
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:57"
---
# What should I do if the size of the WAL file in the RDB is abnormal after data is inserted?

**Solution**

If data is added, deleted, and modified frequently when a read transaction is open or the result set is not closed, error 14800047 will be thrown when the WAL file size exceeds the default upper limit.

To solve this problem, check the result set or transaction status.
