---
title: "What should I do if Picker does not have the permission during the cold startup of an application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-46
fileName: faqs-local-file-manager-46
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:47:00"
---
# What should I do if Picker does not have the permission during the cold startup of an application?

During the cold startup, the Picker does not have the permission to read the file URI. To solve this problem, you can copy the file to the sandbox directory and obtain the file during cold startup.

**Reference**

[fileIo.copyFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-fs#fileiocopyfile)

[Application Sandbox Directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory)
