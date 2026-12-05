---
title: "How do I set the font file path when registering a custom font in the font manager?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-32
fileName: faqs-local-file-manager-32
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:57"
---
# How do I set the font file path when registering a custom font in the font manager?

You are advised to place font files in the **rawfile** directory and access them through **/data/storage/el1/bundle/entry/resources/rawfile/**. Do not place oversized files here because they will occupy the storage space required for installing your application.

**Reference**

[Resource Categories and Access](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access)
