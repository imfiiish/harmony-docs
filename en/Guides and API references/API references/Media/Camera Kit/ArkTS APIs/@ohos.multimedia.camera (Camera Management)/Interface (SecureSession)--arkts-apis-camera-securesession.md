---
title: "Interface (SecureSession)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-securesession
fileName: arkts-apis-camera-securesession
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:43"
---
# Interface (SecureSession)

**SecureSession** inherits from [Session](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session), [Flash](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-flash), [AutoExposure](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposure), [WhiteBalance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-whitebalance), [Focus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-focus), and [Zoom](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoom).

It implements a secure session, which provides operations on the flash, exposure, white balance, focus, and zoom.

Before creating a secure mode session, you need to call [getSupportedSceneModes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedscenemodes11) to obtain the modes supported by the current camera and check whether the secure mode session is supported.

You can call [createSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createsession11) with [SceneMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#scenemode11) set to **SECURE_PHOTO** to create a session in secure mode. The secure mode is designed for applications with high security requirements, such as facial recognition systems and banking services. It must be used together with the Device Security Kit to support service scenarios where both standard preview streams and security streams are output.For details, see [Secure Mode Camera](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-secure-photo).

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 12.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### addSecureOutput12+

addSecureOutput(previewOutput: PreviewOutput): void

Marks a [PreviewOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-previewoutput) stream as secure output.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| previewOutput | [PreviewOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-previewoutput) | Yes | Preview output stream. An error code is returned if the input parameter is invalid. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400101 | Parameter missing or parameter type incorrect. |
| 7400102 | Operation not allowed. |
| 7400103 | Session not config. Applicable versions: 12-17 |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function addSecureOutput(session: camera.SecureSession, previewOutput: camera.PreviewOutput): void {
  try {
    session.addSecureOutput(previewOutput);
  } catch (error) {
    // If the operation fails, error.code is returned and processed.
    let err = error as BusinessError;
    console.error(`The addSecureOutput call failed. error code: ${err.code}`);
  }
}
```

#### on('error')12+

on(type: 'error', callback: ErrorCallback): void

Subscribes to SecureSession error events. This API uses an asynchronous callback to return the result.

Currently, you cannot use **off()** to unregister the callback in the callback method of **on()**.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'error'**. The event can be listened for when a session is created. This event is triggered and the error message is returned when an error occurs during the calling of a session-related API such as [beginConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#beginconfig11), [commitConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#commitconfig11-1), and [addInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#addinput11). |
| callback | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback) | Yes | Callback used to return an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode). |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function callback(err: BusinessError): void {
  console.error(`Video session error code: ${err.code}`);
}

function registerSessionError(secureSession: camera.SecureSession): void {
  secureSession.on('error', callback);
}
```

#### off('error')12+

off(type: 'error', callback?: ErrorCallback): void

Unsubscribes from SecureSession error events.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'error'**. The event can be listened for when a session is created. |
| callback | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback) | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function unregisterSessionError(secureSession: camera.SecureSession): void {
  secureSession.off('error');
}
```

#### on('focusStateChange')12+

on(type: 'focusStateChange', callback: AsyncCallback<FocusState>): void

Subscribes to focus state change events. This API uses an asynchronous callback to return the result.

Currently, you cannot use **off()** to unregister the callback in the callback method of **on()**.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'focusStateChange'**. The event can be listened for when a session is created. This event is triggered only when the camera focus state changes in auto focus mode. |
| callback | AsyncCallback<[FocusState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#focusstate)> | Yes | Callback used to return the focus state change. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function callback(err: BusinessError, focusState: camera.FocusState): void {
  if (err !== undefined && err.code !== 0) {
    console.error(`Callback Error, errorCode: ${err.code}`);
    return;
  }
  console.info(`Focus state: ${focusState}`);
}

function registerFocusStateChange(secureSession: camera.SecureSession): void {
  secureSession.on('focusStateChange', callback);
}
```

#### off('focusStateChange')12+

off(type: 'focusStateChange', callback?: AsyncCallback<FocusState>): void

Unsubscribes from focus state change events.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'focusStateChange'**. The event can be listened for when a session is created. |
| callback | AsyncCallback<[FocusState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#focusstate)> | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function unregisterFocusStateChange(secureSession: camera.SecureSession): void {
  secureSession.off('focusStateChange');
}
```
