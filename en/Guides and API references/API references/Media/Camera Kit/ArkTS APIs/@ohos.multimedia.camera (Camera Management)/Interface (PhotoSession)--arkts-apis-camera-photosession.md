---
title: "Interface (PhotoSession)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-photosession
fileName: arkts-apis-camera-photosession
lang: en
section: "Guides and API references > API references > Media > Camera Kit > ArkTS APIs > @ohos.multimedia.camera (Camera Management)"
updated: "2026-12-02 11:54:42"
---
# Interface (PhotoSession)

**PhotoSession** inherits from [Session](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session), [Flash](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-flash), [AutoExposure](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autoexposure), [WhiteBalance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-whitebalance), [Focus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-focus), [Zoom](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-zoom), [ColorManagement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-colormanagement), [AutoDeviceSwitch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autodeviceswitch), [Macro](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-macro), [ManualExposure](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-manualexposure), [ManualFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-manualfocus), [ManualIso](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-manualiso), [OIS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-ois), and [Aperture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-aperture).

It implements a photo session, which provides operations on the flash, exposure, white balance, focus, zoom, color space, macro mode, manual exposure, manual focus, manual ISO setting, optical image stabilization (OIS), and aperture.

**PhotoSession** is provided for the default photo mode. It is used to take standard photos. It supports multiple photo formats and resolutions, which are suitable for most daily photo capture scenarios.

Before creating a photo mode session, use [getSupportedSceneModes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedscenemodes11) to obtain the modes supported by the current camera to determine whether a photo mode session is supported.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 11.

#### Modules to Import

```
import { camera } from '@kit.CameraKit';
```

#### canPreconfig12+

canPreconfig(preconfigType: PreconfigType, preconfigRatio?: PreconfigRatio): boolean

