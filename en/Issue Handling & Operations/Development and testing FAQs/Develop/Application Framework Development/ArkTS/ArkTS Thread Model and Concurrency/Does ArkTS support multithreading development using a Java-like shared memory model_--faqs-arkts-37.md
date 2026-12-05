---
title: "Does ArkTS support multithreading development using a Java-like shared memory model?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-37
fileName: faqs-arkts-37
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Thread Model and Concurrency"
updated: "2026-05-15 01:46:52"
---
# Does ArkTS support multithreading development using a Java-like shared memory model?

Multiple threads cannot simultaneously perform operations on the same memory object through locking.

ArkTS is an actor model that supports inter-thread memory isolation. Currently, only SharedArrayBuffer and native-layer objects can be shared.

**Reference**

[Overview of Multithreaded Concurrency](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-thread-concurrency-overview)
