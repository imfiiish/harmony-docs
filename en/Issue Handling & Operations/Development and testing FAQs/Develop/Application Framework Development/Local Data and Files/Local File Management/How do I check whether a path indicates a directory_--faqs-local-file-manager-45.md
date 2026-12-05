---
title: "How do I check whether a path indicates a directory?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-45
fileName: faqs-local-file-manager-45
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:47:00"
---
# How do I check whether a path indicates a directory?

You can use **fileIo.statSync(dirPath).isDirectory()** to check whether the specified path is a directory. If **true** is returned, it is a directory.

**Reference**

[isDirectory](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#isdirectory)
