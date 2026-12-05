---
title: "Types"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-t
fileName: arkts-apis-image-t
lang: en
section: "Guides and API references > API references > Media > Image Kit > ArkTS APIs > @ohos.multimedia.image (Image Processing)"
updated: "2026-12-02 11:54:40"
---
# Types

This module defines type aliases related to image processing, primarily including value types for PixelMap HDR metadata. These aliases are used in conjunction with the HdrMetadataKey keys to standardize the expression and transmission of metadata in HDR image processing.

The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### HdrMetadataValue12+

type HdrMetadataValue = HdrMetadataType | HdrStaticMetadata | ArrayBuffer | HdrGainmapMetadata

HDR metadata value type used by a PixelMap, which corresponds to the [HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#hdrmetadatakey12) key.

**System capability**: SystemCapability.Multimedia.Image.Core

| Type | Description |
| --- | --- |
| [HdrMetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#hdrmetadatatype12) | Metadata value type corresponding to the HDR_METADATA_TYPE key in [HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#hdrmetadatakey12), used to represent the type of HDR metadata. Different values correspond to different types of HDR metadata. The appropriate value must be selected based on the actual metadata type of the HDR image, and the corresponding metadata member fields must be populated. |
| [HdrStaticMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#hdrstaticmetadata12) | Metadata value type corresponding to the HDR_STATIC_METADATA key in [HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#hdrmetadatakey12), used to store HDR static metadata. |
| ArrayBuffer | Metadata value type corresponding to the HDR_DYNAMIC_METADATA key in [HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#hdrmetadatakey12), used to store HDR dynamic metadata. The format follows relevant HDR dynamic metadata standards. |
| [HdrGainmapMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#hdrgainmapmetadata12) | Metadata value type corresponding to the HDR_GAINMAP_METADATA key in [HdrMetadataKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#hdrmetadatakey12), used to store HDR gain map metadata. For details, see ISO 21496-1. |
