---
title: "TransientTask_DelaySuspendInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-transienttask-transienttask-delaysuspendinfo
fileName: capi-transienttask-transienttask-delaysuspendinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Background Tasks Kit（后台任务开发服务） > C API > 结构体"
updated: "2026-11-30 07:18:51"
---
# TransientTask_DelaySuspendInfo

```
typedef struct TransientTask_DelaySuspendInfo {...} TransientTask_DelaySuspendInfo
```

#### 概述

定义短时任务返回信息结构体。用于返回当前短时任务的任务ID和剩余时间。

**起始版本：** 13

**相关模块：** [TransientTask](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-transienttask)

**所在头文件：** [transient_task_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-transient-task-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t requestId | 短时任务请求ID。 |
| int32_t actualDelayTime | 剩余时间（单位：毫秒）。 |
