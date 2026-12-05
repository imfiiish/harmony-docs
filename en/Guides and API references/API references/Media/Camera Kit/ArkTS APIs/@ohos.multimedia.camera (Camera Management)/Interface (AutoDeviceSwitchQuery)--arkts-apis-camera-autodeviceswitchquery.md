---
title: "Interface (AutoDeviceSwitchQuery)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autodeviceswitchquery
fileName: arkts-apis-camera-autodeviceswitchquery
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:12"
---
# Interface (AutoDeviceSwitchQuery)

**AutoDeviceSwitchQuery** is used to check whether a device supports automatic camera switch.

[Automatic Camera Switching](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autodeviceswitch#enableautodeviceswitch13) is supported only on foldable devices. For details about how to enable this capability, see [enableAutoDeviceSwitch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autodeviceswitch#enableautodeviceswitch13).

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 13.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### isAutoDeviceSwitchSupported13+

isAutoDeviceSwitchSupported(): boolean

Checks whether the device supports automatic camera switch.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result for the support of automatic camera switch. **true** if supported, **false** otherwise. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| Error Code | Error Message |
| --- | --- |
| 7400103 | Session not config, only throw in session usage. Applicable versions: 13-17 |

**Example**

```
// Check whether the foldable device supports automatic camera switch.
// If the sample code returns **true**, you can continue to use enableAutoDeviceSwitch to enable automatic camera switching.
function isAutoDeviceSwitchSupported(session: camera.PhotoSession): boolean {
  let isSupported = false;
  isSupported = session.isAutoDeviceSwitchSupported();
  return isSupported;
}
```
