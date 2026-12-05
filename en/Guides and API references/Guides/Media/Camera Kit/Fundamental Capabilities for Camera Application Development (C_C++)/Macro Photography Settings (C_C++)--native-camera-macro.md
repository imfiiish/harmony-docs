---
title: "Macro Photography Settings (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-macro
fileName: native-camera-macro
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Fundamental Capabilities for Camera Application Development (C/C++)"
updated: "2026-12-02 11:47:48"
---
# Macro Photography Settings (C/C++)

Starting from API version 19, you can configure macro photography. This feature allows the camera to focus closely and capture detailed images of small objects through optimized optical design and algorithms.

#### How to Develop

For detailed API descriptions, refer to [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera).

1. Import the NDK.
  ```
  #include <cstdint>
  #include <native_buffer/buffer_common.h>
  #include <unistd.h>
  #include <string>
  #include <thread>
  #include <cstdio>
  #include <fcntl.h>
  #include <map>
  #include <vector>
  #include <native_buffer/native_buffer.h>
  #include "iostream"
  #include "mutex"
  
  #include "hilog/log.h"
  #include "ohcamera/camera.h"
  #include "ohcamera/camera_input.h"
  #include "ohcamera/capture_session.h"
  #include "ohcamera/photo_output.h"
  #include "ohcamera/preview_output.h"
  #include "ohcamera/video_output.h"
  #include "napi/native_api.h"
  #include "ohcamera/camera_manager.h"
  #include "ohcamera/camera_device.h"
  #include <window_manager/oh_display_info.h>
  #include <window_manager/oh_display_manager.h>
  
  namespace OHOS_CAMERA_SAMPLE {
  class NDKCamera {
    public:
      struct CameraBuildingConfig {
          char *str;
          uint32_t focusMode;
          uint32_t cameraDeviceIndex;
          bool isVideo;
          bool isHdr;
          char *videoId;
      };
      ~NDKCamera();
      explicit NDKCamera(CameraBuildingConfig config);
      // ...
  };
  } // namespace OHOS_CAMERA_SAMPLE
  ```
2. Link the dynamic libraries in the CMake script.
  ```
  target_link_libraries(entry PUBLIC
      libace_napi.z.so
      libohcamera.so
      libhilog_ndk.z.so
  )
  ```
3. Call [OH_CaptureSession_IsMacroSupported()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-capture-session-h#oh_capturesession_ismacrosupported) to check whether the current device supports macro photography.
  ```
  bool NDKCamera::IsMacroSupported(Camera_CaptureSession* captureSession)
  {
      // Check whether the device supports macro capability.
      bool isMacroSupported = false;
      if (captureSession == nullptr) {
          OH_LOG_ERROR(LOG_APP, "IsMacroSupported: session is nullptr.");
          return isMacroSupported;
      }
      Camera_ErrorCode ret = OH_CaptureSession_IsMacroSupported(captureSession, &isMacroSupported);
      if (ret != CAMERA_OK) {
          OH_LOG_ERROR(LOG_APP, "OH_CaptureSession_IsMacroSupported failed.");
      }
      if (isMacroSupported) {
          OH_LOG_INFO(LOG_APP, "support macro capability.");
      } else {
          OH_LOG_ERROR(LOG_APP, "No support macro capability.");
      }
      return isMacroSupported;
  }
  ```
4. Call [OH_CaptureSession_EnableMacro()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-capture-session-h#oh_capturesession_enablemacro) to enable or disable macro photography.
  ```
  void NDKCamera::EnableMacro(bool isMacro)
  {
      OH_LOG_INFO(LOG_APP, "EnableMacro: isMacro is %{public}d", isMacro);
      if (IsMacroSupported(captureSession_)) {
          Camera_ErrorCode ret = OH_CaptureSession_EnableMacro(captureSession_, isMacro);
          if (ret != CAMERA_OK) {
              OH_LOG_ERROR(LOG_APP, "OH_CaptureSession_EnableMacro failed.");
          }
      }
  }
  ```

#### Status Listening

Starting from API version 20, you can listen for macro photography status changes.

Call [OH_CaptureSession_RegisterMacroStatusChangeCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-capture-session-h#oh_capturesession_registermacrostatuschangecallback) to register a callback for listening.

```
void MacroStatusCallback(Camera_CaptureSession *captureSession, bool isMacroDetected)
{
    OH_LOG_INFO(LOG_APP, "MacroStatusCallback isMacro: %{public}d", isMacroDetected);
}

// Register the macro status change callback.
Camera_ErrorCode NDKCamera::RegisterMacroStatusCallback()
{
    Camera_ErrorCode ret = OH_CaptureSession_RegisterMacroStatusChangeCallback(captureSession_, MacroStatusCallback);
    if (ret != CAMERA_OK) {
        OH_LOG_ERROR(LOG_APP, "OH_CaptureSession_RegisterMacroStatusChangeCallback failed.");
    }
    return ret;
}

// Unregister the macro status change callback.
Camera_ErrorCode NDKCamera::UnregisterMacroStatusCallback()
{
    Camera_ErrorCode ret = OH_CaptureSession_UnregisterMacroStatusChangeCallback(captureSession_, MacroStatusCallback);
    if (ret != CAMERA_OK) {
        OH_LOG_ERROR(LOG_APP, "OH_CaptureSession_UnregisterMacroStatusChangeCallback failed.");
    }
    return ret;
}
```
