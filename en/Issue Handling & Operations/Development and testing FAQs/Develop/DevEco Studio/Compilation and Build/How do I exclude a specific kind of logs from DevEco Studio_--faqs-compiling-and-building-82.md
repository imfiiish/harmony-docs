---
title: "How do I exclude a specific kind of logs from DevEco Studio?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-82
fileName: faqs-compiling-and-building-82
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# How do I exclude a specific kind of logs from DevEco Studio?

Use **^(?!.*xxx).*$** regular expression to search logs. This regular expression can be applied to full logs, including **domain** and **tag**.

**Reference**

[Filtering Logs](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-setup-hilog#section1022292292216)
