---
title: "OpenGL ES"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg-extrapolation-gles
fileName: graphics-accelerate-fg-extrapolation-gles
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service > Developing the Frame Generation Capability > Extrapolation Mode"
updated: "2026-12-02 11:47:23"
---
# OpenGL ES

#### Service Process

The following figure shows the service process of frame generation in extrapolation mode using OpenGL ES.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/Q8bAHsZvQiGRPMJhqbJ2mA/en-us_image_0000002828550111.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=81EE5D89ECF07ADB9AE38F4A4F7591FBA1A97FDE5037792168DBF1C799DE4388)

1. A user enters a game scene suitable for frame generation.
2. The game app calls the [HMS_FG_CreateContext_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createcontext_gles) API to create a frame generation context instance. If the frame generation context instance fails to be created, the operations of alternately rendering and displaying real frames and predicted frames in step 5 to step 8 do not need to be performed. Instead, render and display real frames one by one.
3. The game app calls APIs to set properties of the frame generation context instance. For example, the game app calls [HMS_FG_SetAlgorithmMode_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setalgorithmmode_gles) to set the frame generation algorithm mode and select the extrapolation mode, calls [HMS_FG_SetResolution_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setresolution_gles) to set the resolution of the input and output images for frame generation, calls [HMS_FG_SetCvvZSemantic_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setcvvzsemantic_gles) to set the Z/W range and depth test function of the homogeneous cropping space (if not called, the default setting is **FG_CVV_Z_SEMANTIC_MINUS_ONE_TO_ONE_FORWARD_Z**), calls [HMS_FG_SetImageFormat_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setimageformat_gles) to set the image format of the real rendered frame color buffer (if not called, the default setting is **FG_FORMAT_R8G8B8A8_UNORM**). If the color buffer is flipped 180 degrees around the Y axis relative to the depth stencil buffer, the game app needs to call the [HMS_FG_SetDepthStencilYDirectionInverted_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setdepthstencilydirectioninverted_gles) API to set the flipping status (if not called, no flipping is performed by default).
4. The game app calls the [HMS_FG_Activate_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_activate_gles) API to activate the frame generation context instance.
5. The game runs and renders the game frames.
6. The game app renders the game scene to obtain a real frame, and buffers the color, depth, and camera matrix information about the real frame for subsequent frame prediction.
7. The game app draws the UI and sends the real frame for display.
8. The game app calls the [HMS_FG_Dispatch_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_gles) API, passing the color, depth, and camera matrix information about historical real frames, to generate a predicted frame and update the predicted frame buffer. When the translation component of the camera view projection matrix is very large (for example, over 100,000), the frame prediction performance is compromised and image flickering may occur. In this case, you can call the [HMS_FG_SetExtendedCameraInfo_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setextendedcamerainfo_gles) API to configure the extended camera property information before calling [HMS_FG_Dispatch_GLES] to improve the frame prediction accuracy.
9. The game app draws the predicted frame and its UI, and sends the predicted frame for display. Then, the game app repeats step 5 to this step until the user exits the game scene.
10. The user exits the game scene suitable for frame generation.
11. The game app calls the [HMS_FG_DestroyContext_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroycontext_gles) API to destroy the frame generation context instance and release memory resources.

#### Development Procedure

For the extrapolation mode, the eighth bit (from right to left) of the stencil buffer needs to be marked to distinguish static objects from dynamic objects. The stencil value of the area occupied by a static object must be marked as **0xxx xxxx**, while the stencil value of the area occupied by a dynamic object must be marked as **1xxx xxxx**. You can customize the remaining seven bits of the stencil buffer. If the mark is incorrect or missing, the frame prediction effect may be inaccurate. For example, blurring artifacts may occur on the edges of a moving object.

