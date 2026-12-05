---
title: "Overview of Concurrency"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/concurrency-overview
fileName: concurrency-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency"
updated: "2026-12-02 11:49:47"
---
# Overview of Concurrency

Concurrency refers to the situation where multiple tasks are executed at the same time. On a multi-core device, tasks can be executed concurrently on different CPUs. On single-core devices, while multiple tasks are not executed at the same time, the CPU can switch between tasks when one is idle or performing I/O operations, thereby optimizing CPU resource utilization.

To improve the response speed and frame rate of applications and mitigate the impact of time-consuming tasks on the UI main thread, ArkTS provides two concurrency strategies: asynchronous concurrency and multithreaded concurrency.

- Asynchronous concurrency involves pausing asynchronous code at a certain point and resuming its execution later, ensuring that only one piece of code is running at any given moment. ArkTS supports asynchronous concurrency through Promises and async/await, which are well-suited for scenarios involving single I/O operations. For details, see [Asynchronous Concurrency](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/async-concurrency-overview).
- Multithreaded concurrency allows multiple code segments to be executed concurrently. While the UI main thread continues to handle user interactions and update the UI, background threads can perform time-consuming operations, thereby preventing application lag. ArkTS supports multithreaded concurrency through TaskPool and Worker, which are ideal for scenarios involving [time-consuming tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/time-consuming-task-overview). For details, see [Multithreaded Concurrency](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-thread-concurrency-overview).

In multithreaded concurrency scenarios, data communication between different threads is necessary. Different types of objects may use different transfer methods, such as copy or memory sharing.

Concurrency capability is widely used in various scenarios, including [asynchronous concurrent tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/async-concurrency-overview), [time-consuming tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/time-consuming-task-overview) (such as [CPU-intensive tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cpu-intensive-task-development), [I/O-intensive tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/io-intensive-task-development), and [synchronous tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/sync-task-development)), [long-running tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/long-time-task-overview), [resident tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resident-task-overview), and so on. Developers can select the appropriate concurrency strategy for optimization and development based on different task requirements and scenarios.
