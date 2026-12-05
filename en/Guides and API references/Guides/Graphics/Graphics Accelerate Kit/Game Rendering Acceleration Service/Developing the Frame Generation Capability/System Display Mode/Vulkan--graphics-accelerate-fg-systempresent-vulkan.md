---
title: "Vulkan"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg-systempresent-vulkan
fileName: graphics-accelerate-fg-systempresent-vulkan
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service > Developing the Frame Generation Capability > System Display Mode"
updated: "2026-12-02 11:47:24"
---
# Vulkan

#### Service Process

The following figure shows the service process of frame generation using Vulkan, where the system sends predicted frames for display.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/UrXwGVUAQZeyBxxUgZP6QQ/en-us_image_0000002800270154.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=02140652E551D94F5A81DAA28F3E39F1FFAEFE35DD9773C19CC7CA16D13D6981)

1. A user enters a game scene suitable for frame generation.
2. The game app calls the [HMS_FG_CreateContext_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createcontext_vk) API to create a frame generation context instance. If the frame generation context instance fails to be created, the operation of providing current frame information in step 6 does not need to be performed. Instead, just render and display real frames one by one.
3. The game app calls APIs to set properties of the frame generation context instance. For example, the game app calls the [HMS_FG_SetAlgorithmMode_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setalgorithmmode_vk) (mandatory) API to set the frame generation algorithm mode (selecting the interpolation mode) and calls other related APIs as required.
4. The game sets the integration mode on the system side.
  By default, the game display mode is selected for the integration mode on the system side. If the system display mode is selected, you can call [HMS_FG_SetIntegrationMode_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setintegrationmode_vk) to set the integration information for frame generation [FG_IntegrationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-integration-info). For details about the display mode, see [FG_PresentMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_presentmode-1).
  In system display mode, you can call [HMS_FG_SetUiPredictionEnabled_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setuipredictionenabled_vk) to enable the UI prediction function. If this function is not enabled, the predicted frame will reuse the UI of the previous frame for display.
  In system display mode, developers can call [HMS_FG_SetTargetFps_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_settargetfps_vk) to set the target frame rate after frame generation. If this API is not called, the target frame rate is set to 60 fps by default.
5. The game app calls the [HMS_FG_Activate_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_activate_vk) API to activate the frame generation context instance.
6. The game app calls the [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) API to create image instances for the real frame color buffer and depth stencil buffer. This API is used to associate the **VkImage** and **VkImageView** image resources in the game app with the frame generation algorithm implementation.
7. The game runs and renders the game frames.
8. The game app renders a real frame and then calls the [HMS_FG_Dispatch_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_vk) API, passing the color, depth, and camera matrix information about the real frame, to generate a predicted frame.
9. The game app completes UI drawing and sends the real frame for display.
10. The user exits the game scene suitable for frame generation.
11. The game app calls the [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk) API to destroy the image instances in the real frame color buffer and depth stencil buffer, and release memory resources.
12. The game app calls the [HMS_FG_DestroyContext_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroycontext_vk) API to destroy the frame generation context instance and release memory resources.

#### Development Procedure

