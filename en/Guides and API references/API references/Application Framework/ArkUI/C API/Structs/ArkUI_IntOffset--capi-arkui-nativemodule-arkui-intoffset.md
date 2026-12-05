---
title: "ArkUI_IntOffset"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-intoffset
fileName: capi-arkui-nativemodule-arkui-intoffset
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_IntOffset

```
typedef struct {...} ArkUI_IntOffset
```

#### Overview

Defines an offset, which describes the position of the current component relative to its parent component.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [common_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-common-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t x | Horizontal offset, in px. A positive value means the component moves right, and a negative value means it moves left. |
| int32_t y | Vertical offset, in px. A positive value means the component moves down, and a negative value means it moves up. |
