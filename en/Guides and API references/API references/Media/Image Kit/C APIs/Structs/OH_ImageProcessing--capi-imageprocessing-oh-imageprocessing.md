---
title: "OH_ImageProcessing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageprocessing-oh-imageprocessing
fileName: capi-imageprocessing-oh-imageprocessing
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Structs"
updated: "2026-12-02 11:54:46"
---
# OH_ImageProcessing

```
typedef struct OH_ImageProcessing OH_ImageProcessing
```

#### Overview

The OH_ImageProcessing struct provides its declaration.

This struct defines an **OH_ImageProcessing** pointer initialized to null, and calls [OH_ImageProcessing_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-h#oh_imageprocessing_create) to create an image processing instance. Before calling this API, ensure that the pointer passed in is null. Users can create multiple image processing instances based on different image processing types.

**Since**: 13

**Related module**: [ImageProcessing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageprocessing)

**Header file**: [image_processing_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-processing-types-h)
