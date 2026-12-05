---
title: "Vulkan"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg-interpolation-vulkan
fileName: graphics-accelerate-fg-interpolation-vulkan
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service > Developing the Frame Generation Capability > Interpolation Mode"
updated: "2026-12-02 11:47:24"
---
# Vulkan

#### Service Process

The following figure shows the service process of frame generation in interpolation mode using Vulkan.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/m7gDv2xjTlmZhPhFOx_QmQ/en-us_image_0000002800270150.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=53A5EDDBA8CA8FA97ECC5A3DB5FBECEA8EDE9CD9744ABF7A28992911052E17EC)

1. A user enters a game scene suitable for frame generation.
2. The game app calls the [HMS_FG_CreateContext_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createcontext_vk) API to create a frame generation context instance. If the frame generation context instance fails to be created, the operations of alternately rendering and displaying predicted frames and real frames in step 6 to step 10 do not need to be performed. Instead, render and display real frames one by one.
3. The game app calls APIs to set properties of the frame generation context instance. For example, the game app calls [HMS_FG_SetAlgorithmMode_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setalgorithmmode_vk) to set the frame generation algorithm mode and select the interpolation mode, calls [HMS_FG_SetResolution_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setresolution_vk) to set the resolution of the input and output images for frame generation, calls [HMS_FG_SetCvvZSemantic_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setcvvzsemantic_vk) to set the Z/W range and depth test function of the homogeneous cropping space (if not called, the default setting is **FG_CVV_Z_SEMANTIC_ZERO_TO_ONE_FORWARD_Z**), calls [HMS_FG_SetImageFormat_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setimageformat_vk) to set the image format for frame generation input and output (if not called, the image format is set to VK_FORMAT_R8G8B8A8_UNORM by default for the real frame color buffer and predicted frame buffer, and set to VK_FORMAT_D24_UNORM_S8_UINT by default for the depth stencil buffer). If the color buffer is flipped 180 degrees around the Y axis relative to the depth stencil buffer, the game app needs to call the [HMS_FG_SetDepthStencilYDirectionInverted_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_setdepthstencilydirectioninverted_vk) API to set the flipping status (if not called, no flipping is performed by default).
4. The game app calls the [HMS_FG_Activate_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_activate_vk) API to activate the frame generation context instance.
5. The game app calls the [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) API to create an image instance for the real frame color buffer, an image instance for the depth stencil buffer, and an image instance for the predicted frame buffer. This API is used to associate the **VkImage** and **VkImageView** image resources in the game app with the frame generation algorithm implementation.
6. The game runs and renders the game frames.
7. The game app calls the [HMS_FG_Dispatch_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_vk) API, passing the color, depth, and camera matrix information about historical real frames, to generate a predicted frame and update the predicted frame buffer.
8. The game app draws the predicted frame and its UI, and sends the predicted frame for display.
9. The game app draws the previous real frame in the buffer and draws its UI.
10. The game app sends the previous real frame for display.
11. The game app renders the game scene to obtain a new real frame, and buffers the color, depth, and camera matrix information about the real frame for subsequent frame prediction. In interpolation mode, a real frame is sent for display only after the previous predicted frame is drawn and sent for display. Therefore, the information about the real frame is buffered here. Then, the game app repeats step 5 to this step until the user exits the game scene.
12. The user exits the game scene suitable for frame generation.
13. The game app calls the [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk) API to destroy the image instances in the real frame color buffer, depth stencil buffer, and predicted frame buffer, and release memory resources.
14. The game app calls the [HMS_FG_DestroyContext_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroycontext_vk) API to destroy the frame generation context instance and release memory resources.

#### Development Procedure

