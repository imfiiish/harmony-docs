---
title: "AI Spatial Upscaling"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/xengine-kit-ai-spatial-upscaling
fileName: xengine-kit-ai-spatial-upscaling
lang: en
section: "Guides and API references > Guides > Graphics > XEngine Kit"
updated: "2026-12-02 11:47:06"
---
# AI Spatial Upscaling

Starting from API version 26.0.0, the Vulkan protocol is supported.

XEngine Kit provides the AI spatial upscaling capability. It uses AI inference to generate filtering parameters for upsampling based on single-frame images. By leveraging the cooperation between GPU and NPU, it achieves better image quality than GPU spatial upscaling. AI spatial upscaling is recommended when the upscaling factor is below 1.5x.

#### Constraints

- Phones are supported. Additionally, tablets and PCs/2-in-1 devices are supported starting from version 5.1.0(18), and TVs are supported starting from version 5.1.1(19). From version 26.0.1, cars are also supported.
- You can check whether the relevant extension is supported as follows:
  - For OpenGL ES, use the extension query API [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring).
  - For Vulkan, use the extension query API [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties).
  If the query result contains [XEG_NEURAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale_extension_name) or [XEG_NEURAL_UPSCALE2_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale2_extension_name), the extension is supported. Otherwise, the extension is not supported.

#### API Description

The following APIs are required for AI spatial upscaling. For details about these APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine).

**OpenGL ES APIs:**

| API | Description |
| --- | --- |
| const GLubyte * HMS_XEG_GetString(GLenum name) | Queries OpenGL ES extensions of XEngine Kit. |
| GL_APICALL void GL_APIENTRY HMS_XEG_NeuralUpscaleParameter(GLenum pname, GLvoid *param) | Sets the input parameters for AI spatial upscaling. |
| GL_APICALL void GL_APIENTRY HMS_XEG_RenderNeuralUpscale(GLuint inputTexture) | Executes the rendering command for AI spatial upscaling. |

**Vulkan APIs:**

| API | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_EnumerateDeviceExtensionProperties(VkPhysicalDevice physicalDevice, uint32_t *pPropertyCount, XEG_ExtensionProperties *pProperties) | Queries Vulkan extensions of XEngine Kit. |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CreateNeuralUpscale(VkDevice device, const XEG_NeuralUpscaleCreateInfo *pCreateInfo, XEG_NeuralUpscale *pNeuralUpscale) | Creates an **XEG_NeuralUpscale** object. |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CmdRenderNeuralUpscale(VkCommandBuffer commandBuffer, XEG_NeuralUpscale neuralUpscale, const XEG_NeuralUpscaleDescription *pDescription) | Records the rendering command for AI spatial scaling. |
| VKAPI_ATTR void VKAPI_CALL HMS_XEG_DestroyNeuralUpscale(XEG_NeuralUpscale neuralUpscale) | Destroys an **XEG_NeuralUpscale** object. |

#### Service Process

- The following figure shows the service process of integrating AI spatial upscaling using OpenGL ES graphics APIs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/RTwDF4SkTBiMSJXQeZfovA/en-us_image_0000002800110248.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B76A42A132407B242B53D7397630410A4BB14F7B405131F91B43AC658A9CEED8)

1. When a user enters the game scene, call the HMS_XEG_GetString API to query the list of features supported by XEngine Kit.
2. Check whether the returned list contains XEG_NEURAL_UPSCALE_EXTENSION_NAME or XEG_NEURAL_UPSCALE2_EXTENSION_NAME. If not, the current device does not support this feature, and the process ends.
3. If XEG_NEURAL_UPSCALE_EXTENSION_NAME is supported, create the input texture required for AI spatial upscaling through OH_NativeBuffer. If XEG_NEURAL_UPSCALE2_EXTENSION_NAME is supported, create a texture of the GL_TEXTURE_2D type.
4. Use the HMS_XEG_NeuralUpscaleParameter API to set the upscaling parameters.
5. During game runtime, render the texture that requires AI upscaling for each frame.
6. Call the HMS_XEG_RenderNeuralUpscale API to perform the upscaling operation; the upscaled result is automatically written into the currently bound framebuffer.
7. Continue with the subsequent rendering steps, such as drawing UI elements. Perform the final presentation operation after the frame rendering is completed.
8. When the game exits, release all resources created by the game; internal resources of XEngine Kit are released automatically.

