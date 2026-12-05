---
title: "Class (GifMetadata)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-gifmetadata
fileName: arkts-apis-image-gifmetadata
lang: en
section: "Guides and API references > API references > Media > Image Kit > ArkTS APIs > @ohos.multimedia.image (Image Processing)"
updated: "2026-12-02 11:54:30"
---
# Class (GifMetadata)

GifMetadata.

GIF image metadata class, which is used to store image metadata.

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
| delayTime | number | Yes | Yes | Frame delay of a GIF image after clamping. The clamp range is [100, 65535]. The unit is milliseconds. The value is a positive integer. |
| unclampedDelayTime | number | Yes | Yes | Frame delay of a GIF image without clamping. The unit is milliseconds. The value is a positive integer. |
| hasGlobalColorMap | boolean | Yes | Yes | Whether the global color table is contained. The value **true** indicates yes, and the value **false** indicates no. |
| loopCount | number | Yes | Yes | Number of GIF loops. The value can be **0** or a positive integer. The value **0** indicates infinite looping, and another value indicates the actual number of loops. |
| disposalType | number | Yes | Yes | Disposal method of each frame of the GIF image. The value can be **0**, **1**, **2**, or **3**. - **0** indicates unspecified. - **1** indicates no disposal. - **2** indicates restoration to the background color. - **3** indicates restoration to the previous frame. |
| canvasHeight | number | Yes | Yes | Canvas height of a GIF image. The unit is px. |
| canvasWidth | number | Yes | Yes | Canvas width of a GIF image. The unit is px. |
