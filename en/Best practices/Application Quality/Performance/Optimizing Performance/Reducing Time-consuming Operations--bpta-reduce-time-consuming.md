---
title: "Reducing Time-consuming Operations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-reduce-time-consuming
fileName: bpta-reduce-time-consuming
lang: en
section: "Best practices > Application Quality > Performance  > Optimizing Performance"
updated: "2026-11-23 13:52:54"
---
# Reducing Time-consuming Operations

In application development, it is crucial to prevent the main thread from performing redundant and time-consuming operations. This can effectively reduce the load of the main thread and speed up the UI response.

#### Avoiding Redundant Operations on the Main Thread

Redundant operations refer to unnecessary, repetitive operations that add no substantial value to program functionality. These operations waste compute resources and reduce program running efficiency, especially when they are frequently performed. The following lists some common redundant operations in the release version:

- Printing debug logs
- Tracing
- Calling redundant or empty items

For details about the cases and performance test data, see [Common Redundant Operations](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-time-optimization-of-the-main-thread#section1193294163616).

#### Avoiding Processing Time-Consuming Operations in the High-frequency Callback

High-frequency callback APIs refer to events or callback functions that are frequently triggered during application running. Time-consuming operations need to be avoided in the following common high-frequency callback scenarios:

- High-Frequency Event Callback
- Component Reuse Callback
- Component Lifecycle Callback
- Repeated Rendering
- Component Properties

#### Avoiding Using Time-consuming APIs

- During application development, APIs for actions such as reading/writing files and processing data are often called. Improper use of these time-consuming APIs may cause performance issues such as latency, frame freezing, and frame loss. For details, see Avoiding Using Time-consuming APIs.
- The APIs encapsulated in the system framework can be used to access, manage, add, or update data and its structure. Database calls are usually time-consuming. Asynchronous APIs are provided for common operations such as adding, deleting, modifying, and querying data. Proper use of these APIs does not deteriorate the response performance. For details about the cases and performance experiment data, see Reducing Database API Calls.
