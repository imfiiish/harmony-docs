---
title: "HiDebug_ThreadCpuUsage"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-threadcpuusage
fileName: capi-hidebug-hidebug-threadcpuusage
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:40"
---
# HiDebug_ThreadCpuUsage

```
typedef struct HiDebug_ThreadCpuUsage {...} HiDebug_ThreadCpuUsage
```

#### Overview

Defines the struct for the CPU usage of all threads of the current process.

When to use:

Application performance monitoring: Obtain thread CPU usage to monitor the running status and performance bottlenecks of an application.

Thread performance optimization: Analyze the CPU usage of each thread to optimize thread scheduling and resource allocation.

System debugging: Track thread CPU usage during debugging to locate performance issues.

**Since**: 12

**Related module**: [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug)

**Header file**: [hidebug_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t threadId | Thread ID. |
| double cpuUsage | Thread CPU usage, in percentage. |
| struct [HiDebug_ThreadCpuUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-threadcpuusage) *next | Pointer to the CPU usage of the next thread. |
