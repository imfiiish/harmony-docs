---
title: "ImageProcessing_ColorSpaceInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageprocessing-imageprocessing-colorspaceinfo
fileName: capi-imageprocessing-imageprocessing-colorspaceinfo
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# ImageProcessing_ColorSpaceInfo

```
typedef struct ImageProcessing_ColorSpaceInfo {...} ImageProcessing_ColorSpaceInfo
```

#### Overview

The struct describes the color space information, which is used in Color Space Conversion (CSC) capability query.

**See also**

[OH_ImageProcessing_IsColorSpaceConversionSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_iscolorspaceconversionsupported), [OH_ImageProcessing_IsCompositionSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_iscompositionsupported), [OH_ImageProcessing_IsDecompositionSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_isdecompositionsupported)

**Since**: 13

**Related module**: [ImageProcessing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageprocessing)

**Header file**: [image_processing_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-types-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t metadataType | Metadata type. For details, see [OH_Pixelmap_HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmap_hdrmetadatakey). |
| int32_t colorSpace | Color space. For details, see [ColorSpaceName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-color-space-manager-h#colorspacename). |
| int32_t pixelFormat | Pixel format. For details, see [PIXEL_FORMAT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#pixel_format). |
