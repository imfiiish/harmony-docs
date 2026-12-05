---
title: "HiDebug_StackFrame"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-stackframe
fileName: capi-hidebug-hidebug-stackframe
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:41"
---
# HiDebug_StackFrame

```
typedef struct HiDebug_StackFrame {...} HiDebug_StackFrame
```

#### Overview

Defines the stack frame content. This structure is used to represent stack frame information during debugging, and supports obtaining the type of the current stack and the corresponding js stack frame or Native stack frame content, helping developers locate issues and perform debugging analysis.

**Since**: 20

**Related module**: [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug)

**Header file**: [hidebug_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [HiDebug_StackFrameType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h#hidebug_stackframetype) type | Type of the current stack. |
| struct [HiDebug_JsStackFrame](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-jsstackframe) js | JS stack frame content defined by [HiDebug_JsStackFrame](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-jsstackframe). |
| struct [HiDebug_NativeStackFrame](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-nativestackframe) native | Native stack frame content defined by [HiDebug_NativeStackFrame](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-hidebug-nativestackframe). |
