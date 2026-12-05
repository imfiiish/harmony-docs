---
title: "Developing the OpenGTX Capability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-opengtx
fileName: graphics-accelerate-opengtx
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service"
updated: "2026-12-02 11:47:08"
---
# Developing the OpenGTX Capability

#### Overview

OpenGTX is an open entry of GPU Turbo X. It enables the LTPO game acceleration solution to achieve a dynamic frame rate or refresh rate based on key information provided by game apps. It can help you create an ultimate game experience with high image quality, high smoothness, and low power consumption. The LTPO technology can dynamically adjust the frame rate or refresh rate of a game and the SoC/DDR frequency of a device based on the game rendering status, game scene, device status, and other key information perceived in real time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/Q_1mbkOLTkuJJ8f2rLdqoQ/en-us_image_0000002800270156.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB2DEED85CD2875800BE95EFED749E2343E7110CB51FAB57668A074F115AC3C8)

#### Service Process

The following figure shows the main LTPO service process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/QHeucQWeStu46a6SKN-2uA/en-us_image_0000002800110222.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=551542143F057CF52A1332603F4228B7AFFE08FF192E2E7D4564607FED2F2257)

1. A user enters a game.
2. The game app calls the [HMS_OpenGTX_CreateContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_createcontext) API to create an OpenGTX context instance.
3. The game app calls the [HMS_OpenGTX_SetConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_setconfiguration) API to set the instance properties, including the LTPO mode, target frame rate, package name, game type, resolution, and game key threads.
4. The game app calls the [HMS_OpenGTX_Activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_activate) API to activate the OpenGTX context instance.
5. After game scene switchover, call the [HMS_OpenGTX_DispatchGameSceneInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_dispatchgamesceneinfo) API to send game scene information, including the scene type, specified frame rate, frame rate range, and current resolution.
6. The game app calls the [HMS_OpenGTX_DispatchFrameRenderInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_dispatchframerenderinfo) API before the rendering of each frame to send game frame rendering information, including the position and Euler angle of the main camera.
7. If the network latency level changes before each frame is rendered, the game app calls the [HMS_OpenGTX_DispatchNetworkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_dispatchnetworkinfo) API to send the game's network information, including the server IP address and network latency.
8. The game app draws a frame.
9. The game app sends the frame for display.
10. At the end of each frame, the OpenGTX notifies the user device of the frame rate and SoC/DDR frequency to be used.
11. The user exits the game.
12. The game app calls the [HMS_OpenGTX_DestroyContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_destroycontext) API to destroy the OpenGTX context instance and release memory resources.

#### Development Procedure

