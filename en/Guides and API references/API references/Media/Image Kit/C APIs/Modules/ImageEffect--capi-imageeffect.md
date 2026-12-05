---
title: "ImageEffect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-imageeffect
fileName: capi-imageeffect
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Modules"
updated: "2026-12-02 11:54:03"
---
# ImageEffect

#### Overview

The module provides the APIs for editing an image.

For details about the development guide and sample, see [Using ImageEffect to Edit Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-effect-guidelines).

**Since**: 12

#### Files

| Name | Description |
| --- | --- |
| [image_effect.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-h) | Declares the APIs related to an image effector. You can use the APIs to add, delete, and query image effect filters. You can connect multiple filters in series to implement complex effect adjustment. The effector supports multiple input types, such as PixelMap, URI, surface, and picture. Different input types are converted into buffer objects in the effector, and effect processing is implemented through the filters. |
| [image_effect_errors.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-errors-h) | Declares the error codes used by the image effector. |
| [image_effect_filter.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-effect-filter-h) | Declares the APIs related to an image effect filter. With these APIs, you can quickly implement basic effect processing or connect multiple filters in series in an image effector to implement complex effect processing. The system provides basic effect processing filters such as brightness and crop filters. |
