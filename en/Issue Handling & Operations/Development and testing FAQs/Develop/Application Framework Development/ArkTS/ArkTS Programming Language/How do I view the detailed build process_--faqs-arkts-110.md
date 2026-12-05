---
title: "How do I view the detailed build process?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-110
fileName: faqs-arkts-110
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:03"
---
# How do I view the detailed build process?

In the **hvigor-config.json5** file under the **hvigor** directory, uncomment the line "logging": { // "level": "info" } by removing the '//' before it, and change the value from **'info'** to **'debug'**, so that it becomes **"logging": { "level": "debug" }**. With this change, you will be able to see the detailed build process.
