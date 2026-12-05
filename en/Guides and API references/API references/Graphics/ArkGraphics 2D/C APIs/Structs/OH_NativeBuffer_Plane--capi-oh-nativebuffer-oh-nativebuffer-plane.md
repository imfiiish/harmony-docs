---
title: "OH_NativeBuffer_Plane"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-plane
fileName: capi-oh-nativebuffer-oh-nativebuffer-plane
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:42"
---
# OH_NativeBuffer_Plane

```
typedef struct {...} OH_NativeBuffer_Plane
```

#### Overview

This struct describes the plane information of an image.

**Since**: 12

**Related module**: [OH_NativeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativebuffer)

**Header file**: [native_buffer.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-buffer-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t offset | Offset of the image plane, in bytes. |
| uint32_t rowStride | Distance from the first value in an image row to the first value in the next row, in bytes. |
| uint32_t columnStride | Distance from the first value in an image column to the first value in the next column, in bytes. |
