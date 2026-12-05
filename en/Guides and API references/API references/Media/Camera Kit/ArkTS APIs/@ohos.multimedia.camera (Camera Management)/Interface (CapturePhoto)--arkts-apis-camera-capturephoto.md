---
title: "Interface (CapturePhoto)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-capturephoto
fileName: arkts-apis-camera-capturephoto
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:26"
---
# Interface (CapturePhoto)

**CapturePhoto** provides APIs for obtaining the objects of the full-quality image and the uncompressed image.

The initial APIs of this module are supported since API version 23. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### Properties

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Camera.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| main | [ImageType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-t#imagetype) | No | No | Objects of full-quality and uncompressed images. **Atomic service API**: This API can be used in atomic services since API version 23. |
| oxygenPhoto | [ImageType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-t#imagetype) | No | Yes | Auxiliary image object for blood oxygen detection and analysis. **Since**: 26.0.1 **Atomic service API**: This API can be used in atomic services since API version 26.0.1. |
| pigmentationPhoto | [ImageType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-t#imagetype) | No | Yes | Auxiliary image object for skin pigmentation analysis. **Since**: 26.0.1 **Atomic service API**: This API can be used in atomic services since API version 26.0.1. |

#### release

release(): Promise<void>

Releases output resources. This API uses a promise to return the result.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { camera } from '@kit.CameraKit';

async function releaseCapturePhoto(capturePhoto: camera.CapturePhoto): Promise<void> {
  await capturePhoto.release();
}
```
