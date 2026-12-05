---
title: "How do I fully utilize the device performance with a limited number of threads?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-60
fileName: faqs-arkts-60
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:55"
---
# How do I fully utilize the device performance with a limited number of threads?

Creating an ArkTS worker thread generates a new ArkTS engine instance, which occupies extra memory. To manage concurrency, ArkTS provides TaskPool APIs—similar to GCD's thread pool—that execute tasks without requiring manual thread lifecycle management. Tasks are scheduled on a limited number of shared worker threads (ArkTS engine instances) for execution, and the system dynamically adjusts the number of these threads based on the current load to optimize hardware utilization.

In application development that requires a large number of threads, you are advised to:

Convert multi-thread tasks into concurrent tasks and distribute them through TaskPool; execute I/O tasks in the calling thread (which can be a TaskPool thread), instead of starting new threads; use worker threads (up to 64) for some resident CPU intensive tasks.

**Reference**

[Comparison Between TaskPool and Worker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-vs-worker)
