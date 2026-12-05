---
title: "Do Worker and TaskPool limit the number of threads?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-28
fileName: faqs-arkts-28
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:50"
---
# Do Worker and TaskPool limit the number of threads?

TaskPool dynamically adjusts the number of threads and does not support manual configuration. You only need to add tasks to the pool and make sure high-priority tasks are executed first.

Up to 64 worker threads can be created. If the number of worker threads exceeds the upper limit, the creation fails.

TaskPool and Worker are independent of each other. Therefore, TaskPool remains unaffected when the number of worker threads reaches the upper limit (64), and dynamically adjusts the number of threads based on hardware conditions and task loads.

**Reference**

[Comparison Between TaskPool and Worker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-vs-worker)
