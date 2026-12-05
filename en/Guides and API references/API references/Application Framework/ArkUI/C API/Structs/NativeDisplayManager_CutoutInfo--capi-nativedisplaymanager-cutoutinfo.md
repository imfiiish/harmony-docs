---
title: "NativeDisplayManager_CutoutInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaymanager-cutoutinfo
fileName: capi-nativedisplaymanager-cutoutinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# NativeDisplayManager_CutoutInfo

```
typedef struct {...} NativeDisplayManager_CutoutInfo
```

#### Overview

Describes the unusable area of a display, including a punch hole, a notch, and the curved area of a waterfall display.

**Since**: 12

**Related module**: [OH_DisplayManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-displaymanager)

**Header file**: [oh_display_info.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-display-info-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t boundingRectsLength | Number of the unusable areas on a display, including a punch hole and a notch. |
| [NativeDisplayManager_Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaymanager-rect)* boundingRects | Bounding rectangles of the unusable areas on a display, including a punch hole and a notch. |
| [NativeDisplayManager_WaterfallDisplayAreaRects](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativedisplaymanager-waterfalldisplayarearects) waterfallDisplayAreaRects | Curved area on a waterfall display. |
