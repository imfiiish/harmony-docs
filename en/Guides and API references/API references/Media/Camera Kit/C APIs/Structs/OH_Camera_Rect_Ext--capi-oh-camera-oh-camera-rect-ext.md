---
title: "OH_Camera_Rect_Ext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-oh-camera-rect-ext
fileName: capi-oh-camera-oh-camera-rect-ext
lang: en
section: "Guides and API references > API references > Media > Camera Kit > C APIs > Structs"
updated: "2026-12-02 11:54:32"
---
# OH_Camera_Rect_Ext

```
typedef struct OH_Camera_Rect_Ext {...} OH_Camera_Rect_Ext
```

#### Overview

Describes the rectangle.

The detection point must be in the coordinate system (0-1), where the top-left corner is (0, 0) and the bottom-right corner is (1, 1).

The coordinate system is based on the horizontal device direction with the device's charging port on the right.

If the layout of the preview screen of an application is based on the vertical direction with the charging port on the lower side, the layout width and height are {w, h}, and the returned point is {x, y}, then the coordinate point after conversion is (1-y, x).

**Since:** 26.0.0

**Related module:** [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Header file:** [camera.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| double topLeftX | X coordinate of the top-left corner of the rectangle, in the range of [0, 1]. **Since:** 26.0.0 |
| double topLeftY | Y coordinate of the top-left corner of the rectangle, in the range of [0, 1]. **Since:** 26.0.0 |
| double width | Width of the rectangle, in the range of [0, 1]. **Since:** 26.0.0 |
| double height | Height of the rectangle, in the range of [0, 1]. **Since:** 26.0.0 |
