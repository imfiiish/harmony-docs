---
title: "Interface (OIS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-ois
fileName: arkts-apis-camera-ois
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:41"
---
# Interface (OIS)

**OIS** inherits from [OISQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-oisquery).

This module describes the optical image stabilization (OIS) object.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 24.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### setOISMode24+

setOISMode(mode: OISMode): void

Sets the OIS mode.

Before setting the OIS mode, call [isOISModeSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-oisquery#isoismodesupported24) to check whether the mode to be set supports the OIS capability.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mode | [OISMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#oismode24) | Yes | OIS mode. |

**Error Codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400102 | Operation not allowed, the inputDevice or the session is abnormal. |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setOISMode(photoSession: camera.PhotoSession, mode: camera.OISMode): void {
  try {
    if (photoSession.isOISModeSupported(mode)) {
      photoSession.setOISMode(mode);
    }
  } catch (error) {
    let err = error as BusinessError;
    console.error(`The setOISMode call failed. error code: ${err.code}`);
  }
}
```

#### setOISModeCustom24+

setOISModeCustom(pitch: number, yaw: number): void

Sets the custom OIS bias value for each axis. This API can be called only when [OISMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#oismode24) is **CUSTOM**. The current OIS mode is obtained through [getCurrentOISMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-oisquery#getcurrentoismode24).

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pitch | number | Yes | Offset on the pitch axis. |
| yaw | number | Yes | Offset on the yaw axis. |

**Error Codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400102 | Operation not allowed, the inputDevice or the session is abnormal. |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setOISModeCustom(photoSession: camera.PhotoSession, pitch: number, yaw: number): void {
  if (photoSession.getCurrentOISMode() != camera.OISMode.CUSTOM) {
    console.error(`current OISmode not supported for setting`);
    return;
  }
  try {
    photoSession.setOISModeCustom(pitch, yaw);
  } catch (error) {
    let err = error as BusinessError;
    console.error(`The setOISModeCustom call failed. error code: ${err.code}`);
  }
}
```
