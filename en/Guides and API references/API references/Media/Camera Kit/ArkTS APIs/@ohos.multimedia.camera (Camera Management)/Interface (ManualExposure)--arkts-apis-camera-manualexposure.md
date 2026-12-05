---
title: "Interface (ManualExposure)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-manualexposure
fileName: arkts-apis-camera-manualexposure
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:40"
---
# Interface (ManualExposure)

**ManualExposure** inherits from [ManualExposureQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-manualexposurequery).

Describes a manual exposure object.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 24.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### getExposureDuration24+

getExposureDuration(): number

Obtains the exposure duration.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Returns**

| Type | Description |
| --- | --- |
| number | Exposure duration, in microseconds. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400102 | Operation not allowed, session or inputdevice maybe abnormal. |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getExposureDuration(photoSession: camera.PhotoSession): number {
  let exposureDuration: number = 0;
  try {
    exposureDuration = photoSession.getExposureDuration();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getExposureDuration call failed. error code: ${err.code}`);
  }
  return exposureDuration;
}
```

#### setExposureDuration24+

setExposureDuration(exposureDuration: number): void

Sets the exposure duration.

The setting takes effect only when [ExposureMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#exposuremode) is set to **EXPOSURE_MODE_MANUAL**.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| exposureDuration | number | Yes | Exposure duration, in μs. Obtain the supported exposure duration range using the [getSupportedExposureDurationRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-manualexposurequery#getsupportedexposuredurationrange24) API. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setExposureDuration(photoSession: camera.PhotoSession, exposureDuration: number): void {
  try {
    let durationRange = photoSession.getSupportedExposureDurationRange();
    if (!durationRange.includes(exposureDuration)) {
      console.error(`invalid exposureDuration.`);
      return;
    }
    photoSession.setExposureDuration(exposureDuration);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setExposureDuration call failed. error code: ${err.code}`);
  }
}
```
