---
title: "Using Concurrency"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-concurrency-capability
fileName: bpta-concurrency-capability
lang: en
section: "Best practices > Application Quality > Performance  > Optimizing Performance"
updated: "2026-11-23 13:52:53"
---
# Using Concurrency

To optimize concurrent tasks in an application, the main thread should execute only UI drawing tasks and allocate non-UI time-consuming tasks to other threads or delay processing. Through the multi-thread asynchronous technology, the multi-core processor can be fully used to improve the concurrent processing capability of an application, reducing the waiting time and ensuring the smooth response of a UI.

#### Using Multi-Thread Capability

After a custom component is created, call the lifecycle callback **aboutToAppear()** before executing the **build** function. In this case, if time-consuming operations are performed in **aboutToAppear()**, the UI rendering will be blocked, increasing the load of the UI main thread. For time-consuming tasks that do not need to wait for results, use multi-thread to process the tasks to prevent the main thread from being blocked. Alternatively, you can change the time-consuming operations to asynchronous concurrent tasks or delay processing to ensure that the main thread preferentially processes the component drawing logic. You are advised to use multi-thread for CPU-intensive tasks, and the asynchronous model for I/O-intensive tasks. ArkTS provides two multi-thread concurrency solutions: TaskPool and Worker.

#### Using Asynchronous Capability

**Promise** and **async/await** are standard JavaScript syntax that provides [asynchronous concurrency](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/async-concurrency-overview). Asynchronous code ensures that actions initiated now finish later. It allows the execution of only one segment of code at a time and is therefore applicable to the development of a single I/O task, for example, a network request or a file read/write operation. You do not need to start another thread. The time-consuming operations can be performed asynchronously or delayed. For example, [to speed up the application cold start](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable), you can use **setTimeOut** to implement time-consuming operations.

#### Using Multi-Thread Communication

The serialization and deserialization processes are involved when objects or methods are transferred across threads. When an object is large and complex, the time required for serialization or deserialization will increase, which deteriorates the overall application performance. The asynchronous [Sendable object](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable) can be used to pass data between multiple threads. For details about the application scenarios, see [Sendable Use Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/sendable-guide) and [Case Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-threads-serialization-timeout-analysis#section219918501333).
