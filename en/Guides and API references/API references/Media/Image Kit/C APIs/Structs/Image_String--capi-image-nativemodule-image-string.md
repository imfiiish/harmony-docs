---
title: "Image_String"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-string
fileName: capi-image-nativemodule-image-string
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:33"
---
# Image_String

```
struct Image_String {...}
typedef struct Image_String Image_MimeType
typedef struct Image_String Image_String
```

#### Overview

String struct used to describe the address and length of string data. Image_MimeType is an alias of Image_String, used to represent MIME types.

When this struct is used as an input parameter, the caller is responsible for ensuring that data and size are valid. When it is used as an output parameter, the allocation and release of data are subject to the specific API description.

**Since**: 12

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *data = nullptr | Pointer to the starting address of the string data. |
| size_t size = 0 | Length of the string data. |
