---
title: "APIs (ManualIso)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-manualiso
fileName: arkts-apis-camera-manualiso
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:41"
---
# APIs (ManualIso)

**ManualIso** inherits from [ManualIsoQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-manualisoquery).

Describes a manual ISO object.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 24.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### getIso24+

getIso(): number

Obtains the ISO value.

**Atomic service API:** This API can be used in atomic services since API version 24.

**System capability:** SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| number | ISO value. |

**Error Codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400102 | Operation not allowed, the inputDevice or the session is abnormal. |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getIso(photoSession: camera.PhotoSession): number {
  let iso: number = 0;
  try {
    iso = photoSession.getIso();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getIso call failed. error code: ${err.code}`);
  }
  return iso;
}
```

#### setIso24+

setIso(iso: number): void

Sets the ISO sensitivity or ISO speed.

When [ExposureMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#exposuremode) is set to **EXPOSURE_MODE_LOCKED**, the ISO sensitivity or ISO speed cannot be set. The value must be within the range specified by [getSupportedIsoRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-manualisoquery#getsupportedisorange24).

**Atomic service API:** This API can be used in atomic services since API version 24.

**System capability:** SystemCapability.Multimedia.Camera.Core

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| iso | number | Yes | ISO sensitivity or ISO speed. |

**Error Codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400102 | Operation not allowed, the inputDevice or the session is abnormal. |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setIso(photoSession: camera.PhotoSession, iso: number): void {
  let isoArray = photoSession.getSupportedIsoRange();
  if (!isoArray.includes(iso)) {
    console.error(`invalid iso.`);
    return;
  }
  try {
    photoSession.setIso(iso);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setIso call failed. error code: ${err.code}`);
  }
}
```
