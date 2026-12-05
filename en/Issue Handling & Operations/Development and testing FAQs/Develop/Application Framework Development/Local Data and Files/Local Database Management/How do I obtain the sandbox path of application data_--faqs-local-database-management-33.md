---
title: "How do I obtain the sandbox path of application data?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-33
fileName: faqs-local-database-management-33
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:57"
---
# How do I obtain the sandbox path of application data?

- RDB store
  .db file in **/data/app/el2/100/database/(*bundleName*)/entry/rdb/**

- KV store
  .db file in **/data/app/el2/100/database/(*bundleName*)/entry/kvdb/<*Default file name*>/single_ver/main/**

- Preferences
  **data/app/el2/100/base/(*bundleName*)/haps/entry/preferences**

Application persistent storage path:

"/data/app/el2/100/base/(bundleName)/haps/<module name>/files/persistent_storage"

Obtain **databaseDir** for the KV store or RDB store or **preferencesDir** for preferences (see [Obtaining Application File Paths](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#obtaining-application-file-paths)), and combine the path prefix and the file path.
