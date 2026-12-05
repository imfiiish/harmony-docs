---
title: "Introduction to HiTraceChain"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hitracechain-intro
fileName: hitracechain-intro
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Distributed Call Chain Tracing"
updated: "2026-12-02 11:53:00"
---
# Introduction to HiTraceChain

#### Overview

HiTraceChain is a lightweight implementation of the distributed call chain tracing. It allows applications to trace cross-thread, cross-process, and cross-device service calls. With HiTraceChain, a unique ID is generated for a service process, passed throughout the service process, and associated with various output information (including HiTraceMeter logging, application events, and HiLog logs). During debugging and fault locating, you can use the unique **chainId** to quickly correlate various information related to the service process. HiTraceChain provides APIs to implement call chain tracing throughout a service process. This can help you quickly obtain the run log for the call chain of a service process and locate faults across devices, processes, and threads.

#### Basic Concepts

**HiTraceId**: tracing ID provided by HiTraceChain, which uniquely identifies the call chain of a service process.

**chainId**: tracing chain ID, which is a part of **HiTraceId** and uniquely identifies the service process that is being traced.

**spanId**: span ID, which is a part of **HiTraceId** and uniquely identifies a specific task of the service process in a service. Different span IDs can be created for distinguishing tasks. The default value is **0**. When an API is called to create a **spanId**, or **HiTraceId** is automatically passed, a new **spanId** is generated.

**parentSpanId**: parent span ID, which is a part of **HiTraceId** and identifies the parent task of the current task. Different parent span IDs can be used to display the hierarchical relationship between tasks. The default value is **0**. A new **spanId** is created by assigning the current **spanId** to **parentSpanId**.

#### Implementation Principles

1. **Generate a HiTraceId**: After HiTraceChain tracing is enabled, a globally unique trace ID **HiTraceId** is generated in the Thread Local Storage (TLS) of the calling thread.
2. **Obtain the HiTraceId**: The native layer directly obtains **HiTraceId** from the TLS, and the ArkTS layer obtains **HiTraceId** from the TLS of the native layer through the Node-API.
3. **Pass the HiTraceId**: During the service process, you can obtain the **HiTraceId** from the TLS of the current thread, pass it between different threads (such as **thread1** and **thread2**), processes (such as **APP1** and **APP2**), and devices (such as **Device1** and **Device2**), and set the **HiTraceId** in the TLS of other threads to ensure that all related threads can access the unique **HiTraceId** in the same service process.
4. **Record information**: For service processes that enable HiTraceChain, the **HiTraceId** is included in the output information (such as HiTraceMeter logs, application events, and HiLog logs). You can correlate the information with **HiTraceId** to enable cross-device call-chain tracing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/B7eC51v8Ra6NOIdglls1XQ/en-us_image_0000002828669773.png?HW-CC-KV=V1&HW-CC-Date=20261205T130444Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B621EC1AC637ADBE1DB5986ABF8B148199FB0A12DBD1F4A8753008A80A46A69)

#### Constraints

You can set [HiTraceFlag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hitracechain#hitraceflag) to enable asynchronous call tracing. **HiTraceId** can be automatically transferred in the automatic transfer mechanism of **HiTraceChain**.

The following table lists some common mechanisms that support and do not support HiTraceChain automatic transfer. If it is not supported, **HiTraceId** cannot be passed to the created asynchronous tasks, threads, or processes. As a result, the HiTraceChain tracing is interrupted. In this case, you need to manually pass and set **HiTraceId** to implement complete tracing.

| Scenario | Asynchronous Task | Cross-thread | Cross-process | Cross-device |
| --- | --- | --- | --- | --- |
| Mechanisms that support HiTraceChain automatic propagation | [async/await](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/async-concurrency-overview#asyncawait) [Promise](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/async-concurrency-overview#promise) | [HiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-intro) [napi_async_work](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-asynchronous-task) [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ffrt-overview) | [IPC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ipc-rpc-overview) | [RPC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ipc-rpc-overview) |
| Mechanisms that do not support HiTraceChain automatic propagation | Macro tasks and their asynchronous tasks (for example, [setTimeout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-timer#settimeout), [setInterval](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-timer#setinterval), etc.) | [TaskPool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-introduction) [Worker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/worker-introduction) Threads created by the C++ standard library std::thread, pthread_create, std::async, etc. | [Socket](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/socket-connection) [Ashmem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#ashmem8) | - |
