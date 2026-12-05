---
title: "OhosImageSourceUpdateData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceupdatedata
fileName: capi-image-ohosimagesourceupdatedata
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# OhosImageSourceUpdateData

```
struct OhosImageSourceUpdateData {...}
```

#### Overview

The struct describes the update data option of the image source. It is obtained by calling [OH_ImageSource_UpdateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_updatedata).

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_source_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t* buffer = nullptr | Pointer to the buffer for storing the update data. |
| size_t bufferSize = 0 | Size of the buffer. |
| uint32_t offset = 0 | Offset of the update data in the buffer. |
| uint32_t updateLength = 0 | Length of the update data in the buffer. |
| int8_t isCompleted = 0 | Whether the image source data update is completed. |