The following describes an example of the implementation and API call of each step in the OpenGTX service process. For details about the code, see [OpenGTX Sample](https://gitcode.com/harmonyos_samples/open-gtx-samplecode-clientdemo-cpp).

#### Configuring Project Information

Add the following configuration under **module** in the **src/main/module.json5** file:

```
"metadata": [
  {
    "name": "GraphicsAccelerateKit_LTPO",
    "value": "true"
  }
],
```

#### Including Header Files

Include the Graphics Accelerate Kit OpenGTX header file **opengtx_base.h**.

```
// Include the OpenGTX header file opengtx_base.h.
#include <graphics_game_sdk/opengtx_base.h>
```

#### Compiling CMakeLists.txt

```
find_library(
    # Sets the name of the path variable.
    opengtx-lib
    # Specifies the name of the NDK library that you want CMake to locate.
    libopengtx.so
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
    ${opengtx-lib} ${GLES-lib} ${hilog-lib}
)
```

#### Performing OpenGTX Initialization

When a surface is created for your app, the event callback function **Core::OnSurfaceCreated()** is triggered. Perform the following operations in this function: Create an OpenGTX context instance, set OpenGTX properties, and activate the instance. The OpenGTX context instance is used for managing the entire OpenGTX lifecycle.

1. Call the [HMS_OpenGTX_CreateContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_createcontext) API to create an OpenGTX context instance. If **nullptr** is returned, it indicates that the OpenGTX context instance fails to be created or the current device does not support the OpenGTX function.
  ```
  // Create an OpenGTX context instance.
  OpenGTX_Context *contextGtx_ = HMS_OpenGTX_CreateContext(nullptr);
  if (contextGtx_ == nullptr) {
      return false;
  }
  ```
2. Call the [HMS_OpenGTX_SetConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_setconfiguration) API to set the instance properties, including the LTPO mode, target frame rate, package name, game type, resolution, and game key threads.
  ```
  // Initialize the error code of OpenGTX API calls.
  OpenGTX_ErrorCode errorCode = OPENGTX_SUCCESS;
  // Struct for setting OpenGTX properties.
  OpenGTX_ConfigDescription config;
  // LTPO mode.
  config.mode = SCENE_MODE;
  // Target frame rate of the game.
  config.targetFPS = OGBT_TARGET_FPS_90;
  // Game package name.
  config.packageName = OGBT_PACKAGE_NAME.data();
  // Game version.
  config.appVersion = OGBT_APP_VERSION.data();
  // Engine type.
  config.engineType = OTHERS_ENGINE;
  // Engine version.
  config.engineVersion = OGBT_ENGINE_VERSION.data();
  // Game type.
  config.gameType = MOBA;
  // Highest image quality level of the game.
  config.pictureQualityMaxLevel = UHD;
  // Maximum resolution of the game.
  config.resolutionMaxValue = OpenGTX_ResolutionValue { OGBT_RES_HEIGHT, OGBT_RES_WIDTH};
  // Game logic thread.
  config.gameMainThreadId = OGBT_GAME_MAIN_THREAD_ID;
  // Game rendering thread.
  config.gameRenderThreadId = OGBT_GAME_RENDER_THREAD_ID;
  // Other key threads for game running.
  config.gameKeyThreadIds[0] = OGBT_GAME_DEFAULT_THREAD_ID;
  config.gameKeyThreadIds[1] = OGBT_GAME_DEFAULT_THREAD_ID;
  config.gameKeyThreadIds[2] = OGBT_GAME_DEFAULT_THREAD_ID;
  config.gameKeyThreadIds[3] = OGBT_GAME_DEFAULT_THREAD_ID;
  config.gameKeyThreadIds[4] = OGBT_GAME_DEFAULT_THREAD_ID;
  // Indicates whether the game graphics API is Vulkan.
  config.vulkanSupport = true;
  // Initialize the OpenGTX context instance and set OpenGTX properties.
  errorCode = HMS_OpenGTX_SetConfiguration(contextGtx_, &config);
  if (errorCode != OPENGTX_SUCCESS) {
      GOLOGE("HMS_OpenGTX_SetConfiguration execution failed, error code: %d.", errorCode);
      return false;
  }
  ```
3. Call the [HMS_OpenGTX_Activate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_activate) API to activate the OpenGTX context instance.
  ```
  // Activate the OpenGTX context instance.
  errorCode = HMS_OpenGTX_Activate(contextGtx_);
  if (errorCode != OPENGTX_SUCCESS) {
      GOLOGE("HMS_OpenGTX_Activate execution failed, error code: %d.", errorCode);
      return false;
  }
  ```
4. Call the [HMS_OpenGTX_Deactivate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_deactivate) API to deactivate the OpenGTX context instance. (Call this API when you need to disable the OpenGTX function. After deactivation, calling APIs such as [HMS_OpenGTX_DispatchGameSceneInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_dispatchgamesceneinfo) will not take effect.)
  ```
  // Deactivate the OpenGTX context instance.
  errorCode = HMS_OpenGTX_Deactivate(contextGtx_);
  if (errorCode != OPENGTX_SUCCESS) {
      GOLOGE("HMS_OpenGTX_Deactivate execution failed, error code: %d.", errorCode);
  }
  ```

#### Updating OpenGTX Key Information

1. After game scene switchover, call the [HMS_OpenGTX_DispatchGameSceneInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_dispatchgamesceneinfo) API to send game scene information, including the scene type, specified frame rate, frame rate range, and current resolution.
  ```
  // Struct of the OpenGTX game scene information.
  OpenGTX_GameSceneInfo gameSceneInfo;
  // Game scene type ID.
  gameSceneInfo.sceneID = OTHERS_SCENE;
  // Game scene description.
  gameSceneInfo.description = OGBT_DESCRIPTION.data();
  // Recommended frame rate for a game scene.
  gameSceneInfo.recommendFPS = OGBT_RECOMMEND_FPS;
  // Minimum frame rate for a game scene.
  gameSceneInfo.minFPS = OGBT_MIN_FPS;
  // Maximum frame rate for a game scene.
  gameSceneInfo.maxFPS = OGBT_MAX_FPS;
  // Screen resolution height.
  gameSceneInfo.resolutionCurValue.height = OGBT_RES_HEIGHT;
  // Screen resolution width.
  gameSceneInfo.resolutionCurValue.width = OGBT_RES_WIDTH;
  // OpenGTX receives game scene information.
  errorCode = HMS_OpenGTX_DispatchGameSceneInfo(contextGtx_, &gameSceneInfo);
  if (errorCode != OPENGTX_SUCCESS) {
      GOLOGE("HMS_OpenGTX_DispatchGameSceneInfo execution failed, error code: %d.", errorCode);
      return false;
  }
  ```
2. Call the [HMS_OpenGTX_DispatchFrameRenderInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_dispatchframerenderinfo) API before the rendering of each frame to send game frame rendering information, including the position and Euler angle of the main camera.
  ```
  // Struct of the OpenGTX game frame rendering information.
  OpenGTX_FrameRenderInfo frameRenderInfo;
  // Position of the main camera.
  frameRenderInfo.mainCameraPosition = {0.0f, 0.0f, 0.0f};
  // Euler angle of the main camera.
  frameRenderInfo.mainCameraRotate = {0.0f, 0.0f, 0.0f};
  // OpenGTX receives game frame rendering information.
  errorCode = HMS_OpenGTX_DispatchFrameRenderInfo(contextGtx_, &frameRenderInfo);
  if (errorCode != OPENGTX_SUCCESS) {
      GOLOGE("HMS_OpenGTX_DispatchFrameRenderInfo execution failed, error code: %d.", errorCode);
      return false;
  }
  ```
3. If the network latency level changes before each frame is rendered, call the [HMS_OpenGTX_DispatchNetworkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_dispatchnetworkinfo) API to send game network information, including the server IP address and network latency.
  ```
  // Struct of the OpenGTX game network information.
  OpenGTX_NetworkInfo networkInfo;
  // Struct of the OpenGTX game network latency.
  OpenGTX_NetworkLatency networkLatency;
  // Total network latency.
  networkLatency.total = OGBT_NETWORK_LATENCY_TOTAL;
  // Uplink network latency.
  networkLatency.up = OGBT_NETWORK_LATENCY_UP;
  // Downlink network latency.
  networkLatency.down = OGBT_NETWORK_LATENCY_DOWN;
  // Game network latency.
  networkInfo.networkLatency = networkLatency;
  // Game server IP address.
  networkInfo.networkServerIP = OGBT_NETWORK_SERVER_IP.data();
  // OpenGTX receives game network information.
  errorCode = HMS_OpenGTX_DispatchNetworkInfo(contextGtx_, &networkInfo);
  if (errorCode != OPENGTX_SUCCESS) {
      GOLOGE("HMS_OpenGTX_DispatchNetworkInfo execution failed, error code: %d.", errorCode);
      return false;
  }
  ```

#### Destroying an OpenGTX Context Instance

When a surface is destroyed, the event callback function **Core::OnSurfaceDestroyed()** is triggered. Destroy an OpenGTX context instance in this function.

Call the [HMS_OpenGTX_DestroyContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_opengtx_destroycontext) API to destroy the OpenGTX context instance and release memory resources.

```
// Destroy the OpenGTX context instance and release memory resources.
errorCode = HMS_OpenGTX_DestroyContext(&contextGtx_);
predictionPaused_ = (errorCode == OPENGTX_SUCCESS);
if (errorCode != OPENGTX_SUCCESS) {
    GOLOGE("HMS_OpenGTX_DestroyContext execution failed, error code: %d.", errorCode);
    return false;
}
```
