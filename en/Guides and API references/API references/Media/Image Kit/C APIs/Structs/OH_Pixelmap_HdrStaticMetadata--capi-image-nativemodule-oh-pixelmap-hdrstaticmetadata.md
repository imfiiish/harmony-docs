---
title: "OH_Pixelmap_HdrStaticMetadata"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmap-hdrstaticmetadata
fileName: capi-image-nativemodule-oh-pixelmap-hdrstaticmetadata
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:15"
---
# OH_Pixelmap_HdrStaticMetadata

```
typedef struct OH_Pixelmap_HdrStaticMetadata {...} OH_Pixelmap_HdrStaticMetadata
```

#### Overview

This struct represents the static metadata value corresponding to the HDR_STATIC_METADATA key, used to describe the capabilities of the HDR display device and content brightness characteristics (such as primary color coordinates, white point coordinates, maximum/minimum luminance, and maximum content light level). It is used as a member of [OH_Pixelmap_HdrMetadataValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmap-hdrmetadatavalue) when calling [OH_PixelmapNative_SetMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_setmetadata) and [OH_PixelmapNative_GetMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_getmetadata).

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [pixelmap_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float displayPrimariesX[3] | Normalized X coordinates of the display device's three primary colors. The array length is 3, stored in R, G, B order. The unit is 0.00002. The value range is [0.0, 0.99998]. |
| float displayPrimariesY[3] | Normalized Y coordinates of the display device's three primary colors. The array length is 3, stored in R, G, B order. The unit is 0.00002. The value range is [0.0, 0.99998]. |
| float whitePointX | Normalized X coordinate of the white point. The unit is 0.00002. The value range is [0.0, 0.99998]. |
| float whitePointY | Normalized Y coordinate of the white point. The unit is 0.00002. The value range is [0.0, 0.99998]. |
| float maxLuminance | Maximum luminance of the primary monitor. The unit is 1, and the value range is [0, 65535]. The unit is nits. |
| float minLuminance | Minimum luminance of the primary monitor. The unit is 0.0001. The value range is [0, 6.5535]. The unit is nits. |
| float maxContentLightLevel | Maximum luminance of the displayed content. The unit is 1, and the value range is [0, 65535]. The unit is nits. |
| float maxFrameAverageLightLevel | Maximum average luminance of the displayed content. The unit is 1, and the value range is [0, 65535]. The unit is nits. |
