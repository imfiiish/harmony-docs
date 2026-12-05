---
title: "HiDebug_NativeStackFrame"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-nativestackframe
fileName: capi-hidebug-hidebug-nativestackframe
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# HiDebug_NativeStackFrame

```
typedef struct HiDebug_NativeStackFrame {...} HiDebug_NativeStackFrame
```

#### Overview

Defines the native stack frame content.

**Since**: 20

**Related module**: [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug)

**Header file**: [hidebug_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t relativePc | Relative PC address, which is the offset of the current PC relative to the start address of its mapping area (such as an executable file or shared library). |
| uint64_t funcOffset | Offset of the function corresponding to the current stack frame in its mapping area (such as an executable file or shared library). |
| const char* mapName | Name of the mapping area to which the current stack frame belongs. |
| const char* functionName | Name of the function corresponding to the current stack frame. |
| const char* buildId | Build ID that uniquely identifies the current mapping area (such as an executable file or shared library). During debugging and symbol parsing, **buildId** ensures that the symbol file version matches the actual binary file version. |
| const char* reserved | Reserved field for future extension. |
