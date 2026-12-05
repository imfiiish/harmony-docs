---
title: "Overview of Multithreaded Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multithread-develop-overview
fileName: multithread-develop-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Multithreaded Development"
updated: "2026-12-02 11:50:09"
---
# Overview of Multithreaded Development

In ArkTS application development, different service scenarios require different concurrency capabilities and task types.

There are three types of concurrent tasks in common service scenarios:

[Time-consuming tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/time-consuming-task-overview): These involve significant computation or multiple I/O operations and take a long time to execute.

[Continuous tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/long-time-task-overview): These include tasks like listening or periodically collecting data that need to run continuously over extended periods.

[Resident tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resident-task-overview): These are bound to the lifecycle of the main thread or closely integrated with it.

Different task types can be further classified. For example, time-consuming tasks can be CPU intensive, I/O intensive, or synchronous, each corresponding to different service scenarios. TaskPool and Worker both support multithreaded concurrency. You can select the concurrency capability as required. For details, see [Use Case Comparison](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-vs-worker#use-case-comparison).

The following sections will list common scenarios and examples in multithreaded development.
