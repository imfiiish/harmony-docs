---
title: "Which has a higher priority, the main thread or child thread? What are their task execution policies?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-35
fileName: faqs-arkts-35
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:52"
---
# Which has a higher priority, the main thread or child thread? What are their task execution policies?

The main thread, serving as the UI thread, has the highest priority. During high load, it responds more promptly, while during low load, its execution pace is similar to all threads regardless of priority.

The scheduling of child threads can be affected by priority settings and task priorities.
