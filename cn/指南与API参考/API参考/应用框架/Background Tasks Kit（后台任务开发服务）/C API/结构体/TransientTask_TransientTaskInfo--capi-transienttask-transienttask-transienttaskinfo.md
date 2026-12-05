---
title: "TransientTask_TransientTaskInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-transienttask-transienttask-transienttaskinfo
fileName: capi-transienttask-transienttask-transienttaskinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Background Tasks Kit（后台任务开发服务） > C API > 结构体"
updated: "2026-11-30 07:19:10"
---
# TransientTask_TransientTaskInfo

```
typedef struct TransientTask_TransientTaskInfo {...} TransientTask_TransientTaskInfo
```

#### 概述

定义所有短时任务信息结构体。用于返回当日剩余总配额和已申请的所有短时任务信息。

**起始版本：** 20

**相关模块：** [TransientTask](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-transienttask)

**所在头文件：** [transient_task_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-transient-task-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t remainingQuota | 当日剩余总配额。单位：毫秒。 |
| [TransientTask_DelaySuspendInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-transienttask-transienttask-delaysuspendinfo) transientTasks[[TRANSIENT_TASK_MAX_NUM](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-transient-task-type-h#宏定义)] | 已申请的所有短时任务信息。包括短时任务请求ID、剩余时间（单位：毫秒）。 |
