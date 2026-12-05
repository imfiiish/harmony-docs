---
title: "Thread Model and Inter-Thread Communication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-universal-interthead-communication-0000002299257040
fileName: games-universal-interthead-communication-0000002299257040
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Your Own Engine > Core Game Module Adaptation"
updated: "2026-11-17 12:20:06"
---
# Thread Model and Inter-Thread Communication

Inter-thread communication refers to the data exchange behavior between concurrent threads. ArkTS is compatible with TS and JS. Similar to all other JS engines, ArkTS provides concurrency capabilities based on the Actor memory isolation concurrency model.

For different data objects, the communication behavior between ArkTS threads is different. For example, for common JS, ArrayBuffer, and SharedArrayBuffer objects, the cross-thread behavior is different, including serialization and deserialization copy, data transfer, and data sharing.

Take a JS object as an example. The communication between concurrent tasks uses the standard Structure Clone algorithm (serialization and deserialization). The JS object is serialized into engine-independent data (such as a string or memory block). In another concurrent instance, the data is deserialized and restored to a new object with the same content as the original JS object. Therefore, deep copy is usually required, resulting in low efficiency. In addition to standard JS serialization and deserialization capabilities, the transfer of native JS objects and the sharing of [Sendable objects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable) are also supported.

Currently, ArkTS provides two concurrency capabilities for inter-thread communication: TaskPool and Worker.

- Worker is the standard API for cross-thread communication in the Actor model. Its usage patterns are similar to those of Web Worker or Node.js Worker.
- TaskPool provides a more powerful and user-friendly API for concurrent programming. The behavior of object passing across concurrent instances in TaskPool is consistent with that of Worker, utilizing the standard Structured Clone algorithm. The time required for concurrent communication increases with the size of the objects involved.

Based on the TaskPool and Worker concurrency APIs provided by ArkTS, inter-thread communication capability is supported, catering to various [inter-thread communication scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/interthread-communication-guide). The scenarios include independent time-consuming tasks, multiple time-consuming tasks, communication between TaskPool threads and host threads, asynchronous communication between Worker threads and host threads, and synchronous calling of host thread APIs by Worker threads. In addition, based on the mechanism provided by [Node-API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-introduction), C++ threads can call ArkTS APIs across threads. For more information, please refer to [Thread Model and Inter-Thread Communication](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/interthread-communication) and [Implementing Communication Between Native Child Threads and the UI Main Thread](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native_subthread-to-uimain). For FAQs, please refer to [ArkTS Thread Model and Concurrency](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-threading-model) and [Function Flow Runtime](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-function-flow-runtime).
