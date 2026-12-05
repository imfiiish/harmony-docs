---
title: "OH_NativeBuffer_Planes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-planes
fileName: capi-oh-nativebuffer-oh-nativebuffer-planes
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Structs"
updated: "2026-12-02 11:53:42"
---
# OH_NativeBuffer_Planes

```
typedef struct {...} OH_NativeBuffer_Planes
```

#### Overview

This struct describes the plane information of images in an **OH_NativeBuffer** instance.

**Since**: 12

**Related module**: [OH_NativeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativebuffer)

**Header file**: [native_buffer.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-buffer-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t planeCount | Number of planes. |
| [OH_NativeBuffer_Plane](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativebuffer-oh-nativebuffer-plane) planes[4] | Array holding the plane information of each image. |
