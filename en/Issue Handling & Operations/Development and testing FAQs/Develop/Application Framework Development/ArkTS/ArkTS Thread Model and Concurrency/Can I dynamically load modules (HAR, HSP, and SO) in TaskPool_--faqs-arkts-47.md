---
title: "Can I dynamically load modules (HAR, HSP, and SO) in TaskPool?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-47
fileName: faqs-arkts-47
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:54"
---
# Can I dynamically load modules (HAR, HSP, and SO) in TaskPool?

TaskPool provides the same dynamic loading capability as the main thread. However, after a TaskPool thread is loaded, it cannot be reused by the main thread due to modular thread isolation.
