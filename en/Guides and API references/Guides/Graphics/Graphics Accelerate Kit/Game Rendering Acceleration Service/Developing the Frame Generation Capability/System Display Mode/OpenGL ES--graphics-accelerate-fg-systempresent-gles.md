---
title: "OpenGL ES"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg-systempresent-gles
fileName: graphics-accelerate-fg-systempresent-gles
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service > Developing the Frame Generation Capability > System Display Mode"
updated: "2026-12-02 11:47:23"
---
# OpenGL ES

#### Service Process

The following figure shows the service process of frame generation using OpenGL ES, where the system sends predicted frames for display.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/wyh1axV1S7StKbuysTuiww/en-us_image_0000002828670041.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1BED99A0FBE52FA1B06D4EB6CBFACB4C98D496712A917A3B90B033F0BD0F055)

1. A user enters a game scene suitable for frame generation.
2. The game app calls the [HMS_FG_CreateContext_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createcontext_gles) API to create a frame generation context instance. If the frame generation context instance fails to be created, the operation of providing current frame information in step 6 does not need to be performed. Instead, just render and display real frames one by one.
3. The game app calls APIs to set properties of the frame generation context instance. For example, the game app calls [HMS_FG_SetAlgorithmMode_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setalgorithmmode_gles) (mandatory) to set the frame generation algorithm mode (selecting the interpolation mode) and calls other related APIs as required.
4. The game sets the integration mode on the system side.
  By default, the game display mode is selected for the integration mode on the system side. If the system display mode is selected, you can call [HMS_FG_SetIntegrationMode_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setintegrationmode_gles) to set the integration information for frame generation [FG_IntegrationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-integration-info). For details about the display mode, see [FG_PresentMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_presentmode-1).
  In system display mode, you can call [HMS_FG_SetUiPredictionEnabled_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setuipredictionenabled_gles) to enable the UI prediction function. If this function is not enabled, the predicted frame will reuse the UI of the previous frame for display.
  In system display mode, you can call [HMS_FG_SetTargetFps_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_settargetfps_gles) to set the target frame rate after frame generation.
5. The game app calls the [HMS_FG_Activate_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_activate_gles) API to activate the frame generation context instance.
6. The game runs and renders the game frames.
7. The game app renders a real frame and then calls the [HMS_FG_Dispatch_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_gles) API, passing the color, depth, and camera matrix information about the real frame, to generate a predicted frame.
8. The game app completes UI drawing and sends the real frame for display.
9. The user exits the game scene suitable for frame generation.
10. The game app calls the [HMS_FG_DestroyContext_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroycontext_gles) API to destroy the frame generation context instance and release memory resources.

#### Development Procedure

