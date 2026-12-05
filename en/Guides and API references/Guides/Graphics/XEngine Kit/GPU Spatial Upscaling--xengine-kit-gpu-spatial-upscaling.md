---
title: "GPU Spatial Upscaling"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/xengine-kit-gpu-spatial-upscaling
fileName: xengine-kit-gpu-spatial-upscaling
lang: en
section: "Guides and API references > Guides > Graphics > XEngine Kit"
updated: "2026-12-02 11:47:06"
---
# GPU Spatial Upscaling

XEngine Kit provides the GPU spatial upscaling feature. Using single-frame input images, it performs super-sampling based on spatial neighborhood information, delivering low overhead with substantial gains. The recommended upscaling factor is [1.2, 1.5].

#### Constraints

- Phones are supported. Additionally, tablets and PCs/2-in-1 devices are supported starting from version 5.0.2(14), and TVs are supported starting from version 5.1.1(19). From version 26.0.1, cars are also supported.
- You can check whether the relevant extension is supported as follows:
  - For OpenGL ES, use the extension query API [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring).
  - For Vulkan, use the extension query API [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties).
  If the query result contains [XEG_SPATIAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatial_upscale_extension_name), the extension is supported. Otherwise, the extension is not supported.

#### API Description

The following lists OpenGL ES and Vulkan APIs for setting GPU spatial upscaling. For details about more setting and query APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine).

**OpenGL ES APIs:**

| API | Description |
| --- | --- |
| const GLubyte * HMS_XEG_GetString (GLenum name) | Queries XEngine OpenGL ES extensions. |
| GL_APICALL void GL_APIENTRY HMS_XEG_SpatialUpscaleParameter (GLenum pname, GLvoid *param) | Sets the input parameters for GPU spatial upscaling. |
| GL_APICALL void GL_APIENTRY HMS_XEG_RenderSpatialUpscale (GLuint inputTexture) | Executes the rendering command for GPU spatial upscaling. |

**Vulkan APIs:**

| API | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_EnumerateDeviceExtensionProperties (VkPhysicalDevice physicalDevice, uint32_t *pPropertyCount, XEG_ExtensionProperties *pProperties) | Queries XEngine Vulkan extensions. |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CreateSpatialUpscale (VkDevice device, const XEG_SpatialUpscaleCreateInfo *pXegSpatialUpscaleCreateInfo, XEG_SpatialUpscale *pXegSpatialUpscale) | Creates an **XEG_SpatialUpscale** object. |
| VKAPI_ATTR void VKAPI_CALL HMS_XEG_CmdRenderSpatialUpscale (VkCommandBuffer commandBuffer, XEG_SpatialUpscale xegSpatialUpscale, XEG_SpatialUpscaleDescription *pXegSpatialUpscaleDescription) | Records the rendering command for GPU spatial upscaling. |
| VKAPI_ATTR void VKAPI_CALL HMS_XEG_DestroySpatialUpscale (XEG_SpatialUpscale xegSpatialUpscale) | Destroys an **XEG_SpatialUpscale** object. |

#### Service Process

- The following figure shows the service process of integrating GPU spatial upscaling using OpenGL ES graphics APIs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/p7pVa61_QeeQWjgQHHnorw/en-us_image_0000002800110246.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9149039F288448283DBD2438CC19AC1569BB2F127BB44F93CB62920AF97EBD1C)

1. When a user enters the game's initialization scene, call the HMS_XEG_GetString API to query the list of features supported by XEngine Kit. Check whether the returned list contains XEG_SPATIAL_UPSCALE_EXTENSION_NAME. If not, the current device does not support this feature, and the process ends.
2. Call the HMS_XEG_SpatialUpscaleParameter API to set the upscaling parameters.
3. When the game is running, it renders the current frame texture to be upscaled.
4. When the rendering of the texture to be upscaled is completed, call the HMS_XEG_RenderSpatialUpscale API to perform upscaling on the texture.
5. When the upscaling rendering is completed, the game renders the remaining textures, such as the UI. Perform the final presentation operation after the frame rendering is completed.
6. When the game exits, the upscaling resources are automatically released.

- The following figure shows the service process of integrating GPU spatial upscaling using Vulkan graphics APIs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/n5tFryI3THyX4wXmEmnUHA/en-us_image_0000002828550141.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADEC39EC8624277291B6042C379D830DD32D0B832C7D0B992AD2A42494B43814)

