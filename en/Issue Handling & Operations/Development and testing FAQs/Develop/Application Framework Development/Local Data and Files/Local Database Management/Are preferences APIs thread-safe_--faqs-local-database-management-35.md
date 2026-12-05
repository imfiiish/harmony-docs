---
title: "Are preferences APIs thread-safe?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-35
fileName: faqs-local-database-management-35
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:58"
---
# Are preferences APIs thread-safe?

The preferences APIs are thread-safe, and multi-thread access can ensure data consistency. However, the threads involved in multi-thread access must belong to the same process.
