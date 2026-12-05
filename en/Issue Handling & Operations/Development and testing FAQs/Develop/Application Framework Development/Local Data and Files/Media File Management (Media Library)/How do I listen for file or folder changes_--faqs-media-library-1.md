---
title: "How do I listen for file or folder changes?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-media-library-1
fileName: faqs-media-library-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Media File Management (Media Library)"
updated: "2026-11-13 02:32:09"
---
# How do I listen for file or folder changes?

Use **fs.createWatcher** to listen for file or folder changes and handle the changes asynchronously through the callback function. The notification processing policies need to be controlled by the application based on its services. File or folder changes can be stored in a message queue and periodically updated.

**Reference**

[fs.createWatcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiocreatewatcher10)
