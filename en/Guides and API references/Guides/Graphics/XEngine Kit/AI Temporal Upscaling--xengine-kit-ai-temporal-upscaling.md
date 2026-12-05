---
title: "AI Temporal Upscaling"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/xengine-kit-ai-temporal-upscaling
fileName: xengine-kit-ai-temporal-upscaling
lang: en
section: "Guides and API references > Guides > Graphics > XEngine Kit"
updated: "2026-12-02 11:47:06"
---
# AI Temporal Upscaling

Since version 6.0.0(20), OpenGL ES is supported.

XEngine Kit provides AI temporal upscaling, which leverages the camera jitter to obtain sampling information at different positions, integrates time domain into the sampling data to perform super-sampling and upscaling, and uses the neural network to remove jaggies. The recommended upscaling factor is [1.25, 2.0].

#### Constraints

- Phones are supported. Additionally, tablets and PCs/2-in-1 devices are supported since version 5.1.0(18), and TVs are supported since version 5.1.1(19). Starting from version 26.0.1, cars are supported.
- You can check whether the relevant extension is supported as follows:
  - For OpenGL ES, use the extension query API [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring).
  - For Vulkan, use the extension query API [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties).
  If the query result contains [XEG_TEMPORAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporal_upscale_extension_name), the extension is supported. Otherwise, the extension is not supported.

#### API Description

The following lists OpenGL ES and Vulkan APIs used for AI temporal upscaling setting. For details about more setting and query APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine).

**OpenGL ES APIs:**

| API | Description |
| --- | --- |
| const GLubyte * HMS_XEG_GetString (GLenum name) | Queries OpenGL ES extensions of XEngine Kit. |
| GL_APICALL void GL_APIENTRY HMS_XEG_TemporalUpscaleParameter(GLenum pname, const GLvoid *param) | Sets the input parameters for AI temporal upscaling. |
| GL_APICALL void GL_APIENTRY HMS_XEG_RenderTemporalUpscale( GLuint inputTexture, GLuint depthTexture, GLuint motionVectorTexture, GLuint dynamicMaskTexture, GLfloat jitterX, GLfloat jitterY ) | Executes the rendering command for AI temporal upscaling. |

**Vulkan APIs:**

| API | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_EnumerateDeviceExtensionProperties (VkPhysicalDevice physicalDevice, uint32_t * pPropertyCount, XEG_ExtensionProperties * pProperties) | Queries Vulkan extensions of XEngine Kit. |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CreateTemporalUpscale (VkDevice device, XEG_TemporalUpscaleCreateInfo * pTemporalUpscaleInfo, XEG_TemporalUpscale * pTemporalUpscale) | Creates an **XEG_TemporalUpscale** object. |
| VKAPI_ATTR void VKAPI_CALL HMS_XEG_CmdRenderTemporalUpscale (VkCommandBuffer commandBuffer, XEG_TemporalUpscale temporalUpscale, XEG_TemporalUpscaleDescription * pDescription) | Records the rendering command for AI temporal upscaling. |
| VKAPI_ATTR void VKAPI_CALL HMS_XEG_DestroyTemporalUpscale (XEG_TemporalUpscale temporalUpscale) | Destroys an **XEG_TemporalUpscale** object. |

#### Service Process

- The following figure shows the service process of integrating AI temporal upscaling using OpenGL ES graphics APIs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/Lm3Z2YsJS6yIljoTzGoc5w/en-us_image_0000002828670067.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=588C3D3F20263472A497286E8AE4EB5931D653131E09622F211A5FE368BB028B)

1. During game initialization, call the HMS_XEG_GetString API to query the list of features supported by XEngine Kit. Check whether the returned list contains XEG_TEMPORAL_UPSCALE_EXTENSION_NAME. If not, the current device does not support this feature, and the process ends.
2. Use the HMS_XEG_TemporalUpscaleParameter API to set the upscaling parameters.
3. When the game is running, it first renders the current frame texture to be upscaled. This stage requires completing the main pass rendering with jitter applied and ensuring that the input textures, including depth, motion vector, and color, are ready.
4. After the texture to be upscaled is rendered, call the HMS_XEG_RenderTemporalUpscale API to perform AI temporal upscaling on the texture.
5. After the upscaling is complete, continue to render the remaining textures, such as the UI. After all rendering is complete, send the frame for display.
6. When the game exits, XEngine Kit automatically releases resources related to AI temporal upscaling. You do not need to manually manage the resources.