1. When a user enters the game's initialization scene, call the HMS_XEG_EnumerateDeviceExtensionProperties API to query the list of features supported by XEngine Kit. Check whether the returned list contains XEG_SPATIAL_UPSCALE_EXTENSION_NAME. If not, the current device does not support this feature, and the process ends.
2. Call the HMS_XEG_CreateSpatialUpscale API to create an upscaling instance.
3. When the game is running, it renders the current frame texture to be upscaled.
4. When the rendering of the texture to be upscaled is completed, call the HMS_XEG_CmdRenderSpatialUpscale API to perform upscaling on the texture.
5. When the upscaling rendering is completed, the game renders the remaining textures, such as the UI. Perform the final presentation operation after the frame rendering is completed.
6. When the game exits, call HMS_XEG_DestroySpatialUpscale to destroy the upscaling instance.

#### Development Procedure

This section uses the OpenGL ES and Vulkan graphics APIs as examples to describe the XEngine Kit integration process.

#### Configuring Your Project

During HAP compilation, the native layer's .so files must be built with a dependency on **libxengine.so** from the NDK.

- Including the header files
  To use the OpenGL ES GPU spatial upscaling feature, include the following header files:
  ```
  #include "xengine/xeg_gles_extension.h"
  // ...
  #include "xengine/xeg_gles_spatial_upscale.h"
  ```
  To use the Vulkan GPU spatial upscaling feature, include the following header files:
  ```
  #include "xengine/xeg_vulkan_extension.h"
  // ...
  #include "xengine/xeg_vulkan_spatial_upscale.h"
  ```
