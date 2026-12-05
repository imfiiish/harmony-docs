---
title: "ffrt_function_header_t"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt-ffrt-function-header-t
fileName: capi-ffrt-ffrt-function-header-t
lang: en
section: "Guides and API references > API references > System > Basic Functions > Function Flow Runtime Kit > C APIs > Structs"
updated: "2026-12-02 12:02:17"
---
# ffrt_function_header_t

```
typedef struct {...} ffrt_function_header_t
```

#### Overview

Describes a task execution body, which is used to define the execution and destruction callbacks of a task. The **exec** callback is invoked when the task is scheduled, and the **destroy** callback is invoked after the task is completed to release task-related resources. Together, they manage the complete lifecycle of an FFRT task.

**Since**: 10

**Related module**: [FFRT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ffrt)

**Header file**: [type_def.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [ffrt_function_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h#ffrt_function_t) exec | Function for executing the task. It is called by the framework when the task is scheduled. |
| [ffrt_function_t](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-type-def-h#ffrt_function_t) destroy | Function for destroying the task. It is called by the framework to release resources after the task is executed. |
| uint64_t reserve[2] | Reserved field. Set it to **0**. |
