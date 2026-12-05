---
title: "ArkUI_ExpectedFrameRateRange"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-expectedframeraterange
fileName: capi-arkui-nativemodule-arkui-expectedframeraterange
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:58:22"
---
# ArkUI_ExpectedFrameRateRange

```
typedef struct {...} ArkUI_ExpectedFrameRateRange
```

#### Overview

Sets the expected frame rate for an animation. This struct defines the frame rate range through **min**, **max**, and **expected**. The system attempts to meet the expected frame rate as much as possible.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_animate.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-animate-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t min | Expected minimum frame rate, in fps. Rule: The value of **min** must be less than or equal to that of **max**, and must be less than or equal to that of **expected**. That is, **min** ≤ **expected** ≤ **max**. If this condition is not met, the expected frame rate range does not take effect. |
| uint32_t max | Expected maximum frame rate, in fps. Rule: The value of **max** must be greater than or equal to that of **min**, and must be greater than or equal to that of **expected**. That is, **min** ≤ **expected** ≤ **max**. |
| uint32_t expected | Expected optimal frame rate, in fps. Rule: The value of **expected** must be within the range of [**min**, **max**]. |
