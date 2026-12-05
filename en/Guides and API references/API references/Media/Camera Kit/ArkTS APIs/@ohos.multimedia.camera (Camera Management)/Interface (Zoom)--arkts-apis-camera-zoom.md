---
title: "Interface (Zoom)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoom
fileName: arkts-apis-camera-zoom
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:44"
---
# Interface (Zoom)

**Zoom** inherits from [ZoomQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoomquery).

It provides APIs related to zoom operations.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 11.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### setZoomRatio11+

setZoomRatio(zoomRatio: number): void

Sets a zoom ratio, with a maximum precision of two decimal places.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| zoomRatio | number | Yes | Zoom ratio. The supported zoom ratio range can be obtained by calling [getZoomRatioRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoomquery#getzoomratiorange11). If the value passed in is not within the supported range, the value within the precision range is retained. It takes some time for the zoom ratio to take effect at the bottom layer. To obtain the correct zoom ratio, you need to wait for one to two frames. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setZoomRatio(photoSession: camera.PhotoSession, zoomRatio: number): void {
  let zoomRatioRange = photoSession.getZoomRatioRange();
  if (zoomRatio < zoomRatioRange[0] || zoomRatio > zoomRatioRange[1]) {
    console.error(`invalid zoomRatio`);
    return;
  }
  try {
    photoSession.setZoomRatio(zoomRatio);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setZoomRatio call failed. error code: ${err.code}`);
  }
}
```

#### getZoomRatio11+

getZoomRatio(): number

Obtains the zoom ratio in use.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| number | Zoom ratio obtained. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |
| 7400201 | Camera service fatal error. Applicable versions: 12 and later |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getZoomRatio(photoSession: camera.PhotoSession): number {
  const invalidValue: number = -1;
  let zoomRatio: number = invalidValue;
  try {
    zoomRatio = photoSession.getZoomRatio();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getZoomRatio call failed. error code: ${err.code}`);
  }
  return zoomRatio;
}
```

#### setSmoothZoom11+

setSmoothZoom(targetRatio: number, mode?: SmoothZoomMode): void

Sets smooth zoom.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| targetRatio | number | Yes | Target zoom ratio. The supported zoom ratio range can be obtained by calling [getZoomRatioRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoomquery#getzoomratiorange11). If the value passed in is not within the supported range, the value within the precision range is retained. |
| mode | [SmoothZoomMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#smoothzoommode11) | No | Smooth zoom mode. The default value is **0**. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. Applicable versions: 11-17 |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setSmoothZoom(sessionExtendsZoom: camera.Zoom, targetZoomRatio: number,
  photoSession: camera.PhotoSession, mode: camera.SmoothZoomMode): void {
  let zoomRatioRange = photoSession.getZoomRatioRange();
  if (targetZoomRatio < zoomRatioRange[0] || targetZoomRatio > zoomRatioRange[1]) {
    console.error(`invalid targetZoomRatio.`);
    return;
  }
  try {
    sessionExtendsZoom.setSmoothZoom(targetZoomRatio, mode);
  } catch (error) {
    // Returns an error code on failure and handles error.code.
    let err = error as BusinessError;
    console.error(`The setSmoothZoom call failed. error code: ${err.code}`);
  }
}
```
