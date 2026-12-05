---
title: "Interface (AutoDeviceSwitch)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autodeviceswitch
fileName: arkts-apis-camera-autodeviceswitch
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:05"
---
# Interface (AutoDeviceSwitch)

**AutoDeviceSwitch** inherits from [AutoDeviceSwitchQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autodeviceswitchquery) and is used to enable or disable automatic camera switch. This capability can be used only on foldable devices. For details about the development, see [Practices for Automatic Camera Switching (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-auto-switch).

It is recommended that the system automatically handle input device switching, session configuration, and parameter continuity during automatic camera switch. If the system detects that the zoom ranges of the two cameras are different during camera switching, it will notify the application through the **isDeviceCapabilityChanged** field in [AutoDeviceSwitchStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#autodeviceswitchstatus13). However, the application still needs to handle the UX change. For example, for the zoom range adjustment, the application needs to call [getZoomRatioRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoomquery#getzoomratiorange11) to obtain data and update the UX. Therefore, **AutoDeviceSwitch** is more applicable to simplified UX interactions.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 13.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### enableAutoDeviceSwitch13+

enableAutoDeviceSwitch(enabled: boolean): void

Enables or disables automatic camera switch. You can use [isAutoDeviceSwitchSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autodeviceswitchquery#isautodeviceswitchsupported13) to check whether the device supports automatic camera switch.

This API is used only for foldable devices with multiple front cameras. In different fold states, the system can automatically switch to an available front camera. It does not enable automatic switching between front and rear cameras.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enabled | boolean | Yes | Whether to enable automatic camera switch. **true** to enable, **false** otherwise. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400101 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameters verification failed. Applicable versions: 19+ |
| 7400102 | Operation not allowed. |
| 7400103 | Session not config. |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function enableAutoDeviceSwitch(session: camera.PhotoSession, isEnable: boolean): void {
  try {
    if (session.isAutoDeviceSwitchSupported()) {
      session.enableAutoDeviceSwitch(isEnable);
    }
  } catch (error) {
    let err = error as BusinessError;
    console.error(`The enableAutoDeviceSwitch call failed, error code: ${err.code}, error message: ${err.message}`);
  }
}
```
