---
title: "Using the Flashlight (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-torch-use
fileName: camera-torch-use
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Fundamental Capabilities for Camera Application Development (ArkTS)"
updated: "2026-12-02 11:47:46"
---
# Using the Flashlight (ArkTS)

To use the flashlight mode, you manipulate your device to turn on the flashlight, which then stays on persistently.

When you use the flashlight mode with a camera application, the following situations may occur:

- When the rear camera is used and [FlashMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#flashmode) is set to off, the flashlight cannot be turned on.
- When the front camera is used, the flashlight can be turned on and remains steady on.
- When you switch from the front camera to the rear camera, the flashlight will be automatically turned off if it was turned on previously.

#### How to Develop

For detailed API descriptions, refer to [@ohos.multimedia.camera (Camera Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera).

1. Import the camera module, which provides camera-related properties and methods.
  ```
  import { camera } from '@kit.CameraKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call [isTorchSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#istorchsupported11) in [CameraManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager) to check whether the current device supports the flashlight.
  ```
  isTorchSupported(cameraManager: camera.CameraManager) : boolean {
    let torchSupport: boolean = false;
    try {
      torchSupport = cameraManager.isTorchSupported();
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to torch. errorCode = ${err.code}`);
    }
    console.info(`Returned with the torch support status:${torchSupport}`);
    return torchSupport;
  }
  ```
3. Call [isTorchModeSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#istorchmodesupported11) in [CameraManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager) to check whether a specific [TorchMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#torchmode11) is supported.
  ```
  isTorchModeSupported(cameraManager: camera.CameraManager, torchMode: camera.TorchMode) : boolean {
    let isTorchModeSupport: boolean = false;
    try {
      isTorchModeSupport = cameraManager.isTorchModeSupported(torchMode);
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to check the torch mode. err code: ${err.code}.`);
    }
    return isTorchModeSupport;
  }
  ```
4. Call [setTorchMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#settorchmode11) in [CameraManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager) to set the flashlight mode, and then [getTorchMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#gettorchmode11) in [CameraManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager) to obtain the flashlight mode in use.
  Before using [getTorchMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#gettorchmode11), register a listener for the flashlight status. For details, see [Status Listening](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-torch-use#status-listening).
  ```
  setTorchMode(cameraManager: camera.CameraManager, torchMode: camera.TorchMode) : void {
    try {
      if (this.isTorchModeSupported(cameraManager, torchMode)) {
        cameraManager.setTorchMode(torchMode);
        let isTorchMode = cameraManager.getTorchMode();
        console.info(`Returned with the torch mode supported mode: ${isTorchMode}`);
      }
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to setTorchMode, err code: ${err.code}.`);
    }
  }
  ```

#### Status Listening

During camera application development, you can listen for the flashlight status, including on, off, unavailable, and available.

Register the **'torchStatusChange'** event and return the listening result through a callback, which carries the **TorchStatusInfo** parameter. For details about the parameter, see [TorchStatusInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#torchstatusinfo11).

```
onTorchStatusChange(cameraManager: camera.CameraManager): void {
  cameraManager.on('torchStatusChange', (err: BusinessError, torchStatusInfo: camera.TorchStatusInfo) => {
    if (err !== undefined && err.code !== 0) {
      console.error(`Callback Error, errorCode: ${err.code}`);
      return;
    }
    console.info(`onTorchStatusChange, isTorchAvailable: ${torchStatusInfo.isTorchAvailable}, isTorchActive: ${torchStatusInfo.
    isTorchActive}, level: ${torchStatusInfo.torchLevel}`);
  });
}
```
