---
title: "Deprecated Interface (CaptureSession, deprecated)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-capturesession
fileName: arkts-apis-camera-capturesession
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:46"
---
# Deprecated Interface (CaptureSession, deprecated)

**CaptureSession** implements a capture session, which saves all [CameraInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-camerainput) and [CameraOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameraoutput) instances required to run the camera and requests the camera to complete shooting or video recording.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [PhotoSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-photosession) and [VideoSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession) instead.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### beginConfig(deprecated)

beginConfig(): void

Starts configuration for the session.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.beginConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#beginconfig11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400105 | Session config locked. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function beginConfig(captureSession: camera.CaptureSession): void {
  try {
    captureSession.beginConfig();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The beginConfig call failed. error code: ${err.code}`);
  }
}
```

#### commitConfig(deprecated)

commitConfig(callback: AsyncCallback<void>): void

Commits the configuration for this session. This API uses an asynchronous callback to return the result.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.commitConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#commitconfig11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the configuration is successfully committed, **err** is **undefined**; otherwise, **err** is an error object with an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode). |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400102 | Operation not allowed. |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function commitConfig(captureSession: camera.CaptureSession): void {
  captureSession.commitConfig((err: BusinessError) => {
    if (err) {
      console.error(`The commitConfig call failed. error code: ${err.code}`);
      return;
    }
    console.info('Callback invoked to indicate the commit config success.');
  });
}
```

#### commitConfig(deprecated)

commitConfig(): Promise<void>

Commits the configuration for this session. This API uses a promise to return the result.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.commitConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#commitconfig11-1) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400102 | Operation not allowed. |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function commitConfig(captureSession: camera.CaptureSession): void {
  captureSession.commitConfig().then(() => {
    console.info('Promise returned to indicate the commit config success.');
  }).catch((error: BusinessError) => {
    // If the operation fails, error.code is returned and processed.
    console.error(`The commitConfig call failed. error code: ${error.code}`);
  });
}
```

#### addInput(deprecated)

addInput(cameraInput: CameraInput): void

