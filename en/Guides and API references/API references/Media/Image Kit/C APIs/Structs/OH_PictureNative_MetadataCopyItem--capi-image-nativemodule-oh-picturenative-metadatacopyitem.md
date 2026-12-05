---
title: "OH_PictureNative_MetadataCopyItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative-metadatacopyitem
fileName: capi-image-nativemodule-oh-picturenative-metadatacopyitem
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# OH_PictureNative_MetadataCopyItem

```
typedef struct OH_PictureNative_MetadataCopyItem {...} OH_PictureNative_MetadataCopyItem
```

#### Overview

This struct is used to specify metadata copy rules when creating a deep copy of a PictureNative object. It describes how to copy metadata from one type to another.

**Since:** 26.0.0

**Related module:** [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**File to include:** [picture_native.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-picture-native-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Image_MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_metadatatype) srcType | Source metadata type, which specifies the metadata type to copy from the source image. **Since:** 26.0.0 |
| [Image_MetadataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h#image_metadatatype) dstType | Destination metadata type, which specifies the metadata type to store in the destination image. **Since:** 26.0.0 |