The following describes an example of using the Vulkan graphics API for frame generation. For details about the code, see [Graphics Development Sample (Frame Generation with Vulkan)](https://gitcode.com/harmonyos_samples/frame-generation-vulkan-samplecode-clientdemo-cpp).

1. Include the Graphics Accelerate Kit frame generation header file **frame_generation_vk.h**.
  ```
  // Include the frame generation header file frame_generation_vk.h.
  #include <graphics_game_sdk/frame_generation_vk.h>
  ```
2. Configure the **CMakeLists.txt** file.
  ```
  find_library(framegeneration-lib libframegeneration.so REQUIRED)
  find_library(vulkan-lib vulkan REQUIRED)
  
  target_link_libraries(entry PUBLIC
      ${framegeneration-lib} ${vulkan-lib}
  )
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
4. Call APIs to set properties of the context instance. Set the frame generation algorithm mode to interpolation.
  ```
  // Initialize the error code of frame generation API calls.
  FG_ErrorCode errorCode = FG_SUCCESS;
  
  // Frame generation algorithm mode.
  FG_AlgorithmModeInfo aInfo{};
  aInfo.predictionMode = FG_PREDICTION_MODE_INTERPOLATION; // Interpolation mode
  aInfo.meMode = FG_ME_MODE_BASIC; // Basic motion estimation mode.
  
  errorCode = HMS_FG_SetAlgorithmMode_VK(m_context, &aInfo); // [Mandatory] Set the frame generation algorithm mode.
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetAlgorithmMode_VK execution failed, error code: %d.", errorCode);
      return false;
  }
  
  // Resolution of the real frame color buffer.
  FG_Dimension2D inputColorResolution{};
  inputColorResolution.width = m_swapChainExtent.width; // Image width of the real frame color buffer.
  inputColorResolution.height = m_swapChainExtent.height; // Image height of the real frame color buffer.
  // Resolution of the real frame depth stencil buffer.
  FG_Dimension2D inputDepthStencilResolution{};
  inputDepthStencilResolution.width = m_swapChainExtent.width; // Image width of the real frame depth stencil buffer.
  inputDepthStencilResolution.height = m_swapChainExtent.height; // Image height of the real frame depth stencil buffer.
  // Resolution of the predicted frame.
  FG_Dimension2D outputColorResolution{};
  outputColorResolution.width = m_swapChainExtent.width; // Image width of the predicted frame.
  outputColorResolution.height = m_swapChainExtent.height; // Image height of the predicted frame.
  // Input and output image resolutions.
  FG_ResolutionInfo rInfo{};
  rInfo.inputColorResolution = inputColorResolution;
  rInfo.inputDepthStencilResolution = inputDepthStencilResolution;
  rInfo.outputColorResolution = outputColorResolution;
  errorCode = HMS_FG_SetResolution_VK(m_context, &rInfo); // Set the resolutions of input and output images.
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetResolution_VK execution failed, error code: %d.", errorCode);
      return false;
  }
  
  // Set the homogeneous clip space Z/W range and depth function. If this API is not called, the default value FG_CVV_Z_SEMANTIC_ZERO_TO_ONE_FORWARD_Z is used.
  errorCode = HMS_FG_SetCvvZSemantic_VK(m_context, FG_CVV_Z_SEMANTIC_ZERO_TO_ONE_FORWARD_Z);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetCvvZSemantic_VK execution failed, error code: %d.", errorCode);
      return false;
  }
  
  // Set the input and output image formats for frame generation.
  FG_ImageFormat_VK imageFormat{};
  imageFormat.inputColorFormat = m_swapChainImageFormat;
  imageFormat.inputDepthStencilFormat = m_sceneDepthStencil.GetFormat();
  imageFormat.outputColorFormat = m_swapChainImageFormat;
  errorCode = HMS_FG_SetImageFormat_VK(m_context, &imageFormat);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetImageFormat_VK execution failed, error code: %d.", errorCode);
      return false;
  }
      
  // If the color buffer is flipped 180 degrees around the Y axis relative to the depth stencil buffer, set the second parameter to true. If this API is not called, the default value false is used.
  errorCode = HMS_FG_SetDepthStencilYDirectionInverted_VK(m_context, false);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_SetDepthStencilYDirectionInverted_VK execution failed, error code: %d.", errorCode);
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
6. Call the [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) API to create an image instance for the real frame color buffer, an image instance for the depth stencil buffer, and an image instance for the predicted frame buffer.
  ```
  // Variable declaration.
  FG_Image_VK *m_ffSceneColor = nullptr;
  VulkanFG::Image m_sceneColor{};
  FG_Image_VK *m_ffDepthStencil = nullptr;
  VulkanFG::Image m_sceneDepthStencil{};
  FG_Image_VK *m_ffPredictedColor = nullptr;
  VulkanFG::Image m_predictedColor{};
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
  // Create an image instance for the predicted frame buffer.
  m_ffPredictedColor = HMS_FG_CreateImage_VK(m_context, m_predictedColor.GetNativeImage(),
                                             m_predictedColor.GetNativeImageView());
  if (!m_ffPredictedColor) {
      GOLOGE("HMS_FG_CreateImage_VK m_ffPredictedColor execution failed.");
      return false;
  }
  ```
7. Render and display the real frames and predicted frames alternately during game running. During real frame rendering, buffer their color, depth, and camera matrix information. During predicted frame rendering, call the [HMS_FG_Dispatch_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_vk) API, passing the properties of the previous real frame and specifying the predicted frame buffer index, to generate a predicted frame and update the memory of the predicted frame buffer.
  ```
  // Variable declaration.
  FG_Mat4x4 m_viewProj{};
  FG_Mat4x4 m_invViewProj{};
  FG_DispatchDescription_VK dispatch{};
  ```
  ```
  bool const runPrediction = m_predictionEnabled & !m_predictionPaused;
  if (runPrediction) {
      // Predicted frame rendering phase.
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
          // Pass the property information about the predicted frame buffer.
          .outputColorInfo = {
              .image = m_ffPredictedColor,
              // Set the synchronization status of the predicted frame buffer before the predicted frame is generated.
              .initialSync = {
                  .accessMask = VK_ACCESS_SHADER_READ_BIT,
                  .layout = VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL,
                  .stages = VK_PIPELINE_STAGE_FRAGMENT_SHADER_BIT
              },
              // Set the synchronization status of the predicted frame buffer after the predicted frame is generated.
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
      FG_ErrorCode errorCode = HMS_FG_Dispatch_VK(m_context, &dispatch);
      if (errorCode == FG_SUCCESS) { // A predicted frame is successfully generated.
          // Draw the predicted frame and UI.
          // ...
          // Send the predicted frame for display.
          // ...
      } else {
          GOLOGE("HMS_FG_Dispatch_VK execution failed, error code: %d", errorCode);
      }
  }
  // Real frame rendering phase.
  // Draw the real frame and UI of the previous frame in the cache, render the image of the current frame, and cache information such as the color, depth, and camera matrix for generating the next frame.
  // ...
  // Send the previous real frame in the buffer for display.
  // ...
  ```
8. Call the [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk) API to destroy the image instances in the real frame color buffer, depth stencil buffer, and predicted frame buffer, and release memory resources.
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
  // Destroy the image instance in the predicted frame buffer.
  errorCode = HMS_FG_DestroyImage_VK(m_context, m_ffPredictedColor);
  if (errorCode != FG_SUCCESS) {
      GOLOGE("HMS_FG_DestroyImage_VK m_ffPredictedColor execution failed.");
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