Adds a [CameraInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-camerainput) instance to this session.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.addInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#addinput11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| cameraInput | [CameraInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-camerainput) | Yes | CameraInput instance to add. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400101 | Parameter missing or parameter type incorrect. |
| 7400102 | Operation not allowed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function addInput(captureSession: camera.CaptureSession, cameraInput: camera.CameraInput): void {
  try {
    captureSession.addInput(cameraInput);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The addInput call failed. error code: ${err.code}`);
  }
}
```

#### removeInput(deprecated)

removeInput(cameraInput: CameraInput): void

Removes a [CameraInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-camerainput) instance from this session.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.removeInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#removeinput11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| cameraInput | [CameraInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-camerainput) | Yes | CameraInput instance to remove. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400101 | Parameter missing or parameter type incorrect. |
| 7400102 | Operation not allowed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function removeInput(captureSession: camera.CaptureSession, cameraInput: camera.CameraInput): void {
  try {
    captureSession.removeInput(cameraInput);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The removeInput call failed. error code: ${err.code}`);
  }
}
```

#### addOutput(deprecated)

addOutput(cameraOutput: CameraOutput): void

Adds a [CameraOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameraoutput) instance to this session.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.addOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#addoutput11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| cameraOutput | [CameraOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameraoutput) | Yes | CameraOutput instance to add. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400101 | Parameter missing or parameter type incorrect. |
| 7400102 | Operation not allowed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function addOutput(captureSession: camera.CaptureSession, cameraOutput: camera.CameraOutput): void {
  try {
    captureSession.addOutput(cameraOutput);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The addOutput call failed. error code: ${err.code}`);
  }
}
```

#### removeOutput(deprecated)

removeOutput(cameraOutput: CameraOutput): void

Removes a [CameraOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameraoutput) instance from this session.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.removeOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#removeoutput11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| cameraOutput | [CameraOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameraoutput) | Yes | CameraOutput instance to remove. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400101 | Parameter missing or parameter type incorrect. |
| 7400102 | Operation not allowed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function removeOutput(captureSession: camera.CaptureSession, previewOutput: camera.PreviewOutput): void {
  try {
    captureSession.removeOutput(previewOutput);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The removeOutput call failed. error code: ${err.code}`);
  }
}
```

#### start(deprecated)

start(callback: AsyncCallback<void>): void

Starts this session. This API uses an asynchronous callback to return the result.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#start11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the session starts successfully, **err** is **undefined**; otherwise, **err** is an error object with an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode). |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function startCaptureSession(captureSession: camera.CaptureSession): void {
  captureSession.start((err: BusinessError) => {
    if (err) {
      console.error(`Failed to start the session, error code: ${err.code}.`);
      return;
    }
    console.info('Callback invoked to indicate the session start success.');
  });
}
```

#### start(deprecated)

start(): Promise<void>

Starts this session. This API uses a promise to return the result.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#start11-1) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function startCaptureSession(captureSession: camera.CaptureSession): void {
  captureSession.start().then(() => {
    console.info('Promise returned to indicate the session start success.');
  }).catch((err: BusinessError) => {
    console.error(`Failed to start the session, error code: ${err.code}.`);
  });
}
```

#### stop(deprecated)

stop(callback: AsyncCallback<void>): void

Stops this session. This API uses an asynchronous callback to return the result.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#stop11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the session stops successfully, **err** is **undefined**; otherwise, **err** is an error object with an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode). |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function stopCaptureSession(captureSession: camera.CaptureSession): void {
  captureSession.stop((err: BusinessError) => {
    if (err) {
      console.error(`Failed to stop the session, error code: ${err.code}.`);
      return;
    }
    console.info('Callback invoked to indicate the session stop success.');
  });
}
```

#### stop(deprecated)

stop(): Promise<void>

Stops this session. This API uses a promise to return the result.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#stop11-1) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function stopCaptureSession(captureSession: camera.CaptureSession): void {
  captureSession.stop().then(() => {
    console.info('Promise returned to indicate the session stop success.');
  }).catch((err: BusinessError) => {
    console.error(`Failed to stop the session, error code: ${err.code}.`);
  });
}
```

#### release(deprecated)

release(callback: AsyncCallback<void>): void

Releases this session. This API uses an asynchronous callback to return the result.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#release11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the session is released successfully, **err** is **undefined**; otherwise, **err** is an error object with an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode). |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function releaseCaptureSession(captureSession: camera.CaptureSession): void {
  captureSession.release((err: BusinessError) => {
    if (err) {
      console.error(`Failed to release the CaptureSession instance, error code: ${err.code}.`);
      return;
    }
    console.info('Callback invoked to indicate that the CaptureSession instance is released successfully.');
  });
}
```

#### release(deprecated)

release(): Promise<void>

Releases this session. This API uses a promise to return the result.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Session.release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#release11-1) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function releaseCaptureSession(captureSession: camera.CaptureSession): void {
  captureSession.release().then(() => {
    console.info('Promise returned to indicate that the CaptureSession instance is released successfully.');
  }).catch((err: BusinessError) => {
    console.error(`Failed to release the CaptureSession instance, error code: ${err.code}.`);
  });
}
```

#### hasFlash(deprecated)

hasFlash(): boolean

Checks whether the camera device has flash.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Flash.hasFlash](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-flashquery#hasflash11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result for whether the camera device has flash. **true** if it has flash, **false** otherwise. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function hasFlash(captureSession: camera.CaptureSession): boolean {
  let status: boolean = false;
  try {
    status = captureSession.hasFlash();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The hasFlash call failed. error code: ${err.code}`);
  }
  return status;
}
```

#### isFlashModeSupported(deprecated)

isFlashModeSupported(flashMode: FlashMode): boolean

Checks whether the flash mode is supported.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Flash.isFlashModeSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-flashquery#isflashmodesupported11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| flashMode | [FlashMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#flashmode) | Yes | Flash mode. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result for the support of the flash mode. **true** if supported, **false** otherwise. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function isFlashModeSupported(captureSession: camera.CaptureSession): boolean {
  let status: boolean = false;
  try {
    status = captureSession.isFlashModeSupported(camera.FlashMode.FLASH_MODE_AUTO);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The isFlashModeSupported call failed. error code: ${err.code}`);
  }
  return status;
}
```

#### setFlashMode(deprecated)

setFlashMode(flashMode: FlashMode): void

Sets a flash mode.

Before the setting, do the following checks:

1. Use hasFlash to check whether the camera device has flash.
2. Use isFlashModeSupported to check whether the camera device supports the flash mode.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Flash.setFlashMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-flash#setflashmode11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| flashMode | [FlashMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#flashmode) | Yes | Flash mode. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setFlashMode(captureSession: camera.CaptureSession): void {
  try {
    captureSession.setFlashMode(camera.FlashMode.FLASH_MODE_AUTO);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setFlashMode call failed. error code: ${err.code}`);
  }
}
```

#### getFlashMode(deprecated)

getFlashMode(): FlashMode

Obtains the flash mode in use.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Flash.getFlashMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-flash#getflashmode11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| [FlashMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#flashmode) | Flash mode obtained. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getFlashMode(captureSession: camera.CaptureSession): camera.FlashMode | undefined {
  let flashMode: camera.FlashMode | undefined = undefined;
  try {
    flashMode = captureSession.getFlashMode();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getFlashMode call failed.error code: ${err.code}`);
  }
  return flashMode;
}
```

#### isExposureModeSupported(deprecated)

isExposureModeSupported(aeMode: ExposureMode): boolean

Checks whether an exposure mode is supported.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [AutoExposure.isExposureModeSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposurequery#isexposuremodesupported11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| aeMode | [ExposureMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#exposuremode) | Yes | Exposure mode. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result for the support of the exposure mode. **true** if supported, **false** otherwise. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function isExposureModeSupported(captureSession: camera.CaptureSession): boolean {
  let isSupported: boolean = false;
  try {
    isSupported = captureSession.isExposureModeSupported(camera.ExposureMode.EXPOSURE_MODE_LOCKED);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The isExposureModeSupported call failed. error code: ${err.code}`);
  }
  return isSupported;
}
```

#### getExposureMode(deprecated)

getExposureMode(): ExposureMode

Obtains the exposure mode in use.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [AutoExposure.getExposureMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposure#getexposuremode11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| [ExposureMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#exposuremode) | Exposure mode obtained. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getExposureMode(captureSession: camera.CaptureSession): camera.ExposureMode | undefined {
  let exposureMode: camera.ExposureMode | undefined = undefined;
  try {
    exposureMode = captureSession.getExposureMode();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getExposureMode call failed. error code: ${err.code}`);
  }
  return exposureMode;
}
```

#### setExposureMode(deprecated)

setExposureMode(aeMode: ExposureMode): void

Sets an exposure mode. Before the setting, call [isExposureModeSupported](#isexposuremodesupporteddeprecated) to check whether the target exposure mode is supported.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [AutoExposure.setExposureMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposure#setexposuremode11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| aeMode | [ExposureMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#exposuremode) | Yes | Exposure mode. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setExposureMode(captureSession: camera.CaptureSession): void {
  try {
    captureSession.setExposureMode(camera.ExposureMode.EXPOSURE_MODE_LOCKED);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setExposureMode call failed. error code: ${err.code}`);
  }
}
```

#### getMeteringPoint(deprecated)

getMeteringPoint(): Point

Obtains the metering point of the camera device.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [AutoExposure.getMeteringPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposure#getmeteringpoint11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| [Point](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#point) | Metering point obtained. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getMeteringPoint(captureSession: camera.CaptureSession): camera.Point | undefined {
  let exposurePoint: camera.Point | undefined = undefined;
  try {
    exposurePoint = captureSession.getMeteringPoint();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getMeteringPoint call failed. error code: ${err.code}`);
  }
  return exposurePoint;
}
```

#### setMeteringPoint(deprecated)

setMeteringPoint(point: Point): void

Sets the metering point, which is the center point of the metering rectangle. The metering point must be in the coordinate system (0-1), where the top-left corner is {0, 0} and the bottom-right corner is {1, 1}.

The coordinate system is based on the horizontal device direction with the device's charging port on the right. If the layout of the preview screen of an application is based on the vertical direction with the charging port on the lower side, the layout width and height are {w, h}, and the touch point is {x, y}, then the coordinate point after conversion is {y/h, 1-x/w}.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [AutoExposure.setMeteringPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposure#setmeteringpoint11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| point | [Point](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#point) | Yes | Metering point. The value range of x and y must be within [0,1]. If a value less than 0 is passed, the value **0** is used. If a value greater than **1** is passed, the value **1** is used. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setMeteringPoint(captureSession: camera.CaptureSession): void {
  const point: camera.Point = {x: 1, y: 1};
  try {
    captureSession.setMeteringPoint(point);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setMeteringPoint call failed. error code: ${err.code}`);
  }
}
```

#### getExposureBiasRange(deprecated)

getExposureBiasRange(): Array<number>

Obtains the exposure compensation values of the camera device.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [AutoExposure.getExposureBiasRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposurequery#getexposurebiasrange11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<number> | Array of compensation values. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getExposureBiasRange(captureSession: camera.CaptureSession): Array<number> {
  let biasRangeArray: Array<number> = [];
  try {
    biasRangeArray = captureSession.getExposureBiasRange();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getExposureBiasRange call failed. error code: ${err.code}`);
  }
  return biasRangeArray;
}
```

#### setExposureBias(deprecated)

setExposureBias(exposureBias: number): void

Sets an exposure compensation value (EV).

Before the setting, you are advised to use [getExposureBiasRange](#getexposurebiasrangedeprecated) to obtain the supported values.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [AutoExposure.setExposureBias](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposure#setexposurebias11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| exposureBias | number | Yes | EV. The supported EV range can be obtained by calling [getExposureBiasRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposurequery#getexposurebiasrange11). If the value passed is not within the supported range, the nearest critical point is used. There is a step for EV. For example, if the step is 0.5 and this parameter is set to 1.2, the EV that takes effect is 1.0. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. If the input parameter is null or undefined, the EV is set to 0. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setExposureBias(captureSession: camera.CaptureSession, biasRangeArray: Array<number>): void {
  if (biasRangeArray && biasRangeArray.length > 0) {
    let exposureBias = biasRangeArray[0];
    try {
      captureSession.setExposureBias(exposureBias);
    } catch (error) {
      // If the operation fails, error.code is returned and processed.
      let err = error as BusinessError;
      console.error(`The setExposureBias call failed. error code: ${err.code}`);
    }
  }
}
```

#### getExposureValue(deprecated)

getExposureValue(): number

Obtains the exposure value in use.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [AutoExposure.getExposureValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposure#getexposurevalue11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| number | Exposure value obtained. There is a step for EV. For example, if the step is 0.5 and this parameter is set to 1.2, the EV that takes effect is 1.0. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getExposureValue(captureSession: camera.CaptureSession): number {
  const invalidValue: number = -1;
  let exposureValue: number = invalidValue;
  try {
    exposureValue = captureSession.getExposureValue();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getExposureValue call failed. error code: ${err.code}`);
  }
  return exposureValue;
}
```

#### isFocusModeSupported(deprecated)

isFocusModeSupported(afMode: FocusMode): boolean

Checks whether a focus mode is supported.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Focus.isFocusModeSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-focusquery#isfocusmodesupported11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| afMode | [FocusMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#focusmode) | Yes | Specified focus mode. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result for the support of the focus mode. **true** if supported, **false** otherwise. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function isFocusModeSupported(captureSession: camera.CaptureSession): boolean {
  let status: boolean = false;
  try {
    status = captureSession.isFocusModeSupported(camera.FocusMode.FOCUS_MODE_AUTO);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The isFocusModeSupported call failed. error code: ${err.code}`);
  }
  return status;
}
```

#### setFocusMode(deprecated)

setFocusMode(afMode: FocusMode): void

Sets a focus mode.

Before the setting, call [isFocusModeSupported](#isfocusmodesupporteddeprecated) to check whether the focus mode is supported.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Focus.setFocusMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-focus#setfocusmode11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| afMode | [FocusMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#focusmode) | Yes | Specified focus mode. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setFocusMode(captureSession: camera.CaptureSession): void {
  try {
    captureSession.setFocusMode(camera.FocusMode.FOCUS_MODE_AUTO);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setFocusMode call failed. error code: ${err.code}`);
  }
}
```

#### getFocusMode(deprecated)

getFocusMode(): FocusMode

Obtains the focus mode in use.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Focus.getFocusMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-focus#getfocusmode11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| [FocusMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#focusmode) | Focus mode obtained. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getFocusMode(captureSession: camera.CaptureSession): camera.FocusMode | undefined {
  let afMode: camera.FocusMode | undefined = undefined;
  try {
    afMode = captureSession.getFocusMode();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getFocusMode call failed. error code: ${err.code}`);
  }
  return afMode;
}
```

#### setFocusPoint(deprecated)

setFocusPoint(point: Point): void

Sets the focal point. The focal point must be in the coordinate system (0-1), where the top-left corner is {0, 0} and the bottom-right corner is {1, 1}.

The coordinate system is based on the horizontal device direction with the device's charging port on the right. If the layout of the preview screen of an application is based on the vertical direction with the charging port on the lower side, the layout width and height are {w, h}, and the touch point is {x, y}, then the coordinate point after conversion is {y/h, 1-x/w}.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Focus.setFocusPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-focus#setfocuspoint11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| point | [Point](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#point) | Yes | Focal point. The value range of x and y must be within [0,1]. If a value less than 0 is passed, the value **0** is used. If a value greater than **1** is passed, the value **1** is used. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setFocusPoint(captureSession: camera.CaptureSession): void {
  const focusPoint: camera.Point = {x: 1, y: 1};
  try {
    captureSession.setFocusPoint(focusPoint);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setFocusPoint call failed. error code: ${err.code}`);
  }
}
```

#### getFocusPoint(deprecated)

getFocusPoint(): Point

Obtains the focal point of the camera device.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Focus.getFocusPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-focus#getfocuspoint11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| [Point](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#point) | Focal point obtained. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getFocusPoint(captureSession: camera.CaptureSession): camera.Point | undefined {
  let point: camera.Point | undefined = undefined;
  try {
    point = captureSession.getFocusPoint();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getFocusPoint call failed. error code: ${err.code}`);
  }
  return point;
}
```

#### getFocalLength(deprecated)

getFocalLength(): number

Obtains the focal length of the camera device.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Focus.getFocalLength](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-focus#getfocallength11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| number | Focal length obtained. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getFocalLength(captureSession: camera.CaptureSession): number {
  const invalidValue: number = -1;
  let focalLength: number = invalidValue;
  try {
    focalLength = captureSession.getFocalLength();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getFocalLength call failed. error code: ${err.code}`);
  }
  return focalLength;
}
```

#### getZoomRatioRange(deprecated)

getZoomRatioRange(): Array<number>

Obtains the supported zoom ratio range.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Zoom.getZoomRatioRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoomquery#getzoomratiorange11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| Array<number> | Array containing the minimum and maximum zoom ratios. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getZoomRatioRange(captureSession: camera.CaptureSession): Array<number> {
  let zoomRatioRange: Array<number> = [];
  try {
    zoomRatioRange = captureSession.getZoomRatioRange();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getZoomRatioRange call failed. error code: ${err.code}`);
  }
  return zoomRatioRange;
}
```

#### setZoomRatio(deprecated)

setZoomRatio(zoomRatio: number): void

Sets a zoom ratio, with a maximum precision of two decimal places.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Zoom.setZoomRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoom#setzoomratio11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| zoomRatio | number | Yes | Zoom ratio. The supported zoom ratio range can be obtained by calling [getZoomRatioRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoomquery#getzoomratiorange11). If the value passed in is not within the supported range, the value within the precision range is retained. If the input parameter is null or undefined, it is treated as 0 and the minimum zoom ratio is used. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setZoomRatio(captureSession: camera.CaptureSession, zoomRatioRange: Array<number>): void {
  if (zoomRatioRange === undefined || zoomRatioRange.length <= 0) {
    return;
  }
  let zoomRatio = zoomRatioRange[0];
  try {
    captureSession.setZoomRatio(zoomRatio);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setZoomRatio call failed. error code: ${err.code}`);
  }
}
```

#### getZoomRatio(deprecated)

getZoomRatio(): number

Obtains the zoom ratio in use.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Zoom.getZoomRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoom#getzoomratio11) instead.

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

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getZoomRatio(captureSession: camera.CaptureSession): number {
  const invalidValue: number = -1;
  let zoomRatio: number = invalidValue;
  try {
    zoomRatio = captureSession.getZoomRatio();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getZoomRatio call failed. error code: ${err.code}`);
  }
  return zoomRatio;
}
```

#### isVideoStabilizationModeSupported(deprecated)

isVideoStabilizationModeSupported(vsMode: VideoStabilizationMode): boolean

Checks whether a video stabilization mode is supported.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Stabilization.isVideoStabilizationModeSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-stabilizationquery#isvideostabilizationmodesupported11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| vsMode | [VideoStabilizationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#videostabilizationmode) | Yes | Video stabilization mode. If the input parameter is null or undefined, it is treated as 0 and video stabilization is disabled. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result for the support of the video stabilization mode. **true** if supported, **false** otherwise. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function isVideoStabilizationModeSupported(captureSession: camera.CaptureSession): boolean {
  let isSupported: boolean = false;
  try {
    isSupported = captureSession.isVideoStabilizationModeSupported(camera.VideoStabilizationMode.OFF);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The isVideoStabilizationModeSupported call failed. error code: ${err.code}`);
  }
  return isSupported;
}
```

#### getActiveVideoStabilizationMode(deprecated)

getActiveVideoStabilizationMode(): VideoStabilizationMode

Obtains the video stabilization mode in use.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Stabilization.getActiveVideoStabilizationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-stabilization#getactivevideostabilizationmode11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Return value**

| Type | Description |
| --- | --- |
| [VideoStabilizationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#videostabilizationmode) | Video stabilization mode obtained. If the operation fails, an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode) is returned. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function getActiveVideoStabilizationMode(captureSession: camera.CaptureSession): camera.VideoStabilizationMode | undefined {
  let vsMode: camera.VideoStabilizationMode | undefined = undefined;
  try {
    vsMode = captureSession.getActiveVideoStabilizationMode();
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The getActiveVideoStabilizationMode call failed. error code: ${err.code}`);
  }
  return vsMode;
}
```

#### setVideoStabilizationMode(deprecated)

setVideoStabilizationMode(mode: VideoStabilizationMode): void

Sets a video stabilization mode. Before the setting, call [isVideoStabilizationModeSupported](#isvideostabilizationmodesupporteddeprecated) to check whether the target video stabilization mode is supported.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [Stabilization.setVideoStabilizationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-stabilization#setvideostabilizationmode11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mode | [VideoStabilizationMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#videostabilizationmode) | Yes | Video stabilization mode. If the input parameter is null or undefined, it is treated as 0 and video stabilization is disabled. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400103 | Session not config. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function setVideoStabilizationMode(captureSession: camera.CaptureSession): void {
  try {
    captureSession.setVideoStabilizationMode(camera.VideoStabilizationMode.OFF);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The setVideoStabilizationMode call failed. error code: ${err.code}`);
  }
}
```

#### on('focusStateChange')(deprecated)

on(type: 'focusStateChange', callback: AsyncCallback<FocusState>): void

Subscribes to focus state change events. This API uses an asynchronous callback to return the result.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [VideoSession.on('focusStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession#onfocusstatechange11) instead.

Currently, you cannot use **off()** to unregister the callback in the callback method of **on()**.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'focusStateChange'**. The event can be listened for when a session is created. This event is triggered only when the camera focus state changes in auto focus mode. |
| callback | AsyncCallback<[FocusState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#focusstate)> | Yes | Callback used to return the focus state change. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function registerFocusStateChange(captureSession: camera.CaptureSession): void {
  captureSession.on('focusStateChange', (err: BusinessError, focusState: camera.FocusState) => {
    if (err !== undefined && err.code !== 0) {
      console.error(`Callback Error, errorCode: ${err.code}`);
      return;
    }
    console.info(`Focus state: ${focusState}`);
  });
}
```