- The following figure shows the service process of integrating AI temporal upscaling using Vulkan graphics APIs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/PfrVw5X-QGKtZbz69ou7vA/en-us_image_0000002800270180.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E0F658FA45B07E529C3C28581B0A1C1FB0EA1D7C6248766B94D3BBDAEEC91C0)

1. When a user enters the game's initialization scene, call the HMS_XEG_EnumerateDeviceExtensionProperties API to query the list of features supported by XEngine Kit. Check whether the returned list contains XEG_TEMPORAL_UPSCALE_EXTENSION_NAME. If not, the current device does not support this feature, and the process ends.
2. Call the HMS_XEG_CreateTemporalUpscale API to create an AI temporal upscaling instance.
3. When the game is running, render the current frame texture to be upscaled.
4. After the upscaling textures have finished rendering—meaning the jittered main pass is complete and the depth, motion vector, and color input textures are ready—call the HMS_XEG_CmdRenderTemporalUpscale API to perform temporal upscaling.
5. After the upscaling rendering is complete, continue to render the remaining textures (such as the UI). Once the rendering is complete, the image is sent for display.
6. When the game exits, call the HMS_XEG_DestroyTemporalUpscale API to destroy the upscaling instance.

#### Development Procedure

This section uses the OpenGL ES and Vulkan graphics APIs as examples to describe the XEngine Kit integration process.

#### Configuring Your Project

During HAP compilation, the native layer's .so files must be built with a dependency on **libxengine.so** from the NDK.

- Header file reference
  To use the OpenGL ES AI temporal upscaling feature, include the following header files:
  ```
  #include "xengine/xeg_gles_extension.h"
  // ...
  #include "xengine/xeg_gles_temporal_upscale.h"
  ```
  To use the Vulkan AI temporal upscaling feature, include the following header files:
  ```
  #include "xengine/xeg_vulkan_extension.h"
  // ...
  #include "xengine/xeg_vulkan_temporal_upscale.h"
  ```
