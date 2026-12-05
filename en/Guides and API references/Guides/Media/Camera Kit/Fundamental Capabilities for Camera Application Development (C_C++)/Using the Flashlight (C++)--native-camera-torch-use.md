---
title: "Using the Flashlight (C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-torch-use
fileName: native-camera-torch-use
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Fundamental Capabilities for Camera Application Development (C/C++)"
updated: "2026-12-02 11:47:46"
---
# Using the Flashlight (C++)

To use the flashlight mode, you manipulate your device to turn on the flashlight, which then stays on persistently.

When you use the flashlight mode with a camera application, the following situations may occur:

- When the rear camera is used and [Camera_FlashMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-h#camera_flashmode) is set to **off**, the flashlight cannot be turned on.
- When the front camera is used, the flashlight can be turned on and remains steady on.
- When you switch from the front camera to the rear camera, the flashlight will be automatically turned off if it was turned on previously.

#### How to Develop

For detailed API descriptions, refer to [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera).

1. Import the NDK.
  ```
  // Include the NDK header files.
  #include "hilog/log.h"
  #include "ohcamera/camera.h"
  #include "ohcamera/camera_input.h"
  #include "ohcamera/capture_session.h"
  #include "ohcamera/camera_manager.h"
  ```
2. Link the dynamic library in the CMake script.
  ```
  target_link_libraries(entry PUBLIC
      libace_napi.z.so
      libohcamera.so
      libhilog_ndk.z.so
  )
  ```
3. Call [OH_CameraManager_IsTorchSupported()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-manager-h#oh_cameramanager_istorchsupported) to check whether the current device supports the flashlight.
  ```
  bool NDKCamera::IsTorchSupported(Camera_Manager* cameraManager)
  {
      // Check whether the device supports the flashlight.
      bool isTorchSupported = false;
      if (cameraManager == nullptr) {
          OH_LOG_ERROR(LOG_APP, "cameraManager is nullptr.");
          return isTorchSupported;
      }
      Camera_ErrorCode ret = OH_CameraManager_IsTorchSupported(cameraManager, &isTorchSupported);
      if (ret != CAMERA_OK) {
          OH_LOG_ERROR(LOG_APP, "OH_CameraManager_IsTorchSupported failed.");
      }
      if (isTorchSupported) {
          OH_LOG_INFO(LOG_APP, "isTorchSupported success.");
      } else {
          OH_LOG_ERROR(LOG_APP, "isTorchSupported failed.");
      }
      return isTorchSupported;
  }
  ```
4. Call [OH_CameraManager_IsTorchSupportedByTorchMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-manager-h#oh_cameramanager_istorchsupportedbytorchmode) to check whether the current device supports a specific flashlight mode.
  ```
  bool NDKCamera::IsTorchSupportedByTorchMode(Camera_Manager* cameraManager, Camera_TorchMode torchMode)
  {
      bool torchModeSupported = false;
      Camera_ErrorCode ret = OH_CameraManager_IsTorchSupportedByTorchMode(cameraManager, torchMode, &torchModeSupported);
      if (ret != CAMERA_OK) {
          OH_LOG_ERROR(LOG_APP, "OH_CameraManager_IsTorchSupportedByTorchMode failed.");
      }
      if (torchModeSupported) {
          OH_LOG_INFO(LOG_APP, "IsTorchSupportedByTorchMode success.");
      } else {
          OH_LOG_ERROR(LOG_APP, "IsTorchSupportedByTorchMode failed. %{public}d ", ret);
      }
      return torchModeSupported;
  }
  ```
5. Call [OH_CameraManager_SetTorchMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-camera-manager-h#oh_cameramanager_settorchmode) to set the flashlight mode.
  ```
  Camera_ErrorCode NDKCamera::SetTorchMode(Camera_Manager* cameraManager, Camera_TorchMode torchMode)
  {
      // Set the flashlight mode when the specified mode is supported.
      Camera_ErrorCode ret = OH_CameraManager_SetTorchMode(cameraManager, torchMode);
      if (ret != CAMERA_OK) {
          OH_LOG_ERROR(LOG_APP, "OH_CameraManager_SetTorchMode failed. %{public}d ", ret);
      } else {
          OH_LOG_INFO(LOG_APP, "OH_CameraManager_SetTorchMode success.");
      }
      return ret;
  }
  ```

#### Status Listening

During camera application development, you can listen for changes of the flashlight status, including on, off, unavailable, and available, by using the callback function.

Register the **torchStatus** event. The callback returns the listening result and carries the **Camera_TorchStatusInfo** parameter. For details about the parameter, see [Camera_TorchStatusInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera-camera-torchstatusinfo).

```
void TorchStatusCallback(Camera_Manager *cameraManager, Camera_TorchStatusInfo *torchStatus)
{
    OH_LOG_INFO(LOG_APP, "TorchStatusCallback is called! %{public}d", torchStatus->isTorchActive);
}

Camera_ErrorCode NDKCamera::RegisterTorchStatusCallback(void)
{
    OH_LOG_INFO(LOG_APP, "NDKCamera::RegisterTorchStatusCallback start!");
    Camera_ErrorCode ret = OH_CameraManager_RegisterTorchStatusCallback(cameraManager_, TorchStatusCallback);
    if (ret != CAMERA_OK) {
        OH_LOG_INFO(LOG_APP, "NDKCamera::RegisterTorchStatusCallback failed.");
    }
    OH_LOG_INFO(LOG_APP, "NDKCamera::RegisterTorchStatusCallback return with ret code: %{public}d!", ret_);
    return ret;
}
```
