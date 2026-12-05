---
title: "OH_HiDebug_ProfilingResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-oh-hidebug-profilingresult
fileName: capi-hidebug-oh-hidebug-profilingresult
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Structs"
updated: "2026-12-02 12:02:42"
---
# OH_HiDebug_ProfilingResult

```
typedef struct OH_HiDebug_ProfilingResult {...} OH_HiDebug_ProfilingResult
```

#### Overview

Defines a struct for encapsulating the result of a single resource collection.

**Since**: 24

**Related module**: [HiDebug](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug)

**Header file**: [hidebug_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_HiDebug_ResourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-type-h#oh_hidebug_resourcetype) resourceType | Resource collection type **Since**: 24 |
| const char* filePath | Pointer to the file path of the resource collection result. If the collection fails, the value is empty. **Since**: 24 |
