---
title: "How do I implement a mixed text and image layout?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-23
fileName: faqs-arkui-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:53"
---
# How do I implement a mixed text and image layout?

1. Lightweight mixed text and image layout: Nest Span and ImageSpan child components in the Text component. For details, see Example 1: Setting the Alignment Mode in ImageSpan.
2. Rich mixed text and image layout with interactive text editing: Use the RichEditor component, add text content through addTextSpan(), and add image content through addImageSpan(). For details, see Example 1: Updating the Text Style in RichEditor.
