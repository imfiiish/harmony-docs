---
title: "Developing the ABR Capability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-abr
fileName: graphics-accelerate-abr
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service"
updated: "2026-12-02 11:47:08"
---
# Developing the ABR Capability

#### Service Process

The following figure shows the main ABR service process based on camera motion perception.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/z0o22ky1SK6JACUJabY9bg/en-us_image_0000002828670043.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=37313E7C666C8B1A39C15B87250E8B7DEF875016E0D1DFFA314C0BD1E58C9E67)

1. A user enters a game scene suitable for the ABR capability.
2. The game app calls the [HMS_ABR_CreateContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_createcontext) API, specifying the graphics API type, to create an ABR context instance.
3. The game app calls the [HMS_ABR_SetTargetFps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_settargetfps) API to initialize the ABR context instance and set the target frame rate. The ABR capability will perceive the GPU load status in real time based on the target frame rate.
4. The game app calls the [HMS_ABR_SetScaleRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_setscalerange) API to initialize the ABR context instance and set the buffer resolution factor range.
5. The game app calls the [HMS_ABR_Activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_activate) API to activate the ABR context instance.
6. The game app calls the [HMS_ABR_UpdateCameraData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_updatecameradata) API, passing camera motion data, including the camera rotation and position information.
7. The game app calls the [HMS_ABR_MarkFrameBuffer_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_markframebuffer_gles) API to mark a buffer before rendering it.
8. The game app executes buffer rendering.
9. The game app draws the UI.
10. The game app sends the frame for display.
11. The user exits the game scene suitable for the ABR capability.
12. The game app calls the [HMS_ABR_DestroyContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_destroycontext) API to destroy the ABR context instance and release memory resources.

#### Development Procedure

