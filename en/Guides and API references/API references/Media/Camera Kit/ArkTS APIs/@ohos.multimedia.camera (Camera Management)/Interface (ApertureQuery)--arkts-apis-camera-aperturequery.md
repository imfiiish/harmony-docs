---
title: "Interface (ApertureQuery)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-aperturequery
fileName: arkts-apis-camera-aperturequery
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:04"
---
# Interface (ApertureQuery)

Describes a physical aperture query object.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 24.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### getSupportedPhysicalApertures24+

getSupportedPhysicalApertures(): Array<PhysicalAperture>

Obtains the supported physical apertures.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Returns**

| Type | Description |
| --- | --- |
| Array<[PhysicalAperture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#physicalaperture24)> | Array of physical apertures supported. |

**Error Codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| Error Code | Error Message |
| --- | --- |
| 7400102 | Operation not allowed, the inputDevice or the session is abnormal. |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getSupportedPhysicalApertures(photoSession: camera.PhotoSession): Array<camera.PhysicalAperture> {
  let apertures: Array<camera.PhysicalAperture> = [];
  try {
    apertures = photoSession.getSupportedPhysicalApertures();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getSupportedPhysicalApertures call failed. error code: ${err.code}`);
  }
  return apertures;
}
```
