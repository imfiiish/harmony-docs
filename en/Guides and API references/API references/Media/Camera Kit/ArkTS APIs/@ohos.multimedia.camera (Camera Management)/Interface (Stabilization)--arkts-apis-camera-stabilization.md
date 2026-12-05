---
title: "Interface (Stabilization)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-stabilization
fileName: arkts-apis-camera-stabilization
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:43"
---
# Interface (Stabilization)

**Stabilization** inherits from [StabilizationQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-stabilizationquery).

It provides APIs to set video stabilization.

You can set video stabilization only when a [VideoOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videooutput) stream exists in the session.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 11.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### getActiveVideoStabilizationMode11+

getActiveVideoStabilizationMode(): VideoStabilizationMode

Obtains the video stabilization mode in use.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| [VideoStabilizationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#videostabilizationmode) | Video stabilization mode obtained. If the API call fails, undefined is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getActiveVideoStabilizationMode(videoSession: camera.VideoSession): camera.VideoStabilizationMode | undefined {
  let vsMode: camera.VideoStabilizationMode | undefined = undefined;
  try {
    vsMode = videoSession.getActiveVideoStabilizationMode();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getActiveVideoStabilizationMode call failed. error code: ${err.code}`);
  }
  return vsMode;
}
```

#### setVideoStabilizationMode11+

setVideoStabilizationMode(mode: VideoStabilizationMode): void

Sets a video stabilization mode. Before the setting, call [isVideoStabilizationModeSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-stabilizationquery#isvideostabilizationmodesupported11) to check whether the target video stabilization mode is supported. It is recommended that you set the video stabilization mode between [commitConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#commitconfig11-1) and [Start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#start11-1).

Since API version 12, after the HIGH video stabilization mode is set through this API, to ensure video stabilization performance in multiple scenarios, when [getActiveVideoStabilizationMode](#getactivevideostabilizationmode11) is called to query the video stabilization mode currently in use, the result returned is the AUTO mode, that is, the stabilization algorithm is automatically selected.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mode | [VideoStabilizationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#videostabilizationmode) | Yes | Video stabilization mode. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setVideoStabilizationMode(videoSession: camera.VideoSession): void {
  try {
    if (videoSession.isVideoStabilizationModeSupported(camera.VideoStabilizationMode.OFF)) {
      videoSession.setVideoStabilizationMode(camera.VideoStabilizationMode.OFF);
    }
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setVideoStabilizationMode call failed. error code: ${err.code}`);
  }
}
```
