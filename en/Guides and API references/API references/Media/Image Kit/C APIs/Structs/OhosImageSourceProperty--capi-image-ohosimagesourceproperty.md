---
title: "OhosImageSourceProperty"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceproperty
fileName: capi-image-ohosimagesourceproperty
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# OhosImageSourceProperty

```
struct OhosImageSourceProperty {...}
```

#### Overview

The struct describes the property string (in key-value format) of an image source. It is used in [OH_ImageSource_GetImageProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_modifyimageproperty).

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_source_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char* value = nullptr | Pointer to the starting address of the property string. |
| size_t size = 0 | Size of the property string. |
