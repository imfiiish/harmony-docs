---
title: "How is a raw file read by the thread created by pthread?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-23
fileName: faqs-arkts-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:52"
---
# How is a raw file read by the thread created by pthread?

The raw file can be read by a thread-safe function:

1. Obtain and save a resource file object in the UI main thread.
2. Create a thread-safe function.
3. Call the thread-safe function in a non-main UI thread.
4. Read the file resources in rawfile via the thread-safe function.
