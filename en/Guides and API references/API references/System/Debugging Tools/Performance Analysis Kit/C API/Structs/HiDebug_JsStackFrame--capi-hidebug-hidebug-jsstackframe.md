---
title: "HiDebug_JsStackFrame"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-jsstackframe
fileName: capi-hidebug-hidebug-jsstackframe
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# HiDebug_JsStackFrame

```
typedef struct HiDebug_JsStackFrame {...} HiDebug_JsStackFrame
```

#### Overview

Defines the js stack frame content. It is used to record frame information of the js call stack in performance analysis and debugging scenarios, including key information such as code location, function name, and mapping region.

**Since**: 20

**Related module**: [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug)

**Header file**: [hidebug_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t relativePc | Relative PC address, which is the offset of the current PC relative to the start address of its mapping area (such as an executable file or shared library). |
| int32_t line | Line number of the code corresponding to the current stack frame in the file. |
| int32_t column | Column number of the code corresponding to the current stack frame in the specified line. |
| const char* mapName | Name of the mapping area to which the current stack frame belongs. |
| const char* functionName | Name of the function corresponding to the current stack frame. |
| const char* url | URL of the code file corresponding to the current stack frame. It can be used to find the corresponding code file in the local path or on the remote server. |
| const char* packageName | Name of the package to which the code corresponding to the current stack frame belongs. |