- Compiling **CMakeLists.txt**
  To use the OpenGL ES GPU spatial upscaling feature, reference the **CMakeLists.txt** file of XEngine Kit. A sample snippet of the **CMakeLists.txt** file is shown below; for the complete example, please refer to the [Demo (XEngine Kit-GLES)](https://gitcode.com/harmonyos_samples/xengine-samplecode-gles-demo-cpp).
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
  To use the Vulkan GPU spatial upscaling feature, reference the **CMakeLists.txt** file of XEngine Kit. A sample snippet of the **CMakeLists.txt** file is shown below; for the complete example, please refer to the [Demo (XEngine Kit-Vulkan)](https://gitcode.com/harmonyos_samples/xengine-samplecode-vulkan-demo-cpp).
  ```
  find_library(
      # Set the name of the path variable.
      xengine-lib
      # Specify the name of the NDK library that you want CMake to locate.
      xengine
  )
  
  target_link_libraries(nativerender PUBLIC
      # ...
      ${xengine-lib}
  )
  ```

#### Integrating the GPU Spatial Upscaling Capability of XEngine Kit (OpenGL ES)

EGL and OpenGL ES graphics APIs are used to set up the image rendering pipeline and integrate GPU spatial upscaling at the native layer. The rendering results are displayed on the screen through [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

This section describes how to use GPU spatial upscaling through OpenGL ES graphics APIs. For details about the sample code, please refer to [Demo (XEngine Kit-GLES)](https://gitcode.com/harmonyos_samples/xengine-samplecode-gles-demo-cpp).

Before calling XEngine Kit capabilities, you need to use [SysCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#what-is-systemcapability-syscap) to check whether your target device supports the **SystemCapability.Graphic.XEngine** system capability.

1. Call the [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring) API to obtain the extensions supported by XEngine Kit. The GPU spatial upscaling APIs can be used only when the **XEG_SPATIAL_UPSCALE_EXTENSION_NAME** extension is supported.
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
  // Check whether GPU spatial upscaling is supported.
  if (std::find(extensions.begin(), extensions.end(), XEG_SPATIAL_UPSCALE_EXTENSION_NAME) != extensions.end()) {
      // Normal processing logic.
      // ...
  } else {
      // Handle the error.
      // ...
  }
  ```
2. Call the [HMS_XEG_SpatialUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_spatialupscaleparameter) API to assign values to the GPU spatial upscaling parameters.
  ```
  // m_lowResWidth and m_lowResHeight indicate the custom rendering width and height, respectively.
  // upscaleScissor indicates the sampling area of the upscaling input image.
  int upscaleScissor[4] = {0, 0, static_cast<int>(m_lowResWidth), static_cast<int>(m_lowResHeight)};
  
  // m_sharpness indicates the custom upscaling sharpening parameter.
  HMS_XEG_SpatialUpscaleParameter(XEG_SPATIAL_UPSCALE_SHARPNESS, &m_sharpness);
  HMS_XEG_SpatialUpscaleParameter(XEG_SPATIAL_UPSCALE_SCISSOR, upscaleScissor);
  ```
3. Call the [HMS_XEG_RenderSpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_renderspatialupscale) API to perform upscaling.
  ```
  // m_upscaleFBO indicates the custom framebuffer.
  glBindFramebuffer(GL_FRAMEBUFFER, m_upscaleFBO);
  // m_highResWidth and m_highResHeight indicate the custom upscaling width and height, respectively.
  glViewport(0, 0, m_highResWidth, m_highResHeight);
  glScissor(0, 0, m_highResWidth, m_highResHeight);
  // m_lowLightColorTexture indicates the texture attachment. You can customize this parameter as required.
  HMS_XEG_RenderSpatialUpscale(m_lowLightColorTexture);
  ```
  **m_upscaleFBO** indicates the framebuffer you have created, which will be bound to the texture. The image will be drawn onto the texture after you call the upscaling API.

#### Integrating GPU Spatial Upscaling of XEngine Kit (Vulkan)

Vulkan graphics APIs are used to set up the image rendering pipeline and integrate GPU spatial upscaling at the native layer. The rendering results are displayed on the screen through [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

This section describes how to use GPU spatial upscaling through Vulkan graphics APIs. For details about the sample code, please refer to [Demo (XEngine Kit-Vulkan)](https://gitcode.com/harmonyos_samples/xengine-samplecode-vulkan-demo-cpp).

Before calling XEngine Kit capabilities, you need to use [SysCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#what-is-systemcapability-syscap) to check whether your target device supports the **SystemCapability.Graphic.XEngine** system capability.

1. Call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to obtain the extensions supported by XEngine Kit. The GPU spatial upscaling APIs can be used only when the **XEG_SPATIAL_UPSCALE_EXTENSION_NAME** extension is supported.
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
  // Check whether GPU spatial upscaling is supported.
  if (std::find(supportedExtensions.begin(), supportedExtensions.end(), XEG_SPATIAL_UPSCALE_EXTENSION_NAME) ==
      supportedExtensions.end()) {
      // Handle the error.
      // ...
  }
  ```
2. Declare the instance handle.
  ```
  XEG_SpatialUpscale xegSpatialUpscale = nullptr;
  ```
3. Call the [HMS_XEG_CreateSpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_createspatialupscale) API to create an upscaling instance.
  ```
  // VkRect2D indicates the 2D area structure specified by Vulkan.
  // srcRect2D indicates the upscaling input texture area. You can customize this parameter as required.
  VkRect2D srcRect2D;
  // srcRect2D.offset.x and srcRect2D.offset.y indicate the offset from the origin.
  srcRect2D.offset.x = 0;
  srcRect2D.offset.y = 0;
  // srcRect2D.extent.width and srcRect2D.extent.height indicate the width and height of the input texture, respectively.
  // lowResWidth and lowResHeight indicate the custom rendering width and height, respectively.
  srcRect2D.extent.width = lowResWidth;
  srcRect2D.extent.height = lowResHeight;
  
  // dstRect2D indicates the upscaling output texture area. You can customize this parameter as required.
  VkRect2D dstRect2D;
  // dstRect2D.offset.x and dstRect2D.offset.y indicate the offset from the origin.
  dstRect2D.offset.x = 0;
  dstRect2D.offset.y = 0;
  // dstRect2D.extent.width and dstRect2D.extent.height indicate the width and height of the upscaling texture, respectively.
  // highResWidth and highResHeight indicate the custom width and height after upscaling, respectively.
  dstRect2D.extent.width = highResWidth;
  dstRect2D.extent.height = highResHeight;
  
  XEG_SpatialUpscaleCreateInfo createInfo;
  createInfo.format = VK_FORMAT_R8G8B8A8_UNORM;
  // sharpness indicates the custom sharpening parameter. Here, the value 0.2f is used as an example.
  createInfo.sharpness = 0.2f;
  createInfo.outputSize = dstRect2D.extent;
  createInfo.inputRegion = srcRect2D;
  createInfo.inputSize = srcRect2D.extent;
  createInfo.outputRegion = dstRect2D;
  // Logical device. You need to initialize it.
  HMS_XEG_CreateSpatialUpscale(device, &createInfo, &xegSpatialUpscale);
  ```
4. Call the [HMS_XEG_CmdRenderSpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderspatialupscale) API for each frame to deliver the upscaling command.
  ```
  XEG_SpatialUpscaleDescription xegDescription{0};
  // inputColorView indicates the VkImageView of the upscaling input image you have created.
  xegDescription.inputImage = inputColorView;
  // outputColorView indicates the VkImageView of the upscaling output image you have created.
  xegDescription.outputImage = outputColorView;
  // drawCmdBuffers[currentBuffer] indicates the command buffer and needs to be initialized.
  HMS_XEG_CmdRenderSpatialUpscale(drawCmdBuffers[currentBuffer], xegSpatialUpscale, &xegDescription);
  ```
5. Call the [HMS_XEG_DestroySpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyspatialupscale) API to destroy the instance.
  ```
  HMS_XEG_DestroySpatialUpscale(xegSpatialUpscale);
  ```
