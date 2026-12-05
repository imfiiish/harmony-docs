---
title: "NativeDisplayManager_DisplayColorSpace"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaymanager-displaycolorspace
fileName: capi-nativedisplaymanager-displaycolorspace
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# NativeDisplayManager_DisplayColorSpace

```
typedef struct {...} NativeDisplayManager_DisplayColorSpace
```

#### Overview

Describes the color spaces supported by a display.

**Since**: 14

**Related module**: [OH_DisplayManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-displaymanager)

**Header file**: [oh_display_info.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t colorSpaceLength | Number of the color spaces supported by a display. |
| uint32_t* colorSpaces | Pointer to the color space array supported by a display. |
