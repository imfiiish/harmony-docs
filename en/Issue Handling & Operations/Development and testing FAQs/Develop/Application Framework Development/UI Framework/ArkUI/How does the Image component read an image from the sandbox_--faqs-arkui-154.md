---
title: "How does the Image component read an image from the sandbox?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-154
fileName: faqs-arkui-154
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How does the Image component read an image from the sandbox?

For the **Image** component to read an image from the sandbox, you cannot directly pass the application sandbox path; instead, you need to pass the application sandbox URI.

1. Use the fileUri module to obtain the sandbox path of the file.
2. Call the fileUri.getUriFromPath method to convert the sandbox path to a sandbox URI. Then, pass this URI to the Image component.

**Reference**

[@ohos.file.fileuri (File URI)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fileuri)
