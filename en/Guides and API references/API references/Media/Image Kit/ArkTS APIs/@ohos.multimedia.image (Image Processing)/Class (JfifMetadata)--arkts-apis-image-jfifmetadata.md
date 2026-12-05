---
title: "Class (JfifMetadata)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-jfifmetadata
fileName: arkts-apis-image-jfifmetadata
lang: en
section: "Guides and API references > API references > Media > Image Kit > ArkTS APIs > @ohos.multimedia.image (Image Processing)"
updated: "2026-12-02 11:54:31"
---
# Class (JfifMetadata)

JfifMetadata.

JFIF image metadata class, which is used to store image metadata.

**Since**: 26.0.0

#### Modules to Import

```
import { image } from '@kit.ImageKit';
```

#### Properties

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Image.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| densityUnit | number | Yes | Yes | Physical unit of measurement for **Xdensity** (horizontal pixel density) and **Ydensity** (vertical pixel density). The value can be **0**, **1**, or **2**. - **0** indicates no unit (pixel aspect ratio only). - **1** indicates pixels per inch (DPI). - **2** indicates pixels per centimeter (DPC). |
| xDensity | number | Yes | Yes | Pixel density in the X direction of the JFIF image. The value is a positive integer. |
| yDensity | number | Yes | Yes | Pixel density in the Y direction of the JFIF image. The value is a positive integer. |
| isProgressive | boolean | Yes | Yes | Whether the image uses progressive encoding, that is, the image gradually improves in clarity through multiple scans during loading. The value **true** indicates yes, and the value **false** indicates no. |
| version | number[] | Yes | Yes | JFIF image version. |