- The following figure shows the service process of integrating AI spatial upscaling using Vulkan graphics APIs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/Ezjz1aMWQ7aivWHkUWiNDQ/en-us_image_0000002828550143.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=57076D3DF7A7F6AB50EBFBC942A692805D2F46DACFB225024A9E3D7C45E6473F)

1. When a user enters the game scene, call the HMS_XEG_EnumerateDeviceExtensionProperties API to query the list of features supported by XEngine Kit.
2. Check whether the returned list contains XEG_NEURAL_UPSCALE_EXTENSION_NAME. If not, the current device does not support this feature, and the process ends.
3. Call HMS_XEG_CreateNeuralUpscale to create an upscaling instance.
4. During game runtime, render the texture that requires AI upscaling for each frame.
5. Call HMS_XEG_CmdRenderNeuralUpscale to perform the upscaling operation.
6. Continue with the subsequent rendering steps, such as drawing UI elements. Perform the final presentation operation after the frame rendering is completed.
7. When the game exits, call HMS_XEG_DestroyNeuralUpscale to destroy the upscaling instance.

#### Development Procedure

This section uses the OpenGL ES and Vulkan graphics APIs as examples to illustrate how to integrate the AI spatial upscaling feature of XEngine Kit.

#### Configuring Your Project

During HAP compilation, the native layer's .so files must be built with a dependency on **libxengine.so** from the NDK.

- Including the header files
  To use the OpenGL ES AI spatial upscaling feature, include the following header files:
  ```
  #include "xengine/xeg_gles_extension.h"
  // ...
  #include "xengine/xeg_gles_neural_upscale.h"
  ```
  To use the Vulkan AI spatial upscaling feature, include the following header files:
  ```
  #include "xengine/xeg_vulkan_extension.h"
  // ...
  #include "xengine/xeg_vulkan_neural_upscale.h"
  ```
