---
title: "OH_ImageBufferData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-imagebufferdata
fileName: capi-image-nativemodule-oh-imagebufferdata
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:36"
---
# OH_ImageBufferData

```
typedef struct {...} OH_ImageBufferData
```

#### Overview

**OH_ImageBufferData** is an image data struct encapsulated at the native layer. To obtain an **OH_ImageBufferData** object, use the [OH_ImageNative_GetBufferData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-native-h#oh_imagenative_getbufferdata) function.

The struct stores a shallow copy of the original image data. After the original data is released, do not perform any read or write operations on the pointers in this struct; otherwise, undefined behavior may occur.

**Since**: 23

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-native-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t *rowStride | Array of row strides of image color components, in pixels. |
| int32_t *pixelStride | Array of pixel pitches of image color components, in pixels. |
| int32_t numStride | Array length. |
| size_t bufferSize | Buffer size, in bytes. |
| OH_NativeBuffer *nativeBuffer | Pointer to the **OH_NativeBuffer** object of the image. |
