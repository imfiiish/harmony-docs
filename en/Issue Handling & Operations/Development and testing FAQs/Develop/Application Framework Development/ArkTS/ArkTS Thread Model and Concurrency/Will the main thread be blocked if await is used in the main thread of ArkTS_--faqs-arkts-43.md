---
title: "Will the main thread be blocked if await is used in the main thread of ArkTS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-43
fileName: faqs-arkts-43
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:54"
---
# Will the main thread be blocked if await is used in the main thread of ArkTS?

await suspends the current asynchronous task and wakes up the task until the conditions are met, allowing the main thread to process other tasks.
