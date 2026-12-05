---
title: "How do I create a file if the file to open does not exist?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-3
fileName: faqs-local-file-manager-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:47"
---
# How do I create a file if the file to open does not exist?

Use **fs.open(path: string, mode?: number)** with **mode** set to **fs.OpenMode.CREATE**. **fs.OpenMode.CREATE** creates a file if it does not exist.

**Reference**

[@ohos.file.fs (File Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs)