The following describes an example of using the OpenGL ES graphics API for frame generation, where the system sends predicted frames for display. For details about the code, see [Graphics Development Sample (Frame Generation with GLES)](https://gitcode.com/harmonyos_samples/frame-generation-gles-samplecode-clientdemo-cpp).

1. Configure the metadata. Declare metadata in the **module.json5** file of the app to support the system display mode.
  ```
  {
      "module": {
          // ...
          "metadata": [
              {
                  "name": "GraphicsAccelerateKit_FusionAware",
                  "value": "GLES"
              }
          ],
          // ...
      }
  }
  ```
2. Include the Graphics Accelerate Kit frame generation header file **frame_generation_gles.h**.
  ```
  // Include the frame generation header file frame_generation_gles.h.
  #include <graphics_game_sdk/frame_generation_gles.h>
  ```
3. Call the [HMS_FG_CreateContext_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createcontext_gles) API to create a frame generation context instance. If **nullptr** is returned, it indicates that the frame generation context instance fails to be created or the current device does not support the frame generation function.
  ```
  // Declare a frame generation context instance.
  FG_Context_GLES *context_ = nullptr;
  ```
  ```
  // Create a frame generation context instance.
  context_ = HMS_FG_CreateContext_GLES();
  if (context_ == nullptr) {
      GOLOGE("HMS_FG_CreateContext_GLES execution failed.");
      return false;
  }
  ```
4. Call APIs to set properties of the context instance. Set the frame generation algorithm mode to interpolation and select the system display mode.
  ```
  // Initialize the error code of frame generation API calls.
  FG_ErrorCode errorCode = FG_SUCCESS;
      
  // Frame generation algorithm mode.
  FG_AlgorithmModeInfo aInfo{};
  aInfo.predictionMode = FG_PREDICTION_MODE_INTERPOLATION; // Interpolation mode
  aInfo.meMode = FG_ME_MODE_BASIC; // Basic motion estimation mode.
  errorCode = HMS_FG_SetAlgorithmMode_GLES(context_, &aInfo); // Set the frame generation algorithm mode.
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetAlgorithmMode_GLES execution failed, error code: %d.", errorCode);
      return false;
  }
  
  // Call other related APIs for configuration.
  // ...
  
  // Integration information for predicted frame generation.
  FG_IntegrationInfo integrationInfo {};
  integrationInfo.presentMode = FG_PRESENT_BY_SYSTEM; // Mode for sending predicted frames for display.
  integrationInfo.textureCachedByGame = false; // Indicates whether the game buffers the input color texture and depth texture. If yes, the system will not create additional copies for prediction. The default value is false.
  integrationInfo.needFlipInputColor = false; // Indicates whether the color texture needs to be flipped. The default value is false.
  integrationInfo.needFlipOutputColor = false; // Indicates whether the predicted frame needs to be flipped. The default value is false.
  // Set the integration information for predicted frame generation.
  errorCode = HMS_FG_SetIntegrationMode_GLES(context_, &integrationInfo);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetIntegrationMode_GLES execution failed, error code: %d.", errorCode);
      return false;
  }
      
  // Set whether to enable the UI prediction function. This function takes effect only for the system display mode. It is invalid for the game display mode. If this API is not called, the default value false is used and a predicted frame will reuse the UI of the previous frame for display.
  errorCode = HMS_FG_SetUiPredictionEnabled_GLES(context_, false);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetUiPredictionEnabled_GLES execution failed, error code: %d.", errorCode);
      return false;
  }
      
  // Set the target frame rate for frame generation. The setting takes effect only for the system display mode and after the game is released. It is invalid for the game display mode. If this API is not called, the frame rate is not limited by default but depends on the game rendering frame rate.
  errorCode = HMS_FG_SetTargetFps_GLES(context_, 60);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetTargetFps_GLES execution failed, error code: %d.", errorCode);
      return false;
  }
  ```
5. Call the [HMS_FG_Activate_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_activate_gles) API to activate the frame generation context instance.
  ```
  // Activate the frame generation context instance.
  errorCode = HMS_FG_Activate_GLES(context_);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_Activate_GLES execution failed, error code: %d.", errorCode);
      return false;
  }
  ```
6. During game running, buffer the color, depth, and camera matrix information for real frame rendering. During predicted frame rendering, call the [HMS_FG_Dispatch_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_gles) API, passing the properties of the real frame, to generate a predicted frame. The game sends the current real frame for display, while the system sends the predicted frame for display between the current real frame and the previous real frame.
  ```
  // Struct for setting frame generation properties.
  FG_DispatchDescription_GLES dispatchDescriptionData_ {
      .inputColor = 0U,
      .inputDepthStencil = 0U,
      .viewProj{},
      .invViewProj{},
      .outputColor = 0U
  };
  ```
  ```
   // Render the game scene to obtain the current real frame. Buffer its color, depth, and camera matrix information for generating the next predicted frame.
   // ...
  
   // Draw the real frame.
   // ...
   // Draw the UI.
   // ...
   bool const runPrediction = predictionEnabled_ && !predictionPaused_;
   if (runPrediction) { // Predicted frame rendering phase.
       // Pass the color buffer index of the previous real frame.
       dispatchDescriptionData_.inputColor = scene_.texture_;
       // Pass the depth stencil buffer index of the previous real frame.
       dispatchDescriptionData_.inputDepthStencil = scene_.depthTexture_;
       // Pass the view projection matrix of the previous real frame.
       dispatchDescriptionData_.viewProj = *reinterpret_cast<FG_Mat4x4 const *>(&lastViewProj_);
       Matrix4x4 invViewProj{};
       // Pass the inverse view projection matrix of the previous real frame.
       dispatchDescriptionData_.invViewProj =
           *reinterpret_cast<FG_Mat4x4 const *>(invViewProj.Invert(lastViewProj_).data_);
       if (!dispatchDescriptionData_.inputColor || !dispatchDescriptionData_.inputDepthStencil) {
           GOLOGE("HMS_FG_SetImageFormat_GLES is invalid.");
       }
       glBindFramebuffer(GL_DRAW_FRAMEBUFFER, scene_);
       // Generate a predicted frame and update the memory of the predicted frame buffer.
       FG_ErrorCode errorCode = HMS_FG_Dispatch_GLES(context_, &dispatchDescriptionData_);
       glBindFramebuffer(GL_DRAW_FRAMEBUFFER, 0U);
  
       switch (errorCode) {
           case FG_SUCCESS: {
               // The predicted frame is generated successfully. Draw the UI.
               // ...
               break;
           }
  
           case FG_COLLECTING_PREVIOUS_FRAMES:
               // If the number of input real frames does not reach the fixed threshold, no predicted frame will be generated. This error code is returned when the number of input real frames is less than 2 in basic interpolation mode, and you do not need to perform predicted frame display.
               break;
  
           default:
               // Failed to generate a predicted frame.
               GOLOGE("HMS_FG_Dispatch_GLES execution failed, error code: %d.", errorCode);
               return false;
       }
   }
  
   // Send the real frame for display.
   // ...
  ```
7. Call the [HMS_FG_DestroyContext_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroycontext_gles) API to destroy the frame generation context instance and release memory resources.
  ```
  // Destroy the frame generation context instance and release memory resources.
  FG_ErrorCode errorCode = HMS_FG_DestroyContext_GLES(&context_);
  // ...
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_DestroyContext_GLES execution failed, error code: %d.", errorCode);
      return false;
  }
  ```