The following describes an example of the implementation and API call of each step in the ABR service process based on camera motion perception. For details about the code, see [Graphics Development Sample (ABR)](https://gitcode.com/harmonyos_samples/adaptive-buffer-resolution-samplecode-clientdemo-cpp).

#### Configuring Project Information

Add the following configuration under **module** in the **src/main/module.json5** file:

```
   "metadata": [
     {
       "name": "GraphicsAccelerateKit_ABR",
       "value": "true"
     },
   ],
```

#### Including Header Files

Include the Graphics Accelerate Kit ABR header file **abr_gles.h**.

```
// Include the ABR header file abr_gles.h.
#include <graphics_game_sdk/abr_gles.h>
```

#### Compiling CMakeLists.txt

```
find_library(
    # Sets the name of the path variable.
    abr-lib
    # Specifies the name of the NDK library that you want CMake to locate.
    libabr.so
)
find_library(
    # Sets the name of the path variable.
    GLES-lib
    # Specifies the name of the NDK library that you want CMake to locate.
    GLESv3
)
find_library(
    # Sets the name of the path variable.
    hilog-lib
    # Specifies the name of the NDK library that you want CMake to locate.
    hilog_ndk.z
)

target_link_libraries(entry PUBLIC
    ${abr-lib} ${GLES-lib} ${hilog-lib}
)
```

#### Performing ABR Initialization

When a surface is created for your app, the event callback function **Core::OnSurfaceCreated()** is triggered. Perform the following operations in this function: Create an ABR context instance, set ABR properties, and activate the instance. The ABR context instance is used for managing the entire ABR lifecycle.

1. Call the [HMS_ABR_CreateContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_createcontext) API to create an ABR context instance and specify the graphics API type. If **nullptr** is returned, it indicates that the ABR context instance fails to be created or the current device does not support the ABR function.
  ```
  // Create an ABR context instance and specify the graphics API type.
  ABR_Context *context_ = HMS_ABR_CreateContext(RENDER_API_GLES);
  if (context_ == nullptr) {
        return false;
  }
  ```
2. Call the [HMS_ABR_SetTargetFps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_settargetfps) API to initialize the ABR context instance and set the target frame rate of the ABR capability based on the target frame rate of the game.
  ```
  // Initialize the ABR context instance and set the target frame rate of the ABR capability. For example, if the target frame rate of a game is 120 FPS, set the target frame rate of the ABR capability to 120 FPS.
  ABR_ErrorCode errorCode = HMS_ABR_SetTargetFps(context_, 120);
  if (errorCode != ABR_SUCCESS) {
      GOLOGE("HMS_ABR_SetTargetFps execution failed, error code: %d.", errorCode);
      return false;
  }
  ```
3. Call the [HMS_ABR_SetScaleRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_setscalerange) API to initialize the ABR context instance and set the buffer resolution factor range.
  ```
  // Initialize the ABR context instance and set a proper buffer resolution factor range based on the game resolution and image quality.
  // For example, set a factor of 0.5 to 1.0 times for adaptive buffer resolution adjustment.
  errorCode = HMS_ABR_SetScaleRange(context_, 0.5f, 1.0f);
  if (errorCode != ABR_SUCCESS) {
      GOLOGE("HMS_ABR_SetScaleRange execution failed, error code: %d.", errorCode);
      return false;
  }
  ```
4. Call the [HMS_ABR_Activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_activate) API to activate the ABR context instance.
  ```
  // Activate the ABR context instance.
  errorCode = HMS_ABR_Activate(context_);
  if (errorCode != ABR_SUCCESS) {
      GOLOGE("HMS_ABR_Activate execution failed, error code: %d.", errorCode);
      return false;
  }
  ```

#### Updating Camera Motion Data

In the frame loop, the ABR capability determines the buffer resolution factor based on the camera motion data obtained in real time.

Call the [HMS_ABR_UpdateCameraData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_updatecameradata) API, passing camera motion data, including the camera rotation and position information.

```
// Camera motion data struct. Set the real-time camera motion data of each frame.
ABR_CameraData cameraData;
// Position of each frame.
cameraData.position = static_cast<ABR_Vector3>(camera_.GetPosition());
// Camera rotation angle of each frame. The value range is [0, 360].
cameraData.rotation = static_cast<ABR_Vector3>(camera_.GetRotation());
// Update the camera motion data of each frame.
errorCode = HMS_ABR_UpdateCameraData(context_, &cameraData);
if (errorCode != ABR_SUCCESS) {
    GOLOGE("HMS_ABR_UpdateCameraData execution failed, error code: %d.", errorCode);
    return;
}
```

#### Adaptive Rendering

In the frame loop, the ABR capability performs adaptive rendering on a marked buffer.

1. Select a buffer with high shader cost and bind the buffer before rendering it.
  ```
  FBO fbo{};
  // ...
  // Create a buffer object.
  glGenFramebuffers(1, &fbo.fbo_);
  CheckOpenGLError();
  
  // Bind the buffer.
  glBindFramebuffer(GL_FRAMEBUFFER, fbo.fbo_);
  CheckOpenGLError();
  ```
2. Call the [HMS_ABR_MarkFrameBuffer_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_markframebuffer_gles) API to mark the buffer.
  ```
  // Call the API before buffer rendering. If the operation fails, buffer rendering will not be affected.
  errorCode = HMS_ABR_MarkFrameBuffer_GLES(context_);
  if (errorCode != ABR_SUCCESS) {
      GOLOGE("HMS_ABR_MarkFrameBuffer_GLES execution failed, error code: %d.", errorCode);
      return;
  }
  ```
3. Execute the original rendering process of the buffer.

#### Destroying an ABR Context Instance

When a surface is destroyed, the event callback function **Core::OnSurfaceDestroyed()** is triggered. Destroy an ABR context instance in this function.

Call the [HMS_ABR_DestroyContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_destroycontext) API to destroy an ABR context instance and release memory resources.

```
// Destroy an ABR context instance and release memory resources.
ABR_ErrorCode errorCode = HMS_ABR_DestroyContext(&context_);
predictionPaused_ = (errorCode == ABR_SUCCESS);
if (errorCode != ABR_SUCCESS) {
    GOLOGE("HMS_ABR_DestroyContext execution failed, error code: %d.", errorCode);
    return false;
}
```
