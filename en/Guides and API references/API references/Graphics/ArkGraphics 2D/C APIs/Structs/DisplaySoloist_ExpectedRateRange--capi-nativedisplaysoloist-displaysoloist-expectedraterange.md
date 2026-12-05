---
title: "DisplaySoloist_ExpectedRateRange"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist-displaysoloist-expectedraterange
fileName: capi-nativedisplaysoloist-displaysoloist-expectedraterange
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:43"
---
# DisplaySoloist_ExpectedRateRange

```
typedef struct {...} DisplaySoloist_ExpectedRateRange
```

#### Overview

Defines the expected frame rate range struct, which is used to set the expected frame rate range of DisplaySoloist (variable frame rate drawing on an independent thread). The set expected frame rate range serves as a reference for system scheduling, and the system tries to adjust the drawing frame rate within this range.

**Since**: 12

**Related module**: [NativeDisplaySoloist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaysoloist)

**Header file**: [native_display_soloist.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-display-soloist-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t min | Expected minimum frame rate, in frames per second (fps), with a value range of [0, the maximum refresh rate supported by the device]. |
| int32_t max | Expected maximum frame rate, in frames per second (fps), with a value range of [min, the maximum refresh rate supported by the device]. |
| int32_t expected | Expected target frame rate, in frames per second (fps), with a value range of [min, max]. |
