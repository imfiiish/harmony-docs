---
title: "Interface (Aperture)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-aperture
fileName: arkts-apis-camera-aperture
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:03"
---
# Interface (Aperture)

**Aperture** inherits from [ApertureQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-aperturequery).

Describes a physical aperture object.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 24.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### getPhysicalAperture24+

getPhysicalAperture(): number

Obtains the physical aperture in use.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Returns**

| Type | Description |
| --- | --- |
| number | Physical aperture in use. |

**Error Codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400102 | Operation not allowed, the inputDevice or the session is abnormal. |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getPhysicalAperture(photoSession: camera.PhotoSession): number {
  let aperture = 0.0;
  try {
    aperture = photoSession.getPhysicalAperture();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getPhysicalAperture call failed. error code: ${err.code}`);
  }
  return aperture;
}
```

#### setPhysicalAperture24+

setPhysicalAperture(aperture: number): void

Sets a physical aperture. Obtain the aperture values that can be set at different focal lengths using [getSupportedPhysicalApertures](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-aperturequery#getsupportedphysicalapertures24), and then set a supported physical aperture by adjusting the focal length range.

For example, the physical aperture can be set to **2.6** when **zoomRange** is within the range of [1, 4]. Therefore, you need to set the focal length to be within the range of [1, 4] using [setZoomRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoom#setzoomratio11) in order to set the physical aperture value to **2.6**.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| aperture | number | Yes | Physical aperture. |

**Error Codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400102 | Operation not allowed, the inputDevice or the session is abnormal. |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setPhysicalAperture(photoSession: camera.PhotoSession, aperture: number): void {
  try {
    let apertures: Array<camera.PhysicalAperture> = photoSession.getSupportedPhysicalApertures();
    let index = apertures.findIndex((apertureValue: camera.PhysicalAperture) =>
      apertureValue.apertures.includes(aperture));
    if (index < 0) {
      console.error(`invalid aperture`);
      return;
    }
    let curZoomValue = photoSession.getZoomRatio();
    if (curZoomValue >= apertures[index].zoomRange.min && curZoomValue <= apertures[index].zoomRange.max) {
      photoSession.setPhysicalAperture(aperture);
    } else {
      console.error(`current aperture: ${aperture} invalid in zoomRatio: ${curZoomValue}.`);
      return;
    }
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setPhysicalAperture call failed. error code: ${err.code}`);
  }
}
```
