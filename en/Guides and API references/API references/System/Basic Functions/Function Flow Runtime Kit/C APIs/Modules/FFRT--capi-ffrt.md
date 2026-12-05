---
title: "FFRT"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt
fileName: capi-ffrt
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Modules"
updated: "2026-12-02 12:02:17"
---
# FFRT

#### Overview

Provides the Function Flow Runtime (FFRT) C interface. FFRT is a task-based concurrent runtime library that automatically schedules tasks based on task dependencies, freeing developers from manual thread management.

**Since**: 10

#### Files

| Name | Description |
| --- | --- |
| [condition_variable.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-condition-variable-h) | Declares the condition variable APIs in C. |
| [fiber.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-fiber-h) | Declares the C APIs of fibers. A fiber is a lightweight user-mode thread used to implement efficient task scheduling and context switching in user space. |
| [loop.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-loop-h) | Declares the C APIs of the event loop. |
| [mutex.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mutex-h) | Declares the C APIs of mutex, which are used to provide mutually exclusive access between concurrent tasks and protect shared resources from race conditions. |
| [queue.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-queue-h) | Declares the queue APIs in C. |
| [shared_mutex.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-shared-mutex-h) | Declares the C APIs of the read-write lock (rwlock). |
| [sleep.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-sleep-h) | Declares the C APIs of [ffrt_usleep](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-sleep-h#ffrt_usleep) and [ffrt_yield](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-sleep-h#ffrt_yield). |
| [task.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-task-h) | Declares the C APIs of FFRT tasks, providing functions such as initialization and destruction of task attributes, setting and obtaining of task QoS, task delay management, priority management of concurrent queue tasks, task stack size management, task submission and scheduled execution, task handle reference count management, and task waiting. |
| [timer.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-timer-h) | Declares the C APIs of timers. This module provides timer capabilities based on QoS levels, supports executing a callback after a specified timeout, and can be used in scenarios such as delayed task scheduling. |
| [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h) | Declares the common types. |
