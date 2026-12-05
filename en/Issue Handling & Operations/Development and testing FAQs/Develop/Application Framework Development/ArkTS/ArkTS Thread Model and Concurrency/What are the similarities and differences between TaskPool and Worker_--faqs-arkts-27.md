---
title: "What are the similarities and differences between TaskPool and Worker?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-27
fileName: faqs-arkts-27
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:49"
---
# What are the similarities and differences between TaskPool and Worker?

- Differences: Worker and TaskPool are concurrent APIs of different granularities. TaskPool provides task-level APIs, while Worker provides APIs at the thread or service level. TaskPool simplifies concurrent programming by supporting priority setting and task cancellation, and optimizes resource usage and scheduling through unified management.
- Similarities: Both feature memory isolation in interactions with JS-related threads, impose the same restrictions on parameters and data ranges, and incur overhead.

**Reference**

[Comparison Between TaskPool and Worker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-vs-worker)