The following describes an example of using the Vulkan graphics API for frame generation, where the system sends predicted frames for display. For details about the code, see [Graphics Development Sample (Frame Generation with Vulkan)](https://gitcode.com/harmonyos_samples/frame-generation-vulkan-samplecode-clientdemo-cpp).

1. Configure the metadata. Declare metadata in the **module.json5** file of the app to support the system display mode.
  ```
  {
    "module": {
      // ...
      "metadata": [
        {
          "name": "GraphicsAccelerateKit_FusionAware",
          "value": "Vulkan"
        },
        // ...
      ],
      // ...
    }
  }
  ```
2. Include the Graphics Accelerate Kit frame generation header file **frame_generation_vk.h**.
  ```
  // Include the frame generation header file frame_generation_vk.h.
  #include <graphics_game_sdk/frame_generation_vk.h>
  ```
3. Call the [HMS_FG_CreateContext_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createcontext_vk) API to create a frame generation context instance. If **nullptr** is returned, it indicates that the frame generation context instance fails to be created or the current device does not support the frame generation function.
  ```
  // Declare a frame generation context instance.
  FG_Context_VK *m_context = nullptr;
  ```
  ```
  // Create a frame generation context instance.
  FG_ContextDescription_VK contextDescription{};
  // vkInstance is created by calling vkCreateInstance.
  contextDescription.vkInstance = VulkanFG::Device::Instance().GetNativeInstance();
  // vkPhysicalDevice is enumerated by calling vkEnumeratePhysicalDevices.
  contextDescription.vkPhysicalDevice = VulkanFG::Device::Instance().GetNativePhysicalDevice();
  // vkDevice is created by calling vkCreateDevice.
  contextDescription.vkDevice = VulkanFG::Device::Instance().GetNativeDevice();
  contextDescription.framesInFlight = static_cast<uint8_t>(VulkanFG::FRAMES_IN_FLIGHT);
  contextDescription.fnVulkanLoaderFunction = vkGetInstanceProcAddr;
  m_context = HMS_FG_CreateContext_VK(&contextDescription);
  if (m_context == nullptr) {
      GOLOGE("HMS_FG_CreateContext_VK execution failed.");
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
  
  errorCode = HMS_FG_SetAlgorithmMode_VK(m_context, &aInfo); // Set the frame generation algorithm mode.
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetAlgorithmMode_VK execution failed, error code: %d.", errorCode);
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
  errorCode = HMS_FG_SetIntegrationMode_VK(m_context, &integrationInfo);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetIntegrationMode_VK execution failed, error code: %d.", errorCode);
      return false;
  }
  
  // If the color buffer is flipped 180 degrees around the Y axis relative to the depth stencil buffer, set the second parameter to true. If this API is not called, the default value false is used.
  errorCode = HMS_FG_SetDepthStencilYDirectionInverted_VK(m_context, false);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetDepthStencilYDirectionInverted_VK execution failed, error code: %d.", errorCode);
      return false;
  }
  
  // Set the target frame rate for frame generation. The setting takes effect only for the system display mode and after the game is released. It is invalid for the game display mode. If this API is not called, the frame rate is not limited by default but depends on the game rendering frame rate.
  errorCode = HMS_FG_SetTargetFps_VK(m_context, 60);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetTargetFps_VK execution failed, error code: %d.", errorCode);
      return false;
  }
  ```
5. Call the [HMS_FG_Activate_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_activate_vk) API to activate the frame generation context instance.
  ```
  // Activate the frame generation context instance.
  FG_ErrorCode errorCode = HMS_FG_Activate_VK(m_context);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_Activate_VK execution failed, error code: %d.", errorCode);
      // ...
      return false;
  }
  ```
6. Call the [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) API to create an image instance for the real frame color buffer and an image instance for the depth stencil buffer.
  ```
  // Variable declaration.
  FG_Image_VK *m_ffSceneColor = nullptr;
  VulkanFG::Image m_sceneColor{};
  FG_Image_VK *m_ffDepthStencil = nullptr;
  VulkanFG::Image m_sceneDepthStencil{};
  ```
  ```
  // Create an image instance for the real frame color buffer.
  m_ffSceneColor = HMS_FG_CreateImage_VK(m_context, m_sceneColor.GetNativeImage(), m_sceneColor.GetNativeImageView());
  if (!m_ffSceneColor) {
      GOLOGE("HMS_FG_CreateImage_VK m_ffSceneColor execution failed.");
      return false;
  }
  // Create an image instance for the real frame depth stencil buffer.
  m_ffDepthStencil = HMS_FG_CreateImage_VK(m_context, m_sceneDepthStencil.GetNativeImage(),
                                           m_sceneDepthStencil.GetNativeImageView());
  if (!m_ffDepthStencil) {
      GOLOGE("HMS_FG_CreateImage_VK m_ffDepthStencil execution failed.");
      return false;
  }
  ```
7. During game running, buffer the color, depth, and camera matrix information for real frame rendering. During predicted frame rendering, call the [HMS_FG_Dispatch_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_vk) API, passing the properties of the real frame and specifying the predicted frame buffer index, to generate a predicted frame. The game sends the current real frame for display, while the system sends the predicted frame for display between the current real frame and the previous real frame.
  ```
  // Variable declaration.
  FG_Mat4x4 m_viewProj{};
  FG_Mat4x4 m_invViewProj{};
  FG_DispatchDescription_VK dispatch{};
  ```
  ```
  // Real frame rendering phase.
  // Render the game scene to obtain the current real frame. Buffer its color, depth, and camera matrix information for generating the next predicted frame and drawing the real frame.
  // ...
  
  // Draw the UI.
  // ...
  
  bool const runPrediction = m_predictionEnabled & !m_predictionPaused;
  if (runPrediction) { // Predicted frame rendering phase.
      dispatch = {
          // Pass the property information about the real frame color buffer.
          .inputColorInfo = {
              .image = m_ffSceneColor,
              // Set the synchronization status of the real frame color buffer before the predicted frame is generated.
              .initialSync = {
                  .accessMask = VK_ACCESS_SHADER_READ_BIT,
                  .layout = VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL,
                  .stages = VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT
              },
              // Set the synchronization status of the real frame color buffer after the predicted frame is generated.
              .finalSync = {
                  .accessMask = VK_ACCESS_SHADER_READ_BIT,
                  .layout = VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL,
                  .stages = VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT
              }
          },
          // Pass the property information about the real frame depth stencil buffer.
          .inputDepthStencilInfo = {
              .image = m_ffDepthStencil,
              // Set the synchronization status of the depth stencil buffer before the predicted frame is generated.
              .initialSync = {
                  .accessMask = VK_ACCESS_SHADER_READ_BIT,
                  .layout = VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL,
                  .stages = VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT
              },
              // Set the synchronization status of the depth stencil buffer after the predicted frame is generated.
              .finalSync = {
                  .accessMask = VK_ACCESS_SHADER_READ_BIT,
                  .layout = VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL,
                  .stages = VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT
              }
          },
          // Pass the view projection matrix of the previous real frame.
          .viewProj = m_viewProj,
          // Pass the inverse view projection matrix of the previous real frame.
          .invViewProj = m_invViewProj,
          // Pass the handle of a command buffer used to record frame drawing commands.
          .vkCommandBuffer = fif->commandBuffer,
          // Pass the sequence number of the current frame.
          .frameIdx = fifIndex
      };
      // ...
      // Generate a predicted frame and update the memory of the predicted frame buffer.
      FG_ErrorCode const errorCode = HMS_FG_Dispatch_VK(m_context, &dispatch);
      if (errorCode != FG_SUCCESS) {
          GOLOGE("HMS_FG_Dispatch_VK execution failed, error code: %d", errorCode);
      }
  }
      
  // ...
  // Send the real frame for display.
  // ...
  ```
8. Call the [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk) API to destroy the image instances in the real frame color buffer and depth stencil buffer, and release memory resources.
  ```
  // Destroy the image instance in the real frame color buffer.
  FG_ErrorCode errorCode = HMS_FG_DestroyImage_VK(m_context, m_ffSceneColor);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_DestroyImage_VK m_ffSceneColor execution failed.");
      return false;
  }
  // Destroy the image instance in the real frame depth stencil buffer.
  errorCode = HMS_FG_DestroyImage_VK(m_context, m_ffDepthStencil);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_DestroyImage_VK m_ffDepthStencil execution failed.");
      return false;
  }
  ```
9. Call the [HMS_FG_DestroyContext_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroycontext_vk) API to destroy the frame generation context instance and release memory resources.
  ```
  // Destroy the frame generation context instance and release memory resources.
  errorCode = HMS_FG_DestroyContext_VK(&m_context);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_DestroyContext_VK execution failed, error code: %d", errorCode);
      return false;
  }
  ```
