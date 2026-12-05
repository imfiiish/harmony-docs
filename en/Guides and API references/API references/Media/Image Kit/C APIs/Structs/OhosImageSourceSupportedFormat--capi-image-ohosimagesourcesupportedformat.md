---
title: "OhosImageSourceSupportedFormat"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformat
fileName: capi-image-ohosimagesourcesupportedformat
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# OhosImageSourceSupportedFormat

```
struct OhosImageSourceSupportedFormat {...}
```

#### Overview

The struct describes the format string supported by an image source. It is used in [OhosImageSourceSupportedFormatList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformatlist) and [OH_ImageSource_GetSupportedFormats](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_getsupportedformats).

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_source_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char* format = nullptr | Pointer to the starting address of the format string. |
| size_t size = 0 | Size of the format string. |
