---
title: "Why does the ArkData StoreConfig.customDir not take effect?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-44
fileName: faqs-local-database-management-44
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:47:00"
---
# Why does the ArkData StoreConfig.customDir not take effect?

The setting does not take effect if the value passed in for **customDir** is an empty string or **undefined**. You should check whether the input value of **customDir** is correct.