- Compiling **CMakeLists.txt**
  To use the OpenGL ES AI spatial upscaling feature, reference the **CMakeLists.txt** file of XEngine Kit. A sample snippet of the **CMakeLists.txt** file is shown below; for the complete example, please refer to the [Demo (XEngine Kit-GLES)](https://gitcode.com/harmonyos_samples/xengine-samplecode-gles-demo-cpp).
  ```
  find_library(
      # Set the name of the path variable.
      native-buffer-lib
      # Specify the name of the NDK library that you want CMake to locate.
      native_buffer
  )
  
  find_library(
      # Set the name of the path variable.
      native-window-lib
      # Specify the name of the NDK library that you want CMake to locate.
      native_window
  )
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
      ${native-window-lib}
      ${native-buffer-lib}
  )
  ```
  To use the Vulkan AI spatial upscaling feature, reference the **CMakeLists.txt** file of XEngine Kit. A sample snippet of the **CMakeLists.txt** file is shown below; for the complete example, please refer to the [Demo (XEngine Kit-Vulkan)](https://gitcode.com/harmonyos_samples/xengine-samplecode-vulkan-demo-cpp).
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
  
  find_library(
      # Set the name of the path variable.
      xengine-lib
      # Specify the name of the NDK library that you want CMake to locate.
      xengine
  )
  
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

#### Integrating the AI Spatial Upscaling Capability of XEngine Kit (OpenGL ES)

OpenGL ES and XEngine Kit graphics APIs are used to set up the image rendering pipeline and integrate AI spatial upscaling at the native layer. The rendering results are displayed on the screen through [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

This section describes how to use AI spatial upscaling through OpenGL ES graphics APIs. For details about the sample code, please refer to [Demo (XEngine Kit-GLES)](https://gitcode.com/harmonyos_samples/xengine-samplecode-gles-demo-cpp).

Before calling XEngine Kit capabilities, you need to use [SysCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#what-is-systemcapability-syscap) to check whether your target device supports the **SystemCapability.Graphic.XEngine** system capability.

1. Check the extension support status.
  Call the [HMS_XEG_GetString](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_getstring) API to obtain the extensions supported by XEngine Kit. APIs related to AI spatial upscaling can be used only if the returned result contains [XEG_NEURAL_UPSCALE_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale_extension_name) or [XEG_NEURAL_UPSCALE2_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale2_extension_name).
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
  // Check whether AI spatial upscaling is supported.
  if (std::find(extensions.begin(), extensions.end(), XEG_NEURAL_UPSCALE_EXTENSION_NAME) != extensions.end()) {
      // Normal processing logic.
      // ...
  } else {
      // Handle the error.
      // ...
  }
  
  // Check whether AI spatial upscaling 2 is supported.
  if (std::find(extensions.begin(), extensions.end(), XEG_NEURAL_UPSCALE2_EXTENSION_NAME) != extensions.end()) {
      // Normal processing logic.
      // ...
  } else {
      // Handle the error.
      // ...
  }
  ```
2. Create the input texture.
  During the upscaling workflow, create and render the input texture, and choose the texture creation method based on the supported extension type.
  - If XEG_NEURAL_UPSCALE_EXTENSION_NAME is supported, the input texture must be associated with OH_NativeBuffer.
  - If XEG_NEURAL_UPSCALE2_EXTENSION_NAME is supported, the input texture does not need to be associated with OH_NativeBuffer.
  ```
  // Obtain the function pointer.
  eglCreateImageKHR= reinterpret_cast<PFNEGLCREATEIMAGEKHRPROC>(eglGetProcAddress("eglCreateImageKHR"));
  // ...
  eglDestroyImageKHR = reinterpret_cast<PFNEGLDESTROYIMAGEKHRPROC>(eglGetProcAddress("eglDestroyImageKHR"));
  // ...
  glEGLImageTargetTexture2DOES=
      reinterpret_cast<PFNGLEGLIMAGETARGETTEXTURE2DOESPROC>(eglGetProcAddress("glEGLImageTargetTexture2DOES"));
  // ...
  
  // Create an upscaling input texture.
  unsigned int texture;
  glGenTextures(1, &texture);
  glBindTexture(GL_TEXTURE_2D, texture);
  // Set the texture wrapping and filtering parameters.
  glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST);
  glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST);
  glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE);
  glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE);
  // ...
  // If isNativeBuffer is true, the texture needs to be associated with OH_NativeBuffer. If isNativeBuffer is false, the texture does not need to be associated with OH_NativeBuffer.
  if (isNativeBuffer) {
      // When XEG_NEURAL_UPSCALE_EXTENSION_NAME is supported, associate the input texture with OH_NativeBuffer.
      // Create an OH_NativeBuffer.
      OH_NativeBuffer_Config config = {};
      // The rendering width and height are custom parameters.
      config.width = width;
      config.height = height;
      config.usage = NATIVEBUFFER_USAGE_CPU_READ | NATIVEBUFFER_USAGE_CPU_READ_OFTEN | NATIVEBUFFER_USAGE_HW_TEXTURE |
                     NATIVEBUFFER_USAGE_HW_RENDER | NATIVEBUFFER_USAGE_ALIGNMENT_512;
      config.format = NATIVEBUFFER_PIXEL_FMT_RGBA_8888;
      // m_lightNativeBufferHandle points to the OH_NativeBuffer instance and needs to be destroyed when it is no longer used.
      m_lightNativeBufferHandle = OH_NativeBuffer_Alloc(&config);
      if (m_lightNativeBufferHandle == nullptr) {
          // Handle the error.
          // ...
      }
      // m_nativeWindowBuffer points to the OHNativeWindowBuffer instance and needs to be destroyed when it is no longer used.
      m_nativeWindowBuffer = OH_NativeWindow_CreateNativeWindowBufferFromNativeBuffer(m_lightNativeBufferHandle);
      if (m_nativeWindowBuffer == nullptr) {
          // Handle the error.
          // ...
      }
      // m_eglImage points to the EGLImageKHR instance and needs to be destroyed when it is no longer used.
      m_eglImage = eglCreateImageKHR(eglGetCurrentDisplay(), EGL_NO_CONTEXT, EGL_NATIVE_BUFFER_OHOS,
                                        static_cast<EGLClientBuffer>(m_nativeWindowBuffer), nullptr);
      if (m_eglImage == nullptr) {
          // Handle the error.
          // ...
      }
      // Associate the upscaling input texture with eglImage.
      glEGLImageTargetTexture2DOES(GL_TEXTURE_2D, m_eglImage);
  } else {
      // When XEG_NEURAL_UPSCALE2_EXTENSION_NAME is supported, the input texture does not need to be associated with an OH_NativeBuffer instance.
      // internalformat is of the GLint type and specifies the number of color components in the texture, for example, GL_RGBA.
      // format is of the GLenum type and specifies the format of pixel data, for example, GL_RED.
      // type is of the GLenum type and specifies the type of pixel data, for example, GL_BYTE.
      glTexImage2D(GL_TEXTURE_2D, 0, internalformat, width, height, 0, format, type, NULL);
  }
  ```
3. Call [HMS_XEG_NeuralUpscaleParameter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_neuralupscaleparameter) to set the input parameters for AI spatial upscaling.
  ```
  // m_sharpness indicates the custom upscaling sharpening parameter.
  HMS_XEG_NeuralUpscaleParameter(XEG_NEURAL_UPSCALE_SHARPNESS, &m_sharpness);
  // upscaleScissor indicates the cropping window parameter of the upscaling input texture.
  HMS_XEG_NeuralUpscaleParameter(XEG_NEURAL_UPSCALE_SCISSOR, upscaleScissor);
  // Set the OH_NativeBuffer handle corresponding to the upscaling input texture.
  // isSupportNeural indicates whether XEG_NEURAL_UPSCALE_EXTENSION_NAME is supported.
  if (isSupportNeural) {
      HMS_XEG_NeuralUpscaleParameter(XEG_NEURAL_UPSCALE_INPUT_HANDLE, m_lightNativeBufferHandle);
  }
  ```
4. Call [HMS_XEG_RenderNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_renderneuralupscale) to perform AI spatial upscaling.
  ```
  // Bind the framebuffer for drawing the upscaling result. m_upscaleFBO indicates the custom framebuffer.
  glBindFramebuffer(GL_FRAMEBUFFER, m_upscaleFBO);
  // m_highResWidth and m_highResHeight indicate the custom upscaling width and height, respectively.
  glViewport(0, 0, m_highResWidth, m_highResHeight);
  // ...
  // Perform AI spatial upscaling. isSupportNeural indicates whether XEG_NEURAL_UPSCALE_EXTENSION_NAME is supported.
  if (isSupportNeural) {
      // m_lowLightNativeTexture is the upscaling input texture attachment associated with OH_NativeBuffer. It can be customized.
      HMS_XEG_RenderNeuralUpscale(m_lowLightNativeTexture);
  } else {
      // m_lowLightColorTexture is the upscaling input texture attachment. It can be customized.
      HMS_XEG_RenderNeuralUpscale(m_lowLightColorTexture);
  }
  ```
5. Destroy the relevant resources when upscaling rendering is not needed.
  ```
  // When XEG_NEURAL_UPSCALE_EXTENSION_NAME is supported, destroy the relevant resources.
  if (m_eglImage != nullptr) {
      eglDestroyImageKHR(eglGetCurrentDisplay(), m_eglImage);
      m_eglImage = nullptr;
  }
  
  if (m_nativeWindowBuffer != nullptr) {
      OH_NativeWindow_DestroyNativeWindowBuffer(m_nativeWindowBuffer);
      m_nativeWindowBuffer = nullptr;
  }
  
  if (m_lightNativeBufferHandle != nullptr) {
      OH_NativeBuffer_Unreference(m_lightNativeBufferHandle);
      m_lightNativeBufferHandle = nullptr;
  }
  // ...
  glDeleteTextures(1, &m_lowLightNativeTexture);
   
  // When XEG_NEURAL_UPSCALE2_EXTENSION_NAME is supported, destroy the relevant resources.
  glDeleteTextures(1, &m_lowLightColorTexture);
  ```

#### Integrating AI Spatial Upscaling of XEngine Kit (Vulkan)

Vulkan graphics APIs are used to set up the image rendering pipeline and integrate AI spatial upscaling at the native layer. The rendering results are displayed on the screen through [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

This section describes how to use AI spatial upscaling through Vulkan graphics APIs. For details about the sample code, please refer to [Demo (XEngine Kit-Vulkan)](https://gitcode.com/harmonyos_samples/xengine-samplecode-vulkan-demo-cpp).

Before calling XEngine Kit capabilities, you need to use [SysCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#what-is-systemcapability-syscap) to check whether your target device supports the **SystemCapability.Graphic.XEngine** system capability.

1. Call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to obtain the extensions supported by XEngine Kit.
  The AI spatial upscaling APIs can be used only when **XEG_NEURAL_UPSCALE_EXTENSION_NAME** is supported.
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
  // Check whether AI spatial upscaling is supported.
  if (std::find(supportedExtensions.begin(), supportedExtensions.end(), XEG_NEURAL_UPSCALE_EXTENSION_NAME) ==
      supportedExtensions.end()) {
      // Handle the error.
      // ...
  }
  ```
2. Declare the instance handle.
  ```
  XEG_NeuralUpscale xegNeuralUpscale = nullptr;
  ```
3. Call [HMS_XEG_CreateNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_createneuralupscale) to create an upscaling instance.
  ```
  // VkRect2D indicates the 2D area structure specified by Vulkan.
  // srcRect2D indicates the upscaling input texture area. You can customize this parameter as required.
  VkRect2D srcRect2D;
  // srcRect2D.offset.x and srcRect2D.offset.y indicate the offset from the origin.
  srcRect2D.offset.x = 0;
  srcRect2D.offset.y = 0;
  // srcRect2D.extent.width and srcRect2D.extent.height indicate the width and height of the input texture sampling area.
  // lowResWidth and lowResHeight indicate the custom rendering width and height, respectively.
  srcRect2D.extent.width = lowResWidth;
  srcRect2D.extent.height = lowResHeight;
  
  // dstRect2D indicates the upscaling output texture area. You can customize this parameter as required.
  VkRect2D dstRect2D;
  // dstRect2D.offset.x and dstRect2D.offset.y indicate the offset from the origin.
  dstRect2D.offset.x = 0;
  dstRect2D.offset.y = 0;
  // dstRect2D.extent.width and dstRect2D.extent.height indicate the width and height of the upscaling texture writing area.
  // highResWidth and highResHeight indicate the custom width and height after upscaling, respectively.
  dstRect2D.extent.width = highResWidth;
  dstRect2D.extent.height = highResHeight;
  
  XEG_NeuralUpscaleCreateInfo createInfo;
  
  createInfo.sType = XEG_STRUCTURE_TYPE_NEURAL_UPSCALE_CREATE_INFO;
  createInfo.pNext = nullptr;
  createInfo.inputRegion = srcRect2D;
  createInfo.inputSize = VkExtent2D{lowResWidth, lowResHeight};
  createInfo.outputSize = VkExtent2D{highResWidth, highResHeight};
  createInfo.outputRegion = dstRect2D;
  createInfo.outputFormat = VK_FORMAT_R8G8B8A8_UNORM;
  // device indicates the logical device. You need to initialize it.
  VkResult res = HMS_XEG_CreateNeuralUpscale(device, &createInfo, &xegNeuralUpscale);
  if (res != VK_SUCCESS) {
      // Handle the error.
      // ...
  }
  ```
4. Call [HMS_XEG_CmdRenderNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderneuralupscale) for each frame to deliver upscaling.
  ```
  XEG_NeuralUpscaleDescription xegDescription{};
  xegDescription.sType = XEG_STRUCTURE_TYPE_NEURAL_UPSCALE_DESCRIPTION;
  xegDescription.pNext = nullptr;
  // xegDescription.sharpness indicates the custom sharpening parameter. Here, the value 0.2f is used as an example.
  xegDescription.sharpness = 0.2f;
  // inputColorView indicates the VkImageView of the upscaling input image you have created.
  xegDescription.inputImage = inputColorView;
  // outputColorView indicates the VkImageView of the upscaling output image you have created.
  xegDescription.outputImage = outputColorView;
  // drawCmdBuffers[currentBuffer] indicates the command buffer and needs to be initialized.
  VkResult result = HMS_XEG_CmdRenderNeuralUpscale(drawCmdBuffers[currentBuffer], xegNeuralUpscale, &xegDescription);
  if (result != VK_SUCCESS) {
      // Handle the error.
      // ...
  }
  ```
5. Call [HMS_XEG_DestroyNeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyneuralupscale) to destroy the instance.
  ```
  HMS_XEG_DestroyNeuralUpscale(xegNeuralUpscale);
  ```