#### off('focusStateChange')(deprecated)

off(type: 'focusStateChange', callback?: AsyncCallback<FocusState>): void

Unsubscribes from focus state change events.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [VideoSession.off('focusStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession#offfocusstatechange11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'focusStateChange'**. The event can be listened for when a session is created. |
| callback | AsyncCallback<[FocusState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#focusstate)> | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function unregisterFocusStateChange(captureSession: camera.CaptureSession): void {
  captureSession.off('focusStateChange');
}
```

#### on('error')(deprecated)

on(type: 'error', callback: ErrorCallback): void

Subscribes to CaptureSession error events. This API uses an asynchronous callback to return the result.

Currently, you cannot use **off()** to unregister the callback in the callback method of **on()**.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [VideoSession.on('error')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession#onerror11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'error'**. The event can be listened for when a session is created. This event is triggered and the error message is returned when an error occurs during the calling of a session-related API such as [beginConfig](#beginconfigdeprecated), [commitConfig](#commitconfigdeprecated-1), and [addInput](#addinputdeprecated). |
| callback | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback) | Yes | Callback used to return an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode). |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function registerCaptureSessionError(captureSession: camera.CaptureSession): void {
  captureSession.on('error', (error: BusinessError) => {
    console.error(`Capture session error code: ${error.code}`);
  });
}
```

#### off('error')(deprecated)

off(type: 'error', callback?: ErrorCallback): void

Unsubscribes from CaptureSession error events. This API uses a callback to return the result.

This API is supported since API version 10 and deprecated since API version 11. You are advised to use [VideoSession.off('error')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession#offerror11) instead.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'error'**. The event can be listened for when a session is created. |
| callback | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback) | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function unregisterCaptureSessionError(captureSession: camera.CaptureSession): void {
  captureSession.off('error');
}
```
