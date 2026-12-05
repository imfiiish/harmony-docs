---
title: "TransientTask_DelaySuspendInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-transienttask-transienttask-delaysuspendinfo
fileName: capi-transienttask-transienttask-delaysuspendinfo
lang: en
section: "Guides and API references > API references > Application Framework > Background Tasks Kit > C APIs > Structs"
updated: "2026-12-02 11:56:21"
---
# TransientTask_DelaySuspendInfo

```
typedef struct TransientTask_DelaySuspendInfo {...} TransientTask_DelaySuspendInfo
```

#### Overview

A struct that describes the returned information about a transient task. The struct returns the ID and remaining time of the transient task.

**Since**: 13

**Related module**: [TransientTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-transienttask)

**Header file**: [transient_task_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-transient-task-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t requestId | Request ID of a transient task. |
| int32_t actualDelayTime | Remaining time, in ms. |
