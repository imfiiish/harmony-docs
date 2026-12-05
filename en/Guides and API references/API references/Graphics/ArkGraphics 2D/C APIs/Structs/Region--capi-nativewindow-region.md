---
title: "Region"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow-region
fileName: capi-nativewindow-region
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:47"
---
# Region

```
typedef struct Region {...} Region
```

#### Overview

The **Region** struct describes the rectangle (dirty region) where the content is to be updated in the local **OHNativeWindow**.

**Since**: 8

**Related module**: [NativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow)

**Header file**: [external_window.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-external-window-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow-rect)* rects | If **rects** is a null pointer, the buffer size is the same as the size of the dirty region by default. |
| int32_t rectNumber | If **rectNumber** is **0**, the buffer size is the same as the size of the dirty region by default. |
