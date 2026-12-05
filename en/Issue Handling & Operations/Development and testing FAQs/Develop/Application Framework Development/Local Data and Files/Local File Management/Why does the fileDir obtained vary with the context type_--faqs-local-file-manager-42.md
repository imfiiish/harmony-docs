---
title: "Why does the fileDir obtained vary with the context type?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-42
fileName: faqs-local-file-manager-42
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:59"
---
# Why does the fileDir obtained vary with the context type?

**Question**

The value of **fileDir** varies with the context type.

1. The directory obtained based on the application context is **/data/storage/el2/base/files**.

2. The directory obtained based on the ability context is **/data/storage/el2/base/haps/entry/files**.

**Answer**

Due to the system design, the directory obtained varies with the context type. An application may have multiple abilities, each corresponding to one **haps** in the sandbox directory.

**Reference**

[Application Sandbox Directory and Application Sandbox Path](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory#application-sandbox-directory-and-application-sandbox-path)
