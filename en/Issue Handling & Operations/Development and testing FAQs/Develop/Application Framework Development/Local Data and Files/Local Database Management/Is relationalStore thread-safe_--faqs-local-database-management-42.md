---
title: "Is relationalStore thread-safe?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-42
fileName: faqs-local-database-management-42
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:59"
---
# Is relationalStore thread-safe?

**relationalStore** is thread-safe. However, worker threads run in an independent context and are isolated from the **relationalStore** instance of the main thread. Therefore, worker threads are not supported. ArkTS provides two multithreading solutions, TaskPool and Worker, both of which are implemented on the actor model. This model transfers data through events, which eliminates the need for handling complex issues such as lock contention, ensuring thread safety and a relatively high level of concurrency.

[@ohos.data.relationalStore (RDB Store)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-relationalstore)
