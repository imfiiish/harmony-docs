---
title: "OhosImageSourceDelayTimeList"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcedelaytimelist
fileName: capi-image-ohosimagesourcedelaytimelist
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# OhosImageSourceDelayTimeList

```
struct OhosImageSourceDelayTimeList {...}
```

#### Overview

The struct describes the delay time list of an image source. The delay time list is obtained by calling [OH_ImageSource_GetDelayTime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_getdelaytime).

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

**Header file**: [image_source_mdk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t* delayTimeList | Pointer to the starting address of the image source delay time list. |
| size_t size = 0 | Size of the image source delay time list. |
