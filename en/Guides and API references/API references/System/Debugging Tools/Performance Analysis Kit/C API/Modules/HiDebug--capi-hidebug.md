---
title: "HiDebug"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug
fileName: capi-hidebug
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Modules"
updated: "2026-12-02 12:02:24"
---
# HiDebug

#### Overview

Provides debugging functions. The functions of this module can be used to obtain CPU usage, memory, heap, and capture trace.

**System capability**: SystemCapability.HiviewDFX.HiProfiler.HiDebug

**Since**: 12

#### Files

| Name | Description |
| --- | --- |
| [hidebug.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-h) | Defines the debugging functions of the HiDebug module, providing capabilities such as CPU usage monitoring, memory information query, trace capture, stack backtracking, performance sampling, memory export listening, and maintenance and debugging information recording, helping developers perform application performance analysis, resource management, and problem diagnosis. |
| [hidebug_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h) | Defines the structs for the system performance analysis and debugging capabilities provided by the HiDebug module, supporting thread CPU usage statistics, system memory information collection, native memory tracking, stack backtracking analysis, and other functions. It is used in scenarios such as performance optimization, problem diagnosis, and resource monitoring, helping developers quickly locate performance bottlenecks, memory leaks, and other issues. The module design follows a unified data structure specification, provides configuration and callback types for functions such as trace capture and resource collection, and supports multi-dimensional performance data collection and analysis. |