The following describes an example of using the OpenGL ES graphics API for frame generation. For details about the code, see [Graphics Development Sample (Frame Generation with GLES)](https://gitcode.com/harmonyos_samples/frame-generation-gles-samplecode-clientdemo-cpp).

1. Include the Graphics Accelerate Kit frame generation header file **frame_generation_gles.h**.
  ```
  // Include the frame generation header file frame_generation_gles.h.
  #include <graphics_game_sdk/frame_generation_gles.h>
  ```
2. Compile **CMakeLists.txt**.
  ```
  find_library(framegeneration-lib libframegeneration.so REQUIRED)
  
  target_link_libraries(entry PUBLIC
      ${framegeneration-lib}
  )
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
4. Call APIs to set properties of the context instance. Set the frame generation algorithm mode to extrapolation.
  ```
  // Initialize the error code of frame generation API calls.
  FG_ErrorCode errorCode = FG_SUCCESS;
  
  // Frame generation algorithm mode.
  FG_AlgorithmModeInfo aInfo{};
  aInfo.predictionMode = FG_PREDICTION_MODE_EXTRAPOLATION; // Extrapolation mode.
  aInfo.meMode = FG_ME_MODE_BASIC; // Basic motion estimation mode.
  errorCode = HMS_FG_SetAlgorithmMode_GLES(context_, &aInfo); // Set the frame generation algorithm mode.
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetAlgorithmMode_GLES execution failed, error code: %d.", errorCode);
      return false;
  }
  
  // Resolution of the real frame color buffer.
  FG_Dimension2D inputColorResolution{};
  inputColorResolution.width = scene_.fboWidth_; // Image width of the real frame color buffer.
  inputColorResolution.height = scene_.fboHeight_; // Image height of the real frame color buffer.
  // Resolution of the real frame depth stencil buffer.
  FG_Dimension2D inputDepthStencilResolution{};
  inputDepthStencilResolution.width = scene_.fboWidth_; // Image width of the real frame depth stencil buffer.
  inputDepthStencilResolution.height = scene_.fboHeight_; // Image height of the real frame depth stencil buffer.
  // Resolution of the predicted frame.
  FG_Dimension2D outputColorResolution{};
  outputColorResolution.width = scene_.fboWidth_; // Image width of the predicted frame.
  outputColorResolution.height = scene_.fboHeight_; // Image height of the predicted frame.
  // Input and output image resolutions.
  FG_ResolutionInfo rInfo{};
  rInfo.inputColorResolution = inputColorResolution;
  rInfo.inputDepthStencilResolution = inputDepthStencilResolution;
  rInfo.outputColorResolution = outputColorResolution;
  errorCode = HMS_FG_SetResolution_GLES(context_, &rInfo); // Set the resolutions of input and output images.
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetResolution_GLES execution failed, error code: %d.", errorCode);
      return false;
  }
  
  // Set the homogeneous clip space Z/W range and depth function. If this API is not called, the default value FG_CVV_Z_SEMANTIC_MINUS_ONE_TO_ONE_FORWARD_Z is used.
  errorCode = HMS_FG_SetCvvZSemantic_GLES(context_, FG_CVV_Z_SEMANTIC_MINUS_ONE_TO_ONE_FORWARD_Z);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetCvvZSemantic_GLES execution failed, error code: %d.", errorCode);
      return false;
  }
  
  // Set the image format of the real frame color buffer. If this API is not called, the default value FG_FORMAT_R8G8B8A8_UNORM is used.
  errorCode = HMS_FG_SetImageFormat_GLES(context_, FG_FORMAT_R8G8B8A8_UNORM);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetImageFormat_GLES execution failed, error code: %d.", errorCode);
      return false;
  }
  
  // If the color buffer is flipped 180 degrees around the Y axis relative to the depth stencil buffer, set the second parameter to true. If this API is not called, no flipping is performed by default.
  errorCode = HMS_FG_SetDepthStencilYDirectionInverted_GLES(context_, false);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetDepthStencilYDirectionInverted_GLES execution failed, error code: %d.", errorCode);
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
6. Render and display the real frames and predicted frames alternately during game running. During real frame rendering, buffer their color, depth, and camera matrix information. During predicted frame rendering, call the [HMS_FG_Dispatch_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_gles) API, passing the properties of the previous real frame and specifying the predicted frame buffer index, to generate a predicted frame and update the memory of the predicted frame buffer.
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
  // Real frame rendering phase.
  // Render the game scene to obtain the current real frame. Buffer its color, depth, and camera matrix information for generating the next predicted frame.
  // ...
  
  // Draw the previous real frame in the buffer.
  // ...
  
  // Draw the UI.
  // ...
  
  // Send the previous real frame in the buffer for display.
  // ...
  
  bool const runPrediction = predictionEnabled_ && !predictionPaused_;
  if (runPrediction) { // Predicted frame rendering phase.
      // Pass the color buffer index of the previous real frame.
      dispatchDescriptionData_.inputColor = scene_.texture_;
      // Pass the depth stencil buffer index of the previous real frame.
      dispatchDescriptionData_.inputDepthStencil = scene_.depthTexture_;
      // Pass the predicted frame buffer index.
      dispatchDescriptionData_.outputColor = predictedFrame_;
      // Pass the view projection matrix of the previous real frame.
      dispatchDescriptionData_.viewProj = *reinterpret_cast<FG_Mat4x4 const *>(&lastViewProj_);
      Matrix4x4 invViewProj{};
      // Pass the inverse view projection matrix of the previous real frame.
      dispatchDescriptionData_.invViewProj =
          *reinterpret_cast<FG_Mat4x4 const *>(invViewProj.Invert(lastViewProj_).data_);
  
      // Generate a predicted frame and update the memory of the predicted frame buffer.
      FG_ErrorCode errorCode = HMS_FG_Dispatch_GLES(context_, &dispatchDescriptionData_);
  
      switch (errorCode) {
          case FG_SUCCESS: {
              // Draw the predicted frame.
              // ...
  
              // Draw the UI.
              // ...
  
              // Send the predicted frame for display.
              // ...
              break;
          }
  
          case FG_COLLECTING_PREVIOUS_FRAMES:
              // If the number of input real frames does not reach the fixed threshold, no predicted frame will be generated. This error code is returned when the number of input real frames is less than 3 in basic extrapolation mode or less than 2 in enhanced extrapolation mode. In this case, you do not need to perform predicted frame display.
              break;
          default:
              // Failed to generate a predicted frame.
              GOLOGE("HMS_FG_Dispatch_GLES execution failed, error code: %d.", errorCode);
              return false;
      }
  }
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
