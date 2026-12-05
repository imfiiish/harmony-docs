---
title: "Must bundleName in createKVManager() be the application's bundle name?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-24
fileName: faqs-local-database-management-24
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:55"
---
# Must bundleName in createKVManager() be the application's bundle name?

When **createKVManager()** is used to create a KVManger instance, the value of **bundleName** may not necessarily be the application's bundle name. However, when **closeKVStore()** or **deleteKVStore()** is used, the value of **appId** must be the same as the value of **bundleName**. To avoid confusion, you are advised to use the application's bundle name.
