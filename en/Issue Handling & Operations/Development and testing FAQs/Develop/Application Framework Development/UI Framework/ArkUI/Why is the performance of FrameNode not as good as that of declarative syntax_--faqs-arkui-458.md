---
title: "Why is the performance of FrameNode not as good as that of declarative syntax?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-458
fileName: faqs-arkui-458
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# Why is the performance of FrameNode not as good as that of declarative syntax?

The attribute setting process of FrameNode is longer than that of ArkTS. This is because ArkTS uses the declarative UI paradigm and generates complete attribute configurations during compilation. FrameNode, as an imperative UI node, needs to dynamically apply attribute changes during running. ArkTS sets all attributes of a component at a time, while FrameNode sets each attribute of a node one by one. Each attribute setting requires a cross-language communication, increasing the performance overhead. If you need to dynamically modify the component tree or reuse components, you are advised to set or modify only necessary attributes to optimize performance.