Checks whether this session supports a preconfigured resolution.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| preconfigType | [PreconfigType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#preconfigtype12) | Yes | Resolution type. |
| preconfigRatio | [PreconfigRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#preconfigratio12) | No | Aspect ratio. The default value is 4:3. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether a preconfigured resolution is supported. **true** if supported, **false** otherwise. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function testCanPreconfig(photoSession: camera.PhotoSession, preconfigType: camera.PreconfigType,
  preconfigRatio: camera.PreconfigRatio): void {
  try {
    let result = photoSession.canPreconfig(preconfigType, preconfigRatio);
    console.info(`canPreconfig ${preconfigType} ${preconfigRatio} result is : ${result}`);
  } catch (error) {
    let err = error as BusinessError;
    console.error(`The canPreconfig call failed. error code: ${err.code}`);
  }
}
```

#### preconfig12+

preconfig(preconfigType: PreconfigType, preconfigRatio?: PreconfigRatio): void

Preconfigures this session.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| preconfigType | [PreconfigType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#preconfigtype12) | Yes | Resolution type. |
| preconfigRatio | [PreconfigRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#preconfigratio12) | No | Aspect ratio. The default value is 4:3. |

**Error codes**

For details about the error codes, see [Camera Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-camera).

| ID | Error Message |
| --- | --- |
| 7400201 | Camera service fatal error. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function testPreconfig(photoSession: camera.PhotoSession, preconfigType: camera.PreconfigType,
  preconfigRatio: camera.PreconfigRatio): void {
  try {
    photoSession.preconfig(preconfigType, preconfigRatio);
    console.info(`preconfig success preconfigType: ${preconfigType}, preconfigRatio: ${preconfigRatio}`);
  } catch (error) {
    let err = error as BusinessError;
    console.error(`The preconfig call failed. error code: ${err.code}`);
  }
}
```

#### on('error')11+

on(type: 'error', callback: ErrorCallback): void

Subscribes to **PhotoSession** error events. This API uses an asynchronous callback to return the result.

Currently, you cannot use **off()** to unregister the callback in the callback method of **on()**.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'error'**. The event can be listened for when a session is created. This event is triggered and the error message is returned when an error occurs during the calling of a session-related API such as [beginConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#beginconfig11), [commitConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#commitconfig11), and [addInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#addinput11). |
| callback | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback) | Yes | Callback used to return an error code defined in [CameraErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraerrorcode). |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function callback(err: BusinessError): void {
  console.error(`Photo session error code: ${err.code}`);
}

function registerSessionError(photoSession: camera.PhotoSession): void {
  photoSession.on('error', callback);
}
```

#### off('error')11+

off(type: 'error', callback?: ErrorCallback): void

Unsubscribes from **PhotoSession** error events. This API uses a callback to return the result.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'error'**. The event can be listened for when a session is created. |
| callback | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback) | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function unregisterSessionError(photoSession: camera.PhotoSession): void {
  photoSession.off('error');
}
```

#### on('focusStateChange')11+

on(type: 'focusStateChange', callback: AsyncCallback<FocusState>): void

Subscribes to focus state change events. This API uses an asynchronous callback to return the result.

Currently, you cannot use **off()** to unregister the callback in the callback method of **on()**.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'focusStateChange'**. The event can be listened for when a session is created. This event is triggered only when the camera focus state changes in autofocus mode. |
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

function registerFocusStateChange(photoSession: camera.PhotoSession): void {
  photoSession.on('focusStateChange', callback);
}
```

#### off('focusStateChange')11+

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
function unregisterFocusStateChange(photoSession: camera.PhotoSession): void {
  photoSession.off('focusStateChange');
}
```

#### on('smoothZoomInfoAvailable')11+

on(type: 'smoothZoomInfoAvailable', callback: AsyncCallback<SmoothZoomInfo>): void

Subscribes to smooth zoom state change events. This API uses an asynchronous callback to return the result.

Currently, you cannot use **off()** to unregister the callback in the callback method of **on()**.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'smoothZoomInfoAvailable'**. The event can be listened for when a session is created. |
| callback | AsyncCallback<[SmoothZoomInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#smoothzoominfo11)> | Yes | Callback used to return the smooth zoom state change. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function callback(err: BusinessError, smoothZoomInfo: camera.SmoothZoomInfo): void {
  if (err !== undefined && err.code !== 0) {
    console.error(`Callback Error, errorCode: ${err.code}`);
    return;
  }
  console.info(`The duration of smooth zoom: ${smoothZoomInfo.duration}`);
}

function registerSmoothZoomInfo(photoSession: camera.PhotoSession): void {
  photoSession.on('smoothZoomInfoAvailable', callback);
}
```

#### off('smoothZoomInfoAvailable')11+

off(type: 'smoothZoomInfoAvailable', callback?: AsyncCallback<SmoothZoomInfo>): void

Unsubscribes from smooth zoom state change events.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'smoothZoomInfoAvailable'**. The event can be listened for when a session is created. |
| callback | AsyncCallback<[SmoothZoomInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#smoothzoominfo11)> | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function unregisterSmoothZoomInfo(photoSession: camera.PhotoSession): void {
  photoSession.off('smoothZoomInfoAvailable');
}
```

#### on('autoDeviceSwitchStatusChange')13+

on(type: 'autoDeviceSwitchStatusChange', callback: AsyncCallback<AutoDeviceSwitchStatus>): void

Subscribes to automatic camera switch status change events. This API uses an asynchronous callback to return the result.

You can first use [isAutoDeviceSwitchSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autodeviceswitchquery#isautodeviceswitchsupported13) to obtain whether the current device supports automatic lens switching.

Currently, you cannot use **off()** to unregister the callback in the callback method of **on()**.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'autoDeviceSwitchStatusChange'**. The event can be listened for when a session is created. |
| callback | AsyncCallback<[AutoDeviceSwitchStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#autodeviceswitchstatus13)> | Yes | Callback function, which is used to obtain the status of automatic camera switch. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function callback(err: BusinessError, autoDeviceSwitchStatus: camera.AutoDeviceSwitchStatus): void {
  if (err !== undefined && err.code !== 0) {
    console.error(`Callback Error, errorCode: ${err.code}`);
    return;
  }
  console.info(`isDeviceSwitched: ${autoDeviceSwitchStatus.isDeviceSwitched}, isDeviceCapabilityChanged: ${autoDeviceSwitchStatus.isDeviceCapabilityChanged}`);
}

function registerAutoDeviceSwitchStatus(photoSession: camera.PhotoSession): void {
  if (photoSession.isAutoDeviceSwitchSupported()) {
    photoSession.on('autoDeviceSwitchStatusChange', callback);
  }
}
```

#### off('autoDeviceSwitchStatusChange')13+

off(type: 'autoDeviceSwitchStatusChange', callback?: AsyncCallback<AutoDeviceSwitchStatus>): void

Unsubscribes from automatic camera switch status change events.

You can first use [isAutoDeviceSwitchSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-autodeviceswitchquery#isautodeviceswitchsupported13) to obtain whether the current device supports automatic lens switching.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'autoDeviceSwitchStatusChange'**. The event can be listened for when a session is created. |
| callback | AsyncCallback<[AutoDeviceSwitchStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#autodeviceswitchstatus13)> | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function unregisterAutoDeviceSwitchStatus(photoSession: camera.PhotoSession): void {
  if (photoSession.isAutoDeviceSwitchSupported()) {
    photoSession.off('autoDeviceSwitchStatusChange');
  }
}
```

#### on('systemPressureLevelChange')20+

on(type: 'systemPressureLevelChange', callback: AsyncCallback<SystemPressureLevel>): void

Subscribes to system pressure level change events. This API uses an asynchronous callback to return the result.

Currently, you cannot use **off()** to unregister the callback in the callback method of **on()**.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'systemPressureLevelChange'**. The event can be listened for when a session is created. |
| callback | AsyncCallback<[SystemPressureLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#systempressurelevel20)> | Yes | Callback used to return the current system pressure level. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function callback(err: BusinessError, systemPressureLevel: camera.SystemPressureLevel): void {
  if (err !== undefined && err.code !== 0) {
    console.error(`Callback Error, errorCode: ${err.code}`);
    return;
  }
  console.info(`systemPressureLevel: ${systemPressureLevel}`);
}

function registerSystemPressureLevelChangeCallback(photoSession: camera.PhotoSession): void {
    photoSession.on('systemPressureLevelChange', callback);
}
```

#### off('systemPressureLevelChange')20+

off(type: 'systemPressureLevelChange', callback?: AsyncCallback<SystemPressureLevel>): void

Unsubscribes from system pressure level change events.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'systemPressureLevelChange'**. The event can be listened for when a session is created. |
| callback | AsyncCallback<[SystemPressureLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#systempressurelevel20)> | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function unregisterSystemPressureLevelChangeCallback(photoSession: camera.PhotoSession): void {
  photoSession.off('systemPressureLevelChange');
}
```

#### on('macroStatusChanged')20+

on(type: 'macroStatusChanged', callback: AsyncCallback<boolean>): void

Subscribes to macro state change events. This API uses an asynchronous callback to return the result.

Before listening, you can use [isMacroSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-macroquery#ismacrosupported19) to check whether macro capability is supported.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'macroStatusChanged'**. The event can be listened for when a session is created. |
| callback | AsyncCallback<boolean> | Yes | Callback used to return the macro state. **true** if enabled, **false** otherwise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

function callback(err: BusinessError, macroStatus: boolean): void {
  if (err !== undefined && err.code !== 0) {
    console.error(`Callback Error, errorCode: ${err.code}`);
    return;
  }
  console.info(`Macro state: ${macroStatus}`);
}

function registerMacroStatusChanged(photoSession: camera.PhotoSession): void {
  if (photoSession.isMacroSupported()) {
    photoSession.on('macroStatusChanged', callback);
  }
}
```

#### off('macroStatusChanged')20+

off(type: 'macroStatusChanged', callback?: AsyncCallback<boolean>): void

Unsubscribes from macro state change events.

You can use [isMacroSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-macroquery#ismacrosupported19) to query whether macro capability is supported.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'macroStatusChanged'**. The event can be listened for when a session is created. |
| callback | AsyncCallback<boolean> | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function unregisterMacroStatusChanged(photoSession: camera.PhotoSession): void {
  if (photoSession.isMacroSupported()) {
    photoSession.off('macroStatusChanged');
  }
}
```

#### onIsoInfoChange24+

onIsoInfoChange(callback: Callback<IsoInfo>): void

Subscribes to ISO information change events.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[IsoInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#isoinfo22)> | Yes | Callback used to obtain the ISO information. |

**Example**

```
function onIsoInfoChange(photoSession: camera.PhotoSession): void {
  photoSession.onIsoInfoChange((isoInfo: camera.IsoInfo) => {
    console.info(`ISO info changed, iso: ${isoInfo.iso}`);
  });
}
```

#### offIsoInfoChange24+

offIsoInfoChange(callback?: Callback<IsoInfo>): void

Unsubscribes from ISO information change events.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[IsoInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#isoinfo22)> | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function offIsoInfoChange(photoSession: camera.PhotoSession): void {
  photoSession.offIsoInfoChange();
}
```

#### onExposureInfoChange24+

onExposureInfoChange(callback: Callback<ExposureInfo>): void

Subscribes to exposure information change events. After the exposure parameters are modified, the system returns the updated exposure information. This API uses an asynchronous callback to return the result.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[ExposureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#exposureinfo24)> | Yes | Callback used to obtain the exposure information. |

**Example**

```
function onExposureInfoChange(photoSession: camera.PhotoSession): void {
  photoSession.onExposureInfoChange((exposureInfo: camera.ExposureInfo) => {
    console.info(`Exposure info changed, exposureTime: ${exposureInfo.exposureTime}`);
  });
}
```

#### offExposureInfoChange24+

offExposureInfoChange(callback?: Callback<ExposureInfo>): void

Unsubscribes from exposure information change events. If you have subscribed to exposure information change events, cancel the subscription before releasing the camera object. This API uses an asynchronous callback to return the result.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 24.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[ExposureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#exposureinfo24)> | No | Callback used to return the result. If this parameter is specified, the subscription to the specified event with the specified callback is canceled. (The callback object cannot be an anonymous function.) Otherwise, the subscriptions to the specified event with all the callbacks are canceled. |

**Example**

```
function offExposureInfoChange(photoSession: camera.PhotoSession): void {
  photoSession.offExposureInfoChange();
}
```

#### onCameraSwitchRequest

onCameraSwitchRequest(callback: Callback<CameraDevice>): void

Subscribes to the camera switch request event.

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[CameraDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#cameradevice)> | Yes | Callback used to return the target camera device. |

**Example**

```
function onCameraSwitchRequest(photoSession: camera.PhotoSession): void {
  photoSession.onCameraSwitchRequest((cameraDevice: camera.CameraDevice) => {
    console.info(`Camera switch request to cameraId: ${cameraDevice.cameraId}`);
  });
}
```

#### offCameraSwitchRequest

offCameraSwitchRequest(callback?: Callback<CameraDevice>): void

Unsubscribes from the camera switch request event.

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.Multimedia.Camera.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[CameraDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#cameradevice)> | No | Callback used to return the result. If this parameter is specified, the callback specified by this parameter is unregistered. (The callback object cannot be an anonymous function.) Otherwise, all callbacks are unregistered. |

**Example**

```
function offCameraSwitchRequest(photoSession: camera.PhotoSession): void {
  photoSession.offCameraSwitchRequest();
}
```
