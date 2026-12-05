---
title: "TransientTask_TransientTaskInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-transienttask-transienttask-transienttaskinfo
fileName: capi-transienttask-transienttask-transienttaskinfo
lang: en
section: "Guides and API references > API references > Application Framework > Background Tasks Kit > C APIs > Structs"
updated: "2026-12-02 11:56:34"
---
# TransientTask_TransientTaskInfo

```
typedef struct TransientTask_TransientTaskInfo {...} TransientTask_TransientTaskInfo
```

#### Overview

A struct that describes all transient task information. The struct returns all transient task information, including the remaining quota of the current day.

**Since**: 20

**Related module**: [TransientTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-transienttask)

**Header file**: [transient_task_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-transient-task-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t remainingQuota | Remaining quota of the current day, in ms. |
| [TransientTask_DelaySuspendInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-transienttask-transienttask-delaysuspendinfo) transientTasks[[TRANSIENT_TASK_MAX_NUM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-transient-task-type-h#macros)] | All requested transient task information, including the task request ID and remaining time, in ms. |
