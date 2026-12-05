---
title: "OH_ImageNative"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-imagenative
fileName: capi-image-nativemodule-oh-imagenative
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:34"
---
# OH_ImageNative

```
typedef struct OH_ImageNative OH_ImageNative
```

#### Overview

The struct describes the alias for an image object at the native layer.

The struct cannot be directly operated. Instead, its fields must be operated by calling functions. The table below describes the content and operation mode of the OH_ImageNative struct.

| Field Type | Field Name | Field Description | Operation Function | Function Description |
| --- | --- | --- | --- | --- |
| Image_Size | imageSize | Image size. | [OH_ImageNative_GetImageSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-native-h#oh_imagenative_getimagesize) | Obtains the image size of an OH_ImageNative object. |
| uint32_t | types | Component type, which is used to describe the image's color component. | [OH_ImageNative_GetComponentTypes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-native-h#oh_imagenative_getcomponenttypes) | Obtains the component types of an OH_ImageNative object. |
| OH_NativeBuffer | nativeBuffer | Component buffer. | [OH_ImageNative_GetByteBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-native-h#oh_imagenative_getbytebuffer) | Obtains the buffer corresponding to a component type in an OH_ImageNative object. |
| size_t | bufferSize | Buffer size. | [OH_ImageNative_GetBufferSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-native-h#oh_imagenative_getbuffersize) | Obtains the size of the buffer corresponding to a component type in an OH_ImageNative object. |
| int32_t | rowStride | Row stride. | [OH_ImageNative_GetRowStride](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-native-h#oh_imagenative_getrowstride) | Obtains the row stride corresponding to a component type in an OH_ImageNative object. |
| int32_t | pixelStride | Pixel stride. | [OH_ImageNative_GetPixelStride](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-native-h#oh_imagenative_getpixelstride) | Obtains the pixel stride corresponding to a component type in an OH_ImageNative object. |

To release an OH_ImageNative object, call [OH_ImageNative_Release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-native-h#oh_imagenative_release).

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-native-h)
