---
title: "WhitePointArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativecolorspacemanager-whitepointarray
fileName: capi-nativecolorspacemanager-whitepointarray
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:43"
---
# WhitePointArray

```
typedef struct {...} WhitePointArray
```

#### Overview

Provides a white point array structure. The white point is the coordinate that represents white in the current color space.

**Since**: 13

**Related module**: [NativeColorSpaceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativecolorspacemanager)

**Header file**: [native_color_space_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-color-space-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float arr[2] | White point coordinate array. arr[0] indicates the x-coordinate, and arr[1] indicates the y-coordinate. They are used to accurately define the white reference point in the color space, which affects the display effect and color accuracy of the color space. |