- Configure the **CMakeLists.txt** file.
  To use the OpenGL ES AI temporal upscaling feature, reference the **CMakeLists.txt** file of XEngine Kit. A sample snippet of the **CMakeLists.txt** file is shown below:
  ```
  find_library(
      # Set the name of the path variable.
      EGL-lib
      # Specify the name of the NDK library that you want CMake to locate.
      EGL
  )
  
  find_library(
      # Set the name of the path variable.
      GLES-lib
      # Specify the name of the NDK library that you want CMake to locate.
      GLESv3
  )
  
  find_library(
      # Set the name of the path variable.
      xengine-lib
      # Specify the name of the NDK library that you want CMake to locate.
      xengine
  )
  # ...
  target_link_libraries(nativerender PUBLIC
      ${EGL-lib} ${GLES-lib} ${xengine-lib}
      # ...
  )
  ```
  To use the Vulkan AI temporal upscaling feature, reference the **CMakeLists.txt** file of XEngine Kit. A sample snippet of the **CMakeLists.txt** file is shown below; for the complete example, please refer to the [Demo (XEngine Kit-Vulkan)](https://gitcode.com/harmonyos_samples/xengine-samplecode-vulkan-temporal-upscale-demo-cpp).
  ```
  find_library(
      # Set the name of the path variable.
      hilog-lib
      # Specify the name of the NDK library that you want CMake to locate.
      hilog_ndk.z
  )
  
  find_library(
      # Set the name of the path variable.
      libace-lib
      # Specify the name of the NDK library that you want CMake to locate.
      ace_ndk.z
  )
  
  find_library(
      # Set the name of the path variable.
      libnapi-lib
      # Specify the name of the NDK library that you want CMake to locate.
      ace_napi.z
  )
  
  find_library(
      # Set the name of the path variable.
      libuv-lib
      # Specify the name of the NDK library that you want CMake to locate.
      uv
  )
  
  # ...
  
  add_library(libassimp SHARED IMPORTED)
  set_target_properties(
          libassimp
          PROPERTIES
          IMPORTED_LOCATION
          ${CMAKE_CURRENT_SOURCE_DIR}/libs/arm64-v8a/libassimp.so
  )
  target_link_libraries(nativerender PUBLIC
      ${hilog-lib} ${libace-lib} ${libnapi-lib} ${libuv-lib} libnative_window.so libc++.a libktx librawfile.z.so libassimp ${xengine-lib}
  )
  ```

#### Integrating AI Temporal Upscaling of XEngine Kit (OpenGL ES)

EGL and OpenGL ES graphics APIs are used to set up the image rendering pipeline and integrate AI temporal upscaling at the native layer. The rendering results are displayed on the screen through [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

This section describes how to perform AI temporal upscaling by calling OpenGL ES graphics APIs.

Before calling XEngine Kit capabilities, you need to use [SysCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#what-is-systemcapability-syscap) to check whether your target device supports the **SystemCapability.Graphic.XEngine** system capability.

1. Call [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring) to obtain the extensions supported by XEngine Kit. The AI temporal upscaling APIs can be used only when the [XEG_TEMPORAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporal_upscale_extension_name) extension is supported.
  ```
  // Query GLES extensions supported by XEngine Kit.
  std::string extensionStr = (const char*)HMS_XEG_GetString(XEG_EXTENSIONS);
  std::vector<std::string> extensions;
  std::istringstream istringstream(extensionStr);
  std::string word;
  while (istringstream >> word) {
      extensions.push_back(word);
  }
      
  // ...
      
  // Check whether AI temporal upscaling is supported.
  if (std::find(extensions.begin(), extensions.end(), XEG_TEMPORAL_UPSCALE_EXTENSION_NAME) != extensions.end()) {
      // Normal processing logic.
      // ...
  } else {
      // Handle the error.
      // ...
  }
  ```
2. Call [HMS_XEG_TemporalUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_temporalupscaleparameter) to assign values to the AI temporal upscaling parameters.
  ```
  // m_lowResWidth and m_lowResHeight indicate the custom rendering width and height, respectively.
  GLuint inputSize[2] = {static_cast<GLuint>(m_lowResWidth), static_cast<GLuint>(m_lowResHeight)};
  // Set the actual width and height of the input texture for upscaling.
  HMS_XEG_TemporalUpscaleParameter(XEG_TEMPORAL_UPSCALE_INPUT_SIZE, inputSize);
  // Set the number of camera jitter cycles. The following uses 8 as an example.
  GLuint jitterNum = 8;
  HMS_XEG_TemporalUpscaleParameter(XEG_TEMPORAL_UPSCALE_JITTER_NUM, &jitterNum);
  // Set whether to enable depth inversion. Here, set it to GL_FALSE (indicating no).
  GLboolean isDepthReversed = GL_FALSE;
  HMS_XEG_TemporalUpscaleParameter(XEG_TEMPORAL_UPSCALE_DEPTH_REVERSED, &isDepthReversed);
  // Set whether to reset the historical frame data. The value true indicates yes and the value false indicates no. You are advised to set this parameter to true if upscaling was not applied to previous frames but is enabled for the current frame.
  GLboolean resetHistory = GL_TRUE;
  HMS_XEG_TemporalUpscaleParameter(XEG_TEMPORAL_UPSCALE_RESET_HISTORY, &resetHistory);
  // Set the blending balance between the current frame and historical frames (favoring the current frame minimizes ghosting but may cause flicker; favoring historical frames improves stability but may introduce ghosting artifacts). The value 0.5 is used as an example.
  GLfloat steadyLevel = 0.5;
  HMS_XEG_TemporalUpscaleParameter(XEG_TEMPORAL_UPSCALE_STEADY_LEVEL, &steadyLevel);
  ```
3. Call [HMS_XEG_RenderTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_rendertemporalupscale) for each frame to perform upscaling.
  Parameters **jitterX** and **jitterY** indicate the camera jitter offsets along the X and Y axes, respectively. They are derived from a low-discrepancy sequence similar to Halton.
  In this example, the Halton algorithm is used to calculate the jitter value. To be specific, a sequence in the range [0.0, 1.0] is first generated via the Halton algorithm, and then shifted by subtracting 0.5 to center the range to [-0.5, 0.5]. Finally, the elements in the sequence are divided by the input image resolution to obtain jitter values in UV coordinates.
  1. Use the Halton algorithm to generate the camera jitter required by each frame.
    ```
    // Halton algorithm example.
    float Model3DSponza::GetHaltonSequence(uint32_t index, uint32_t base)
    {
        float result = 0.0;
        float fraction = 1.0 / base;
    
        while (index > 0) {
            result += fraction * (index % base);
            index /= base;
            fraction /= base;
        }
        return result;
    }
    ```
    ```
    // frameNum indicates the number of the current frame. The value needs to be increased by 1 to determine the jitter value used by the current frame, until the jitter reaches the value specified by jitterNum.
    jitterX = GetHaltonSequence((frameNum % jitterNum) + 1, 2) - 0.5;
    jitterY = GetHaltonSequence((frameNum % jitterNum) + 1, 3) - 0.5;
    // jitterX and jitterY indicate the camera jitter in the X and Y directions, respectively.
    // u = u' - 0.5 * jitterX
    jitterX = jitterX / m_lowResWidth;
    // v = v' - 0.5 * jitterY
    jitterY = jitterY / m_lowResHeight;
    ```
  2. Call the AI temporal upscaling rendering API.
    ```
    // If upscaling is applied to the first frame, set resetHistory to true. Otherwise, set it to false.
    HMS_XEG_TemporalUpscaleParameter(XEG_TEMPORAL_UPSCALE_RESET_HISTORY, &resetHistory);
    
    // m_upscaleFBO indicates the custom frame buffer after upscaling.
    // m_highResWidth and m_highResHeight indicate the custom upscaling width and height, respectively.
    glBindFramebuffer(GL_FRAMEBUFFER, m_upscaleFBO);
    glViewport(0, 0, m_highResWidth, m_highResHeight);
    glScissor(0, 0, m_highResWidth, m_highResHeight);
    // m_lowLightColorTexture indicates the upscaling input texture.
    // m_lowGboDepth indicates the depth texture.
    // m_motionVectorTexture indicates a motion vector image. The motion vector is computed by subtracting the X and Y values of the NDC coordinates of the previous frame from those of the current rendered pixel.
    // m_dynamicMaskTexture indicates a dynamic mask image of the object. The format must be GL_RED or its compatible format. The valid value of the R channel is 0.0, 0.2, or 1.0, where 0.0 indicates static objects, 0.2 indicates moving objects such as people, and 1.0 indicates special effects or translucent objects.
    // jitterX indicates the jitter of the camera in the X direction. It is usually the sub-pixel jitter applied in the pre-rendering process on which upscaling depends and is included in the projection matrix of the camera.
    // In the NDC coordinate system, the value range is [–1/width, 1/width], where width is the width (number of pixels) of the inputTexture.
    // jitterY indicates the jitter of the camera in the Y direction. It is usually the sub-pixel jitter applied in the pre-rendering process on which upscaling depends and is included in the projection matrix of the camera.
    // In the NDC coordinate system, the value range is [–1/height, 1/height], where height is the height (number of pixels) of the inputTexture.
    HMS_XEG_RenderTemporalUpscale(m_lowLightColorTexture, m_lowGboDepth, m_motionVectorTexture, m_dynamicMaskTexture,
                                  -0.5 * jitterX, -0.5 * jitterY);
    ```

#### Integrating AI Temporal Upscaling of XEngine Kit (Vulkan)

Vulkan graphics APIs are used to set up the image rendering pipeline and integrate AI temporal upscaling at the native layer. The rendering results are displayed on the screen through [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

This section describes how to use AI temporal upscaling through Vulkan graphics APIs. For details about the sample code, please refer to the [sample code](https://gitcode.com/harmonyos_samples/xengine-samplecode-vulkan-temporal-upscale-demo-cpp).

Before calling XEngine Kit capabilities, you need to use [SysCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#what-is-systemcapability-syscap) to check whether your target device supports the **SystemCapability.Graphic.XEngine** system capability.

1. Call [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) to obtain the extensions supported by XEngine Kit. The AI temporal upscaling APIs can be used only when the [XEG_TEMPORAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_temporal_upscale_extension_name) extension is supported.
  ```
  // Query the Vulkan extensions supported by XEngine Kit.
  std::vector<std::string> supportedExtensions;
  uint32_t pPropertyCount;
  // physicalDevice indicates a Vulkan physical device. You need to initialize it.
  HMS_XEG_EnumerateDeviceExtensionProperties(physicalDevice, &pPropertyCount, nullptr);
  if (pPropertyCount > 0) {
      std::vector<XEG_ExtensionProperties> pProperties(pPropertyCount);
      if (HMS_XEG_EnumerateDeviceExtensionProperties(physicalDevice, &pPropertyCount,
          &pProperties.front()) == VK_SUCCESS) {
          for (auto ext : pProperties) {
              supportedExtensions.push_back(ext.extensionName);
          }
      }
  }
  // ...
  // Check whether AI temporal upscaling is supported.
  if (std::find(supportedExtensions.begin(), supportedExtensions.end(), XEG_TEMPORAL_UPSCALE_EXTENSION_NAME) ==
      supportedExtensions.end()) {
      // Handle the error.
      // ...
  }
  ```
2. Declare the instance handle.
  ```
  XEG_TemporalUpscale xegTemporalUpscale = nullptr;
  ```
3. Call [HMS_XEG_CreateTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_createtemporalupscale) to create an AI temporal upscaling instance.
  ```
  // lowResWidth and lowResHeight indicate the custom rendering width and height, respectively.
  VkRect2D srcRect2D;
  srcRect2D.offset.x = 0;
  srcRect2D.offset.y = 0;
  srcRect2D.extent.width = lowResWidth;
  srcRect2D.extent.height = lowResHeight;
  // highResWidth and highResHeight indicate the custom width and height after upscaling, respectively.
  VkRect2D dstRect2D;
  dstRect2D.offset.x = 0;
  dstRect2D.offset.y = 0;
  dstRect2D.extent.width = highResWidth;
  dstRect2D.extent.height = highResHeight;
  // XEG_TemporalUpscaleCreateInfo indicates the information required for creating an XEG_TemporalUpscale object.
  XEG_TemporalUpscaleCreateInfo createInfo;
  // Specify the size of the input image, that is, the size of the low-resolution image.
  createInfo.inputSize = srcRect2D.extent;
  // Specify the size of the output image, that is, the size of the high-resolution image.
  createInfo.outputSize = dstRect2D.extent;
  createInfo.outputRegion = dstRect2D;
  // Specify the color format of the output image.
  createInfo.outputFormat = VK_FORMAT_R8G8B8A8_UNORM;
  // jitterNum indicates the number of camera jitter cycles.
  createInfo.jitterNum = jitterNum;
  // Specify whether the depth value is inverted.
  createInfo.isDepthReversed = false;
  // device indicates the logical device. You need to initialize it.
  VkResult res = HMS_XEG_CreateTemporalUpscale(device, &createInfo, &xegTemporalUpscale);
  if (res != VK_SUCCESS) {
      // Handle the error.
      // ...
  }
  ```
4. Call [HMS_XEG_CmdRenderTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrendertemporalupscale) for each frame to deliver upscaling.
  Parameters **jitterX** and **jitterY** indicate the camera jitter offsets along the X and Y axes, respectively. They are derived from a low-discrepancy sequence similar to Halton.
  In this example, the Halton algorithm is used to calculate the jitter value. To be specific, a sequence in the range [0.0, 1.0] is first generated via the Halton algorithm, and then shifted by subtracting 0.5 to center the range to [-0.5, 0.5]. Finally, the elements in the sequence are divided by the input image resolution to obtain jitter values in UV coordinates.
  1. Use the Halton algorithm to generate the camera jitter required by each frame.
    ```
    float VulkanExample::GetHaltonSequence(uint32_t index, uint32_t base)
    {
        float result = 0.0;
        float fraction = 1.0 / base;
    
        while (index > 0) {
            result += fraction * (index % base);
            index /= base;
            fraction /= base;
        }
        return result;
    }
    ```
  2. Call the AI temporal upscaling rendering API.
    ```
    // Define an xegDescription object for XEG_TemporalUpscaleDescription.
    XEG_TemporalUpscaleDescription xegDescription;
    // inputColorView indicates the VkImageView of the upscaling input image you have created.
    xegDescription.inputImage = inputColorView;
    // inputDepthView indicates the VkImageView of the depth image you have created.
    xegDescription.depthImage = inputDepthView;
    // inputMotionVectorImageView indicates the VkImageView of the motion vector image you have created.
    xegDescription.motionVectorImage = inputMotionVectorImageView;
    // inputDynamicMaskView indicates the VkImageView of an object's dynamic mask image you have created.
    xegDescription.dynamicMaskImage = inputDynamicMaskView;
    // outputColorView indicates the VkImageView of the upscaling output image you have created.
    xegDescription.outputImage = outputColorView;
    // Make sure that the length of the generated low-discrepancy sequence is the same as that of jitterNum and is within the range of [-0.5, 0.5].
    xegDescription.jitterX = -jitterX;
    xegDescription.jitterY = -jitterY;
    // xegDescription.resetHistory indicates whether to reset historical frame data. true: reset; false: not reset.
    xegDescription.resetHistory = (frameNum == 0) ? true : false;
    // xegDescription.steadyLevel indicates the image's degree of bias towards the current frame or historical frames. The value range is [0.0, 1.0]. The following uses value 0.5 as an example.
    xegDescription.steadyLevel = 0.5;
    // drawCmdBuffers[currentBuffer] indicates the command buffer and needs to be initialized.
    HMS_XEG_CmdRenderTemporalUpscale(drawCmdBuffers[currentBuffer], xegTemporalUpscale, &xegDescription);
    ```
5. Call [HMS_XEG_DestroyTemporalUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroytemporalupscale) to destroy the instance.
  ```
  HMS_XEG_DestroyTemporalUpscale(xegTemporalUpscale);
  ```
