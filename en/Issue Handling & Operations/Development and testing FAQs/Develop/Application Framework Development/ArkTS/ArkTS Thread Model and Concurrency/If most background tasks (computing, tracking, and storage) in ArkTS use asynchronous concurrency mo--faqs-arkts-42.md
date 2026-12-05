---
title: "If most background tasks (computing, tracking, and storage) in ArkTS use asynchronous concurrency mode, will the main thread respond more slowly and finally cause frame freezing and frame loss?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-42
fileName: faqs-arkts-42
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:53"
---
# If most background tasks (computing, tracking, and storage) in ArkTS use asynchronous concurrency mode, will the main thread respond more slowly and finally cause frame freezing and frame loss?

If I/O operations are not involved, asynchronous tasks of ArkTS APIs are triggered during the main thread's micro task execution phase and still occupy the main thread. You are advised to use TaskPool to distribute tasks to the background task pool for execution.
