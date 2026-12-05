---
title: "HiCollie_SetTimerParam"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-hicollie-settimerparam
fileName: capi-hicollie-hicollie-settimerparam
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:40"
---
# HiCollie_SetTimerParam

```
typedef struct HiCollie_SetTimerParam {...} HiCollie_SetTimerParam
```

#### Overview

Defines the input parameters of the **OH_HiCollie_SetTimer** function, which are used to set the name of the timer monitoring task, the task timeout threshold, the timeout callback function, and the execution action flag.

Use case: applicable to scenarios where task execution time needs to be monitored, helping developers monitor and handle task timeout issues.

**Since**: 18

**Related module**: [HiCollie](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie)

**Header file**: [hicollie.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char *name | Timer task name. The task name cannot be empty. |
| unsigned int timeout | Task timeout threshold, in seconds, which must be a positive integer greater than 0. When the task execution time exceeds this threshold, the timeout handling mechanism is triggered. Set it based on the actual service scenario. |
| [OH_HiCollie_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_callback) func | Callback executed when a timeout occurs. |
| void *arg | Parameters of the callback. |
| [HiCollie_Flag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_flag) flag | Action performed when a timeout occurs. For details, see [HiCollie_Flag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_flag). |
