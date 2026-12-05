---
title: "How can I create a thread?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-2
fileName: faqs-arkts-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:47"
---
# How can I create a thread?

- Use Worker to create threads in ArkTS. Independent from the main thread, the worker thread cannot directly operate the UI. A maximum of 64 worker threads can be created.
- Use TaskPool to create thread tasks in ArkTS.
- With the NAPI mechanism, create threads using the standard thread APIs in C code.
