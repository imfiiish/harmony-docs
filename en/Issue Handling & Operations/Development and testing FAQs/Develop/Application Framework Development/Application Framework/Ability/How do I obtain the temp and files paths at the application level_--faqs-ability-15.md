---
title: "How do I obtain the temp and files paths at the application level?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-15
fileName: faqs-ability-15
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:46:50"
---
# How do I obtain the temp and files paths at the application level?

Obtain them from the context. For example:

- Use this.context.getApplicationContext().tempDir to obtain the temp path.
- Use this.context.getApplicationContext().filesDir to obtain the file path.

**Reference**

[Obtaining Application File Paths](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#obtaining-application-file-paths)
