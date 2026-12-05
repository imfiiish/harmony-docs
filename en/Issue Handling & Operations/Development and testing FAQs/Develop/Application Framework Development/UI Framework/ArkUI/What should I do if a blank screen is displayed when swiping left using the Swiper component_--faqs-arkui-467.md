---
title: "What should I do if a blank screen is displayed when swiping left using the Swiper component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-467
fileName: faqs-arkui-467
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# What should I do if a blank screen is displayed when swiping left using the Swiper component?

Because the **isShown** of [cachedCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#cachedcount15) is set to **true**, preloaded nodes are drawn. When the number of cached nodes is greater than the number of child components contained in the Swiper, the blank content is rendered in the right node tree. As a result, a blank node is displayed when swiping to the left. To solve this problem, set the **isShown** of **cachedCount** to **false**.
