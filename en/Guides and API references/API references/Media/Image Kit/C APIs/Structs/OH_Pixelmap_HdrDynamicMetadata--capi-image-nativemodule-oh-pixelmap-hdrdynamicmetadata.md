---
title: "OH_Pixelmap_HdrDynamicMetadata"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmap-hdrdynamicmetadata
fileName: capi-image-nativemodule-oh-pixelmap-hdrdynamicmetadata
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:20"
---
# OH_Pixelmap_HdrDynamicMetadata

```
typedef struct OH_Pixelmap_HdrDynamicMetadata {...} OH_Pixelmap_HdrDynamicMetadata
```

#### Overview

This struct represents the dynamic metadata value corresponding to the HDR_DYNAMIC_METADATA keyword, used to store the dynamic metadata of an HDR image. HDR dynamic metadata can be used to dynamically adjust the display parameters of an HDR image during the display process, so as to adapt to the capabilities of different display devices and achieve more accurate HDR display effects. It is used as a member of [OH_Pixelmap_HdrMetadataValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmap-hdrmetadatavalue) when calling [OH_PixelmapNative_SetMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_setmetadata) and [OH_PixelmapNative_GetMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_getmetadata).

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [pixelmap_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t *data | Pointer to the dynamic metadata value, pointing to the binary data buffer that stores the dynamic metadata. The buffer length is specified by the **length** member. |
| uint32_t length | Length of the dynamic metadata value, in bytes. The value must be consistent with the actual length of the data buffer pointed to by **data**. |
