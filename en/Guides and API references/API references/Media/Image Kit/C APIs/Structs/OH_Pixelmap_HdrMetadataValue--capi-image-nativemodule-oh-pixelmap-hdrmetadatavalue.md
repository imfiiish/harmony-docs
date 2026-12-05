---
title: "OH_Pixelmap_HdrMetadataValue"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmap-hdrmetadatavalue
fileName: capi-image-nativemodule-oh-pixelmap-hdrmetadatavalue
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:25"
---
# OH_Pixelmap_HdrMetadataValue

```
typedef struct OH_Pixelmap_HdrMetadataValue {...} OH_Pixelmap_HdrMetadataValue
```

#### Overview

This struct defines the HDR metadata value used by the PixelMap, which corresponds to OH_Pixelmap_HdrMetadataKey. When a key in [OH_Pixelmap_HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmap_hdrmetadatakey) is passed as an input parameter, this struct can be used to set or obtain the metadata value of the corresponding type. This struct is used in the [OH_PixelmapNative_SetMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_setmetadata) and [OH_PixelmapNative_GetMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_getmetadata) APIs, and is applicable to scenarios where HDR image metadata management and rendering processing are required, helping apps correctly set and obtain HDR metadata to achieve the high dynamic range display effect of HDR images.

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [pixelmap_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_Pixelmap_HdrMetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmap_hdrmetadatatype) type | HDR metadata value type corresponding to the HDR_METADATA_TYPE key in [OH_Pixelmap_HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmap_hdrmetadatakey), used to represent the type of HDR metadata. Different values correspond to different types of HDR metadata. Select an appropriate value based on the actual metadata type of the HDR image and fill in the corresponding metadata member fields. |
| [OH_Pixelmap_HdrStaticMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmap-hdrstaticmetadata) staticMetadata | Metadata value type corresponding to the HDR_STATIC_METADATA key in [OH_Pixelmap_HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmap_hdrmetadatakey), used to store HDR static metadata. |
| [OH_Pixelmap_HdrDynamicMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmap-hdrdynamicmetadata) dynamicMetadata | Metadata value type corresponding to the HDR_DYNAMIC_METADATA key in [OH_Pixelmap_HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmap_hdrmetadatakey), used to store HDR dynamic metadata. The format follows relevant HDR dynamic metadata standards. |
| [OH_Pixelmap_HdrGainmapMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmap-hdrgainmapmetadata) gainmapMetadata | Metadata value type corresponding to the HDR_GAINMAP_METADATA key in [OH_Pixelmap_HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmap_hdrmetadatakey), used to store HDR gain map metadata. For details, see ISO 21496-1. |
