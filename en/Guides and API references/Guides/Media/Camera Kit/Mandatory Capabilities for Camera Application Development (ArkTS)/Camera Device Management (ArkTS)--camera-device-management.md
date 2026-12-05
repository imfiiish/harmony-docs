---
title: "Camera Device Management (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-device-management
fileName: camera-device-management
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Mandatory Capabilities for Camera Application Development (ArkTS)"
updated: "2026-12-02 11:47:31"
---
# Camera Device Management (ArkTS)

Before developing a camera app, you need to create a camera management instance by calling camera APIs.

#### How to Develop

For detailed API descriptions, see [@ohos.multimedia.camera (Camera Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera).

1. Import the camera module, which provides camera-related properties and methods.
  ```
  import { camera } from '@kit.CameraKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  ```
2. Call [getCameraManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-f#cameragetcameramanager) to obtain a CameraManager object.
  For details about how to obtain the context, see [Obtaining the Context of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-usage#obtaining-the-context-of-uiability).
  ```
  getCameraManagerFn(): camera.CameraManager | undefined {
    if (this.cameraManager) {
      return this.cameraManager;
    }
    let cameraManager: camera.CameraManager | undefined = undefined;
    try {
      cameraManager = camera.getCameraManager(GlobalContext.get().getCameraSettingContext());
      console.info(`getCameraManager success: ${cameraManager}`);
    } catch (error) {
      let err = error as BusinessError;
      console.error(`getCameraManager failed, err code: ${err.code}`);
    }
    return cameraManager;
  }
  ```
  If obtaining the object fails, the camera device may be occupied or unusable. If it is occupied, wait until it is released.
3. Obtain the camera list.
  Method 1: Obtain logical cameras. Call [getSupportedCameras](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedcameras) of [CameraManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager) to obtain a list of cameras supported by the device. The list contains all supported camera IDs. If the list is not empty, each ID can be used to create a camera object independently. Otherwise, no camera is available on the device, and subsequent operations cannot be performed.
  A logical camera is a system-defined virtual camera composed of multiple physical cameras. The system handles switching between physical cameras internally, so your application does not need to track these changes. When obtaining the camera list through [getSupportedCameras](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedcameras), use [CameraPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameraposition) to distinguish front and rear cameras.
  ```
  getSupportedCamerasFn(cameraManager: camera.CameraManager): camera.CameraDevice[] {
    let supportedCameras: camera.CameraDevice[] = [];
    try {
      supportedCameras = cameraManager.getSupportedCameras();
    } catch (error) {
      let err = error as BusinessError;
      Logger.error(TAG, `getSupportedCameras failed: ${err.code}`);
    }
    if (supportedCameras != undefined && supportedCameras.length > 0) {
      for (let index = 0; index < supportedCameras.length; index++) {
        console.info(`cameraId : ${supportedCameras[index].cameraId}`);  // Obtain the camera ID.
        console.info(`cameraPosition : ${supportedCameras[index].cameraPosition}`);  // Obtain the camera position.
        console.info(`cameraType : ${supportedCameras[index].cameraType}`);  // Obtain the camera type.
        console.info(`connectionType : ${supportedCameras[index].connectionType}`);  // Obtain the camera connection type.
      }
      return supportedCameras;
    } else {
      console.error(`cameraManager.getSupportedCameras error`);
      return [];
    }
  }
  ```
  Method 2: Obtain physical cameras. Call [getCameraDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getcameradevices23) of [CameraManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager) to obtain a list of cameras supported by the device, and filter for cameras whose [CameraDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#cameradevice).isLogicalCamera property is **false**.
  The properties of physical cameras are distinguished by [CameraType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#cameratype). Select a camera that meets your capture requirements for the scenario.
  ```
  getCameraDevicesFn(cameraManager: camera.CameraManager,
    position: camera.CameraPosition, cameraTypes: camera.CameraType[]): camera.CameraDevice[] {
    let cameraArray: camera.CameraDevice[] = []
    try {
      cameraArray =
        cameraManager.getCameraDevices(position, cameraTypes, camera.ConnectionType.CAMERA_CONNECTION_BUILT_IN);
    } catch (error) {
      let err = error as BusinessError;
      console.error(`getCameraDevices failed, err code: ${err.code}`);
    }
    if (cameraArray != undefined && cameraArray.length > 0) {
      for (let index = 0; index < cameraArray.length; index++) {
        console.info(`cameraId : ${cameraArray[index].cameraId}`);  // Obtain the camera ID.
        console.info(`cameraPosition : ${cameraArray[index].cameraPosition}`);  // Obtain the camera position.
        console.info(`cameraType : ${cameraArray[index].cameraType}`);  // Obtain the camera type.
        console.info(`isLogicalCamera : ${cameraArray[index].isLogicalCamera}`);  // Obtain the camera connection type.
      }
      // Filter out logical cameras and retain only physical cameras.
      cameraArray = cameraArray.filter((item: camera.CameraDevice) => !item.isLogicalCamera);
      return cameraArray;
    } else {
      console.error(`cameraManager.getSupportedCameras error`);
      return [];
    }
  }
  ```

#### Status Listening

During camera application development, you can listen for the camera status, including the appearance of a new camera, removal of a camera, and availability of a camera. The camera ID and camera status are included in the callback function. When a new camera appears, the new camera can be added to the supported camera list.

Register the **cameraStatus** event to receive listening results through the callback. The callback returns a **CameraStatusInfo** parameter. For details about the parameter, see [CameraStatusInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#camerastatusinfo).

```
registerCameraStatusChange(err: BusinessError, cameraStatusInfo: camera.CameraStatusInfo): void {
  // If a camera is connected through a USB cable, the callback function returns the CAMERA_STATUS_APPEAR status.
  if (cameraStatusInfo.status == camera.CameraStatus.CAMERA_STATUS_APPEAR) {
    console.info(`New Camera device appear.`);
  }
  // If the USB connection of the camera is interrupted, the callback function returns the CAMERA_STATUS_DISAPPEAR status.
  if (cameraStatusInfo.status == camera.CameraStatus.CAMERA_STATUS_DISAPPEAR) {
    console.info(`Camera device has been removed.`);
  }
  // If the camera is closed, the callback function returns the CAMERA_STATUS_AVAILABLE status.
  if (cameraStatusInfo.status == camera.CameraStatus.CAMERA_STATUS_AVAILABLE) {
    console.info(`Current Camera is available.`);
  }
  // If the camera is opened or occupied, the callback function returns the CAMERA_STATUS_UNAVAILABLE status.
  if (cameraStatusInfo.status == camera.CameraStatus.CAMERA_STATUS_UNAVAILABLE) {
    console.info(`Current Camera has been occupied.`);
  }
  console.info(`camera: ${cameraStatusInfo.camera.cameraId}`);
  console.info(`status: ${cameraStatusInfo.status}`);
}

/**
 * Listen for camera status changes.
 * @param cameraManager - Camera manager object.
 * @returns No return value.
 */
onCameraStatusChange(cameraManager: camera.CameraManager): void {
  Logger.info(TAG, 'onCameraStatusChange is called');
  try {
    cameraManager.on('cameraStatus', this.registerCameraStatusChange);
  } catch (error) {
    Logger.error(TAG, 'onCameraStatusChange error');
  }
}
```
