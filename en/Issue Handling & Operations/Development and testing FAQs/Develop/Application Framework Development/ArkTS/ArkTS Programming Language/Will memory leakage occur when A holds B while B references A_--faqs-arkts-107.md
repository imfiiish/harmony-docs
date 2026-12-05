---
title: "Will memory leakage occur when A holds B while B references A?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-107
fileName: faqs-arkts-107
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:02"
---
# Will memory leakage occur when A holds B while B references A?

The memory management and GC of Ark VMs use the root reachability algorithm, which resolves the circular reference problem, avoiding memory leakage in the aforementioned scenario.
