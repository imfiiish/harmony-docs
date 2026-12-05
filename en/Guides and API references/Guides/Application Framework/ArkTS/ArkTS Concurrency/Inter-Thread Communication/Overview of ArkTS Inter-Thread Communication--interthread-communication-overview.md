---
title: "Overview of ArkTS Inter-Thread Communication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/interthread-communication-overview
fileName: interthread-communication-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Inter-Thread Communication"
updated: "2026-12-02 11:50:09"
---
# Overview of ArkTS Inter-Thread Communication

Inter-thread communication involves the exchange of data between concurrent threads. Given that ArkTS is compatible with TS/JS, its runtime is implemented using the actor model with memory isolation, similar to other JS engines.

The behavior of inter-thread communication in ArkTS varies depending on the type of data object involved. For instance, regular JS objects, ArrayBuffer objects, and SharedArrayBuffer objects each exhibit different behaviors, including serialization and deserialization, data transfer, and data sharing.

Taking JS objects as an example, inter-thread communication uses the standard Structured Clone algorithm for serialization and deserialization. This process involves converting JS objects into engine-independent data (such as strings or memory blocks) and then restoring them into new objects with the same content in another concurrent task. This typically requires deep copying, which can be less efficient. In addition to standard JS serialization and deserialization, ArkTS supports the transfer of native JS object and the sharing of [Sendable objects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable).

Figure 1 Serialization and deserialization principles

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/9etlj5UmQt6AePJzYEA_EQ/en-us_image_0000002800268612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130414Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAD47149034EB895545DCAF335ADC22FE9DE43B0E569D9724CABDA2855D842EF)

Currently, ArkTS provides two concurrency capabilities for inter-thread communication: TaskPool and Worker.

- Worker is the standard API for cross-thread communication in the actor model. Its usage patterns are similar to those of Web Worker or Node.js Worker.
- TaskPool provides a more powerful and user-friendly API for concurrent programming. The behavior of object passing across concurrent tasks in TaskPool is consistent with that of Worker, utilizing the standard Structured Clone algorithm. The time required for concurrent communication increases with the size of the objects involved.

Based on the TaskPool and Worker concurrency interfaces provided by ArkTS, multiple inter-thread communication capabilities are supported to meet different inter-thread communication scenarios, such as [using TaskPool to execute independent time-consuming tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/independent-time-consuming-task), [using TaskPool to execute multiple time-consuming tasks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-time-consuming-tasks), [communication between TaskPool tasks and the host thread](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-communicates-with-mainthread), [instant message communication between Worker and the host thread](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/worker-communicates-with-mainthread), and [Worker synchronously invoking host thread interfaces](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/worker-invoke-mainthread-interface). In addition, through the [Node-API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-introduction) mechanism, C++ threads can invoke ArkTS interfaces across threads.
