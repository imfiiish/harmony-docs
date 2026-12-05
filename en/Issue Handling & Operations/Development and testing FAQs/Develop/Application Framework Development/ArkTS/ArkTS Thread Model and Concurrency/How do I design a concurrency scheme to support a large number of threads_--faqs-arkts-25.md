---
title: "How do I design a concurrency scheme to support a large number of threads?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-25
fileName: faqs-arkts-25
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:47"
---
# How do I design a concurrency scheme to support a large number of threads?

The system uses ArkTS as the development language, with its underlying thread model integrated with libuv. As a result, when an application process starts, multiple I/O threads are used to handle I/O operations. For a JS thread, asynchronous I/O operations are executed in I/O threads, allowing it to handle other tasks simultaneously. This prevents blocking and waiting issues. ArkTS also provides TaskPool APIs for concurrency, similar to GCD's thread pool, allowing tasks to be executed without managing thread lifecycles. In scenarios where a large number of threads are required, you are advised to:

- Convert multi-thread tasks into concurrent tasks and distribute them through TaskPool.
- Execute I/O tasks in the calling thread (which can be a TaskPool thread), instead of starting new threads.
- Use worker threads (up to 64) for resident CPU intensive tasks.

**Reference**

[Comparison Between TaskPool and Worker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-vs-worker)
