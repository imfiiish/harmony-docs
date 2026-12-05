---
title: "What should I do if the values inside cannot be obtained after storing an object in AppStorage?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-462
fileName: faqs-arkui-462
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# What should I do if the values inside cannot be obtained after storing an object in AppStorage?

**Question**

Data stored in **AppStorage** cannot be obtained. An exception occurs when an object that contains a string array is stored.

**Solution**

When **AppStorage** is used with **PersistentStorage** to implement persistent storage of UI states, string data can be stored, but nested objects (object arrays and object attributes) are not supported. Because the framework cannot detect the value changes of nested objects (including arrays) in **AppStorage**, data cannot be written back to **PersistentStorage**.

**Reference**

[PersistentStorage: Persisting Application State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-persiststorage#constraints)
