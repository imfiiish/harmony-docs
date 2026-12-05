---
title: "What is the memory sharing principle of a sendable class object of ArkTS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-38
fileName: faqs-arkts-38
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:52"
---
# What is the memory sharing principle of a sendable class object of ArkTS?

The sendable class is an extension of the actor model, where the memory of a sendable object is shared among threads. Each sendable object is operated exclusively within a single thread, ensuring a lock-free execution. To prevent multiple threads from simultaneously accessing a sendable object, use the synchronization mechanism to ensure thread safe.

A sendable object must meet the following specifications:

1. The member property is of the sendable or basic type (string, number, or boolean).
2. Member properties must be initialized explicitly.
3. Member functions cannot use closures. Only input parameters, this member, or variables imported through import can be used.
4. Only a sendable class can inherit from another sendable class.
5. @Sendable can be used only in .ets files.
6. Private properties are not supported. Use public instead.
7. The file to export cannot contain non-sendable properties.

**Reference**

[Overview of Multithreaded Concurrency](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-thread-concurrency-overview)
