---
title: "Interface (ControlCenter)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-controlcenter
fileName: arkts-apis-camera-controlcenter
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:31"
---
# Interface (ControlCenter)

**ControlCenter** inherits from [ControlCenterQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-controlcenterquery).

It is used to enable the camera controller.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 20.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### enableControlCenter20+

enableControlCenter(enabled: boolean): void

Enables the camera controller.

Before enabling, call [isControlCenterSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-controlcenterquery#iscontrolcentersupported20) to check whether the current session supports the camera controller.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enabled | boolean | Yes | Whether to enable or disable the camera controller. **true** to enable, **false** otherwise. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
function enableControlCenter(videoSession: camera.VideoSession, enable: boolean): void {
    let isSupported: boolean = videoSession.isControlCenterSupported();
    if (isSupported) {
        videoSession.enableControlCenter(enable);
    }
}
```
