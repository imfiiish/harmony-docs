---
title: "Are multithreading operations on the preferences and databases thread-safe?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-41
fileName: faqs-arkts-41
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:53"
---
# Are multithreading operations on the preferences and databases thread-safe?

The methods are thread-safe.

- The preferences APIs are thread-safe and support multi-thread access, but synchronization control is essential for write operations to ensure data consistency.
- The SQLite database and ORM framework are thread-safe, but connections and operations must be properly managed.
