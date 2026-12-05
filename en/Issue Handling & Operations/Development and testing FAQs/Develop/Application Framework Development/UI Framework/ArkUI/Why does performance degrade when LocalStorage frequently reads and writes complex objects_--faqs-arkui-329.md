---
title: "Why does performance degrade when LocalStorage frequently reads and writes complex objects?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-329
fileName: faqs-arkui-329
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# Why does performance degrade when LocalStorage frequently reads and writes complex objects?

The read and write operations of LocalStorage are synchronous, which means that the program blocks and waits for the operation to complete before continuing to execute subsequent code. Due to the synchronous blocking feature, frequent operations will cause the main thread to freeze, especially when complex objects need to be serialized or deserialized. Therefore, frequent modification of complex objects is not recommended.
