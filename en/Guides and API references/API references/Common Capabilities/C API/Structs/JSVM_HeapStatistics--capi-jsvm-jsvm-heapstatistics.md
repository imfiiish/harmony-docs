---
title: "JSVM_HeapStatistics"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-jsvm-heapstatistics
fileName: capi-jsvm-jsvm-heapstatistics
lang: en
section: "Guides and API references > API references > Common Capabilities > C API > Structs"
updated: "2026-12-02 11:53:37"
---
# JSVM_HeapStatistics

```
typedef struct {...} JSVM_HeapStatistics
```

#### Overview

Stores statistics about JavaScript heap memory usage.

**Use scenario**: Performance monitoring: monitors the heap memory usage of an app in real time to evaluate its memory footprint. Memory optimization: analyzes heap memory data to identify memory usage bottlenecks and optimize memory configuration. Memory leak detection: uses fields such as **numberOfNativeContexts** to help identify potential memory leaks.

**Problem solved**: Helps developers understand the memory usage of an app, provides data support for performance optimization and memory management, and supports the troubleshooting and analysis of memory issues.

**Benefit**: Improves the memory usage efficiency of an app, reduces the cost of troubleshooting memory-related issues, and enhances the overall performance and stability of the app.

**System capability:** SystemCapability.ArkCompiler.JSVM

**Since**: 12

**Related module**: [JSVM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm)

**Header file**: [jsvm_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| size_t totalHeapSize | Total heap size, in KB. |
| size_t totalHeapSizeExecutable | Total size of the executable heap, in KB. |
| size_t totalPhysicalSize | Total physical memory size, in KB. |
| size_t totalAvailableSize | Total available memory size, in KB. |
| size_t usedHeapSize | Used heap size, in KB. |
| size_t heapSizeLimit | Heap size limit, in KB. |
| size_t mallocedMemory | Allocated memory size, in KB. |
| size_t externalMemory | External memory size, in KB. |
| size_t peakMallocedMemory | Maximum size of the memory that can be allocated, in KB. |
| size_t numberOfNativeContexts | Number of active native contexts. If the value keeps increasing, memory leaks may occur. |
| size_t numberOfDetachedContexts | Number of detached contexts. |
| size_t totalGlobalHandlesSize | Total size of global handles, in KB. |
| size_t usedGlobalHandlesSize | Size of the used global handles, in KB. |
