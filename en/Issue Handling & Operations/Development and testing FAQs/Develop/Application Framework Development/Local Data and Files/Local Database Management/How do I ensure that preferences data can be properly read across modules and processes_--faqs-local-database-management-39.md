---
title: "How do I ensure that preferences data can be properly read across modules and processes?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-39
fileName: faqs-local-database-management-39
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:58"
---
# How do I ensure that preferences data can be properly read across modules and processes?

**Answer**

Cross-module interaction

Since the preference instance varies with the context, data may fail to be obtained in cross-module and cross-page scenarios. To solve this problem, use a singleton class to store a global context in Ability or use an application-level context.

Cross-process interaction

Generally, different processes can access a preferences file only in the same sandbox. You can use dataGroupId to share a preferences file across processes.
