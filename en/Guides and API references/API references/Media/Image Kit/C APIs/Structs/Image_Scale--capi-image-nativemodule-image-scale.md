---
title: "Image_Scale"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-image-scale
fileName: capi-image-nativemodule-image-scale
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# Image_Scale

```
typedef struct Image_Scale {...} Image_Scale
```

#### Overview

The struct describes the image scale factor.

**Since**: 22

**Related module**: [Image_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule)

**Header file**: [image_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float x | Scaling factor of the width. The value cannot be 0. A positive value is recommended; otherwise, a flip effect will occur. |
| float y | Scaling factor of the height. The value cannot be 0. A positive value is recommended; otherwise, a flip effect will occur. |
