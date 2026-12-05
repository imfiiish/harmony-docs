---
title: "OhosImageSourceSupportedFormatList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformatlist
fileName: capi-image-ohosimagesourcesupportedformatlist
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# OhosImageSourceSupportedFormatList

```
struct OhosImageSourceSupportedFormatList {...}
```

#### Overview

The struct defines the format string list supported by an image source. It is obtained by calling [OH_ImageSource_GetSupportedFormats](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_getsupportedformats).

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_source_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| struct [OhosImageSourceSupportedFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformat)** supportedFormatList = nullptr | Double pointer to the starting address of the format string list. |
| size_t size = 0 | Size of the format string list. |
