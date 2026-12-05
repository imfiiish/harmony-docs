---
title: "OH_NativeXComponent_ExpectedRateRange"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-expectedraterange
fileName: capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-expectedraterange
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# OH_NativeXComponent_ExpectedRateRange

```
typedef struct {...} OH_NativeXComponent_ExpectedRateRange
```

#### Overview

Defines the expected frame rate range.

**Since**: 11

**Related module**: [OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)

**Header file**: [native_interface_xcomponent.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t min | Minimum value of the expected frame rate range. The unit is frame/second. |
| int32_t max | Maximum value of the expected frame rate range. The unit is frame/second. |
| int32_t expected | Expected frame rate. The unit is frame/second. |
