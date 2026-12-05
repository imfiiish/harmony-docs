---
title: "Why the preferences data is lost after the application is restarted?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-28
fileName: faqs-local-database-management-28
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:56"
---
# Why the preferences data is lost after the application is restarted?

The preferences data is lost because it is not persisted. To persist preferences data, call **preferences.flush()** after **preferences.put(key, value)**. If **flush()** is not called, the preferences data may be stored only in the memory and not written to the persistent storage. As a result, the preferences data is lost after the application exits.

**Reference**

[Persisting User Preferences (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/data-persistence-by-preferences)
