---
title: "Why is the API for obtaining the user's Download directory unavailable?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-41
fileName: faqs-local-file-manager-41
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:59"
---
# Why is the API for obtaining the user's Download directory unavailable?

This API is available only to PCs/2-in-1 devices. You can download files to the [application sandbox directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory) and then use the **save** method of [@ohos.file.picker (Picker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker) to save them to the user's **Download** directory.
