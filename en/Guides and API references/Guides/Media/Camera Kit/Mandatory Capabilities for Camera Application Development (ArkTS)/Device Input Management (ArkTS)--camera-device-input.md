---
title: "Device Input Management (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-device-input
fileName: camera-device-input
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Mandatory Capabilities for Camera Application Development (ArkTS)"
updated: "2026-12-02 11:47:34"
---
# Device Input Management (ArkTS)

Before developing a camera application, you must [request required permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-preparation).

A camera application invokes and controls a camera device to perform basic operations such as preview, photo capture, and video recording.

#### How to Develop

For detailed API descriptions, refer to [@ohos.multimedia.camera (Camera Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera).

1. Import the camera module, which provides camera-related properties and methods.
  ```
  import { camera } from '@kit.CameraKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
  Before any camera device input, you must complete camera management by following the instructions provided in [Camera Device Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-device-management).
2. Call [createCameraInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createcamerainput) in [cameraManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager) to create a camera input stream.
  ```
  /**
   * Create a cameraInput object.
   */
  createCameraInputFn(cameraManager: camera.CameraManager,
    cameraDevice: camera.CameraDevice): camera.CameraInput | undefined {
    console.info(`createCameraInputFn is called.`);
    let cameraInput: camera.CameraInput | undefined = undefined;
    try {
      cameraInput = cameraManager.createCameraInput(cameraDevice);
      console.info(`createCameraInput success`);
    } catch (error) {
      let err = error as BusinessError;
      console.error(`createCameraInput failed: ${err.code}`);
    }
    return cameraInput;
  }
  
  /**
   * Open the camera.
   */
  async cameraInputOpenFn(cameraInput: camera.CameraInput): Promise<boolean> {
    let isOpenSuccess = false;
    try {
      await cameraInput.open();
      isOpenSuccess = true;
      console.info(`open success`);
    } catch (error) {
      let err = error as BusinessError;
      console.error(`open failed : ${err.code}.`);
    }
    return isOpenSuccess;
  }
  ```
3. Call [getSupportedSceneModes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedscenemodes11) to obtain the list of scene modes supported by the current camera device. The list stores all the [SceneMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#scenemode11) supported by the camera device.
  ```
  getSupportedSceneMode(cameraDevice: camera.CameraDevice,
    cameraManager: camera.CameraManager): camera.SceneMode[] {
    // Obtain the list of scene modes supported by the camera device.
    let sceneModeArray: camera.SceneMode[] = cameraManager.getSupportedSceneModes(cameraDevice);
    if (sceneModeArray != undefined && sceneModeArray.length > 0) {
      for (let index = 0; index < sceneModeArray.length; index++) {
        console.info(`Camera SceneMode : ${sceneModeArray[index]}`);
      }
      return sceneModeArray;
    } else {
      console.error(`getSupportedSceneModes error`);
      return [];
    }
  }
  ```
4. Call [getSupportedOutputCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedoutputcapability11) to obtain all output streams supported by the current camera device, such as preview streams, photo streams, and video streams. The supported output streams are listed in the **profile** field in [CameraOutputCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#cameraoutputcapability). Different types of output streams must be added based on the value of [SceneMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-e#scenemode11) specified by the camera device.
  ```
  async getSupportedOutputCapabilityFn(cameraDevice: camera.CameraDevice, cameraManager: camera.CameraManager,
    sceneMode: camera.SceneMode): Promise<camera.CameraOutputCapability | undefined> {
    let cameraOutputCapability: camera.CameraOutputCapability;
    try {
      // Obtain the output stream capability supported by the camera.
      cameraOutputCapability = cameraManager.getSupportedOutputCapability(cameraDevice, sceneMode);
      if (!cameraOutputCapability) {
        console.error(`cameraManager.getSupportedOutputCapability error`);
        return undefined;
      }
      console.info(`outputCapability: ${JSON.stringify(cameraOutputCapability)}`);
      // The following uses the NORMAL_PHOTO mode as an example. You need to add the preview stream and photo stream.
      // The previewProfiles property contains the preview output stream supported by the current device.
      let previewProfilesArray: camera.Profile[] = cameraOutputCapability.previewProfiles;
      if (!previewProfilesArray) {
        console.error(`createOutput previewProfilesArray == null || undefined`);
      }
      // The photoProfiles property contains the photo output stream supported by the current device.
      let photoProfilesArray: camera.Profile[] = cameraOutputCapability.photoProfiles;
      if (!photoProfilesArray) {
        console.error(`createOutput photoProfilesArray == null || undefined`);
      }
      return cameraOutputCapability;
    } catch (error) {
      let err = error as BusinessError;
      console.error(`getSupportedOutputCapability failed, err code: ${err.code}`);
      return undefined;
    }
  }
  ```
