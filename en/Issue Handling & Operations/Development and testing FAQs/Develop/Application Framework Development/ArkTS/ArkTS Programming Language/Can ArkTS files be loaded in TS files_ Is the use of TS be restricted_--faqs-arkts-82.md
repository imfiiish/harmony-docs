---
title: "Can ArkTS files be loaded in TS files? Is the use of TS be restricted?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-82
fileName: faqs-arkts-82
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:59"
---
# Can ArkTS files be loaded in TS files? Is the use of TS be restricted?

ArkTS files cannot be called in TS files. For some syntax not allowed in ArkTS, such as the **with** statement, you can write it in TS files and then call it in ArkTS files.

The use of TS/JS files is not restricted. However, importing ETS files in TS/JS files is restricted.
