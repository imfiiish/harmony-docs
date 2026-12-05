---
title: "Overview of Inter-Thread Communication Objects"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/serializable-overview
fileName: serializable-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Inter-Thread Communication > Inter-Thread Communication Objects"
updated: "2026-12-02 11:51:21"
---
# Overview of Inter-Thread Communication Objects

In multithreaded concurrency scenarios, such as creating background threads via TaskPool or Worker, data interaction between different threads is necessary. Due to memory isolation between threads, inter-thread communication objects must implement value copying or memory sharing through serialization.

- A maximum of 16 MB data can be serialized at a time.
- Serialization does not support complex types decorated with decorators such as @State, @Prop, and @Link.

Currently, ArkTS supports the following types of objects for inter-thread communication:

- Regular objects: ArkTS supports direct passing of basic data types and custom objects (which must comply with serialization specifications).
- Container objects: ArkTS supports direct passing of container objects (which must comply with serialization specifications).
- ArrayBuffer objects: used for efficient transmission of binary data, suitable for large segments of contiguous memory data (such as image or audio raw data).
- SharedArrayBuffer objects: ArkTS supports shared memory across multiple threads, allowing direct access to the same memory area between threads, enhancing data transfer efficiency.
- Transferable objects (NativeBinding objects): ArkTS supports transferring object ownership across threads (such as file descriptors and graphics resources), after which the original thread no longer has access rights.
- Sendable objects: Objects that comply with the ArkTS language specification and can be shared, must be marked with the @Sendable decorator and meet Sendable constraints. For details, see Usage Rules and Constraints for Sendable.
