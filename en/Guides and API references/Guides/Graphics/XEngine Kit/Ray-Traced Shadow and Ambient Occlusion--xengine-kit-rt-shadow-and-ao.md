---
title: "Ray-Traced Shadow and Ambient Occlusion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/xengine-kit-rt-shadow-and-ao
fileName: xengine-kit-rt-shadow-and-ao
lang: en
section: "Guides and API references > Guides > Graphics > XEngine Kit"
updated: "2026-12-02 11:47:07"
---
# Ray-Traced Shadow and Ambient Occlusion

Since version 6.0.0(20), the ray-traced shadow and ambient occlusion (AO) features are supported.

The VisibleMask feature of XEngine Kit provides out-of-the-box ray-traced shadow and AO rendering capabilities. Compared with traditional ray tracing implementations of these effects, XEngine Kit leverages hardware-software co-optimization on the Maleoon GPU to support the flexible entry ray tracing (FERT) intersection acceleration technology. This reduces the number of ray-geometry intersection calculations, thereby lowering GPU workload while delivering high-quality ray tracing effects. In addition, XEngine Kit uses the highly optimized temporal-spatial denoising technology to solve the noise issue introduced by insufficient rays during ray tracing rendering. This technology achieves high image quality with a small number of rays, lighter GPU workload for the same image quality, and better image quality under the same workload.

#### Constraints

- Supported devices: This capability can be used on devices that support Vulkan ray tracing extensions [VK_KHR_acceleration_structure](https://docs.vulkan.org/refpages/latest/refpages/source/VK_KHR_acceleration_structure.html) and [VK_KHR_ray_query](https://docs.vulkan.org/refpages/latest/refpages/source/VK_KHR_ray_query.html).
- You can check whether the relevant extension is supported as follows:
  For Vulkan, use the extension query API [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties). If the query result contains **XEG_RT_SHADOW_AO_EXTENSION_NAME**, the extension is supported. Otherwise, the extension is not supported.

#### API Description

The following APIs are required for ray-traced shadow and AO. For details about these APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine).

**Vulkan APIs:**

| API | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_EnumerateDeviceExtensionProperties (VkPhysicalDevice physicalDevice, uint32_t * pPropertyCount, XEG_ExtensionProperties * pProperties) | Queries Vulkan extensions of XEngine Kit. |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CreateRTVisibleMask (VkDevice device, const void *pCreateInfo, XEG_RTVisibleMask *pRTVisibleMask) | Creates an **XEG_RTVisibleMask** object. |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CmdRenderRTVisibleMask (VkCommandBuffer commandBuffer, XEG_RTVisibleMask rtVisibleMask, const void *pDescription) | Records the ray-traced VisibleMask rendering command. |
| VKAPI_ATTR void VKAPI_CALL HMS_XEG_DestroyRTVisibleMask (XEG_RTVisibleMask rtVisibleMask) | Destroys an **XEG_RTVisibleMask** object. |

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/-0TDhJlQSL-V9rVLDANRdA/en-us_image_0000002800270184.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=199A50656EA8C3BF442D500FDE00A6A694572F4A5AFA5639780533EBF0134C47)

1. When a user enters the game scene, call the HMS_XEG_EnumerateDeviceExtensionProperties API to query the list of features supported by XEngine Kit.
2. Check whether the returned list contains XEG_RT_SHADOW_AO_EXTENSION_NAME. If not, the current device does not support this feature, and the process ends.
3. Call the HMS_XEG_CreateRTVisibleMask API to create a VisibleMask instance.
4. During game runtime, each frame first renders the main scene's G-Buffer, which serves as the input for subsequent processing.
5. Call the HMS_XEG_CmdRenderRTVisibleMask API to execute the rendering command that generates the shadow and AO textures.
6. In the lighting stage of deferred rendering, sample the generated shadow and AO textures and combine them with the scene lighting information to compute the final color.
7. Continue with post-processing, UI rendering, and other subsequent steps. Perform the final presentation operation after the frame rendering is completed.
8. When the game exits, call the HMS_XEG_DestroyRTVisibleMask API to destroy the VisibleMask instance created in step 3 to avoid memory leaks.

#### Development Procedure

This section uses the integration in the deferred rendering pipeline of the Vulkan app as an example to describe how to develop the ray-traced shadow and AO features of XEngine Kit.

#### Configuring Your Project

During HAP compilation, the native-layer .so files depend on related XEngine Kit libraries and header files provided in the NDK.

- Including the header files
  ```
  #include "xengine/xeg_vulkan_extension.h"
  // ...
  #include "xengine/xeg_vulkan_rt_visible_mask.h"
  ```
- Adding library dependencies to **CMakeLists.txt**
  Add the following code to **CMakeLists.txt** to add the dependency on the dynamic link library of XEngine Kit:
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

#### Integrating Ray-Traced Shadow and Ambient Occlusion of XEngine Kit (Vulkan)

The effect APIs for ray-traced shadow (RTShadow) and ray-traced ambient occlusion (RTAO) of the VisibleMask feature of XEngine Kit need to work with the Vulkan API deferred rendering pipeline. The related code is implemented at the native layer, and the rendering result is displayed on the screen through [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

Before calling extension APIs of XEngine Kit, you need to use [SysCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#what-is-systemcapability-syscap) to check whether your target device supports the **SystemCapability.Graphic.XEngine** system capability.

1. Call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to obtain the extensions supported by XEngine Kit. The ray-traced shadow and AO APIs can be used only when [XEG_RT_SHADOW_AO_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rt_shadow_ao_extension_name) is supported.
  ```
  // Query the Vulkan extensions supported by XEngine Kit.
  std::vector<std::string> supportedExtensions;
  uint32_t propertyCount;
  // physicalDevice indicates a Vulkan physical device. You need to initialize it.
  HMS_XEG_EnumerateDeviceExtensionProperties(physicalDevice, &propertyCount, nullptr);
  if (propertyCount > 0) {
      std::vector<XEG_ExtensionProperties> properties(propertyCount);
      if (HMS_XEG_EnumerateDeviceExtensionProperties(physicalDevice, &propertyCount, &properties.front()) ==
          VK_SUCCESS) {
          for (auto ext : properties) {
              supportedExtensions.push_back(ext.extensionName);
          }
      }
  }
  // Check whether the ray-traced shadow and AO features are supported.
  if (std::find(supportedExtensions.begin(), supportedExtensions.end(), XEG_RT_SHADOW_AO_EXTENSION_NAME) ==
      supportedExtensions.end()) {
      // Handle the error.
      // ...
  }
  ```
2. Call the [HMS_XEG_CreateRTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_creatertvisiblemask) API to create an instance handle.
  ```
  // RTShadow and RTAO initialization information.
  XEG_RTShadowAOCreateInfo createInfo;
  createInfo.sType = XEG_STRUCTURE_TYPE_RT_SHADOWAO_CREATE_INFO;
  createInfo.pNext = nullptr;
  // GBuffer image size. renderWidth and renderHeight indicate the rendering width and height, respectively.
  createInfo.rtInputGbufferSize = {renderWidth, renderHeight};
  // Output RTShadow and RTAO image resolution, which must be proportional to the GBuffer image resolution.
  // visibleMaskWidth and visibleMaskHeight indicate the width and height of the visible mask, respectively.
  createInfo.rtShadowAOSize = {visibleMaskWidth, visibleMaskHeight};
  createInfo.enableRTShadow = true;
  createInfo.enableRTAO = true;
  // Set the denoiser quality mode to QUALITY.
  createInfo.denoiseMode = XEG_DENOISE_QUALITY_MODE_QUALITY;
  // Set the scene traversal mode to DEFAULT.
  createInfo.traversalMode = XEG_TRAVERSAL_MODE_DEFAULT;
  createInfo.aoOnlyInShadow = false;
  createInfo.reverseZ = false;
  // ...
  // device indicates the Vulkan device object of the current app and needs to be initialized.
  VkResult ret = HMS_XEG_CreateRTVisibleMask(device, &createInfo, &rtVisibleMaskQuality);
  if (ret != VK_SUCCESS) {
      // Handle the error.
      // ...
  }
  ```
3. Call [HMS_XEG_CmdRenderRTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderrtvisiblemask) for each frame to execute the rendering command.
  ```
  // Set RTShadow algorithm parameters.
  XEG_RTShadowParameters shadowParameters;
  // Set RTAO algorithm parameters.
  XEG_RTAOParameters aoParameters;
  // Set denoiser parameters.
  XEG_RTShadowAODenoiserParameters denoiserParameters;
  
  shadowParameters.rayTMax = 200.0f;
  shadowParameters.rayTMin = 1.0f;
  // m_lightDir indicates the light direction.
  shadowParameters.sunDirection[0] = m_lightDir.x;
  shadowParameters.sunDirection[1] = m_lightDir.y;
  shadowParameters.sunDirection[2] = m_lightDir.z;
  shadowParameters.raySourceAngleInDegree = 1.0f;
  shadowParameters.shadowCullMask = 0x5FF;
  shadowParameters.shadowCullDistance = 500.0f;
  
  aoParameters.rayTMax = 5.0f;
  aoParameters.rayTMin = 0.01f;
  aoParameters.aoIntensity = 0.5f;
  aoParameters.aoNormalBias = 0.5f;
  aoParameters.aoCullMask = 0x5FF;
  aoParameters.aoCullDistance = 500.0f;
      
  // Blending weight
  denoiserParameters.temporalBlendFactor = 0.075f;
  denoiserParameters.positionConstantDistance = 2.0f;
  denoiserParameters.spatialDenoiseTimes = 2;
  denoiserParameters.ghostingAlpha = 0.05;
  denoiserParameters.spatialNormalWeight = 1.0f;
  denoiserParameters.spatialMaxKernelStep = 1;
  
  // Input information for RTShadow and RTAO rendering.
  XEG_RTShadowAODescription description;
  description.sType = XEG_STRUCTURE_TYPE_RT_SHADOWAO_DESCRIPTION;
  description.pNext = nullptr;
  // inputDepthView indicates the VkImageView for the GBuffer depth image. You need to initialize it.
  description.inputDepthImage = inputDepthView;
  // inputNormalView indicates the VkImageView for the GBuffer normal image. You need to initialize it. For details about the normal format and encoding, please refer to the API reference.
  description.inputNormalImage = inputNormalView;
  description.inputMotionVectorImage = VK_NULL_HANDLE;
  // outputShadowAOView indicates the VkImageView that stores the RTShadow and RTAO rendering output of XEngine Kit. You need to initialize it.
  description.outputShadowAOImage = outputShadowAOView;
  // accelerationStructureBuilder.getTlas() indicates the top-level ray tracing acceleration structure of the scene. You need to initialize it.
  description.accelerationStructure = accelerationStructureBuilder.getTlas();
  // worldCameraOrigin indicates the actual position of the camera.
  glm::vec3 worldCameraOrigin = camera.position;
  // Replace the value with the actual X-coordinate of the camera position.
  description.worldCameraOrigin[0] = worldCameraOrigin.x;
  // Replace the value with the actual Y-coordinate of the camera position.
  description.worldCameraOrigin[1] = worldCameraOrigin.y;
  // Replace the value with the actual Z-coordinate of the camera position.
  description.worldCameraOrigin[2] = worldCameraOrigin.z;
  
  description.pRtShadowParameters = &shadowParameters;
  description.pRtAOParameters = &aoParameters;
  description.pRtShadowAODenoiserParameters = &denoiserParameters;
  GlmMatrix4ToFloat16(description.viewMatrix, camera.matrices.view);
  GlmMatrix4ToFloat16(description.projectionMatrix, camera.matrices.perspective);
  XEG_RTVisibleMask visibleMaskHandle = rtVisibleMaskQuality;
  if (IsVisibleMaskPerformanceMode()) {
      visibleMaskHandle = rtVisibleMaskPerformance;
  }
  // drawCmdBuffers[currentBuffer] command buffer. You need to initialize it.
  VkResult res = HMS_XEG_CmdRenderRTVisibleMask(drawCmdBuffers[currentBuffer], visibleMaskHandle, &description);
  if (res != VK_SUCCESS) {
      // Handle the error.
      // ...
  }
  ```
  ```
  for (uint32_t i = 0; i < images.size(); i++) {
  
      // Set the pipeline barrier to synchronize the read access to the RTShadow and RTAO rendering output.
      VkImageMemoryBarrier imageMemoryBarrier;
      imageMemoryBarrier.sType = VK_STRUCTURE_TYPE_IMAGE_MEMORY_BARRIER;
      imageMemoryBarrier.pNext = nullptr;
      imageMemoryBarrier.srcAccessMask = VK_ACCESS_SHADER_WRITE_BIT;
      // Set it based on the actual access mode.
      imageMemoryBarrier.dstAccessMask = VK_ACCESS_SHADER_READ_BIT;
      imageMemoryBarrier.oldLayout = VK_IMAGE_LAYOUT_UNDEFINED;
      imageMemoryBarrier.newLayout = VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL;
      imageMemoryBarrier.srcQueueFamilyIndex = VK_QUEUE_FAMILY_IGNORED;
      imageMemoryBarrier.dstQueueFamilyIndex = VK_QUEUE_FAMILY_IGNORED;
      // images[i] indicates the VkImage that stores the RTShadow and RTAO rendering output. You need to initialize it.
      imageMemoryBarrier.image = images[i];
      imageMemoryBarrier.subresourceRange.aspectMask = aspectMask;
      imageMemoryBarrier.subresourceRange.baseMipLevel = 0;
      imageMemoryBarrier.subresourceRange.levelCount = 1;
      imageMemoryBarrier.subresourceRange.baseArrayLayer = 0;
      imageMemoryBarrier.subresourceRange.layerCount = 1;
      imageMemoryBarriers.emplace_back(imageMemoryBarrier);
  }
  // Perform settings based on the actual access stage.
  vkCmdPipelineBarrier(commandBuffer, srcStage, dstStage, 0, 0,
      nullptr, 0, nullptr, imageMemoryBarriers.size(), imageMemoryBarriers.data());
  ```
  The following shader code snippet example demonstrates how to compute the color of the shading point when **outputShadowAOImage** (RTShadow and RTAO rendering output) is applied to the lighting computation process:
  ```
  // Sample code for the illumination fragment shader.
  // textureRayTracingOutputShadowAO needs to be bound as the output image of RTShadow and RTAO.
  layout (binding = 0) uniform sampler2D textureRayTracingOutputShadowAO;
  
  // color indicates the color value of the current shading point when RTShadow and RTAO are not considered.
  vec3 color;
  // Process of computing the color of the shading point.
  // ...
  // Sample the shadow and ambient occlusion texture. TexCoords indicates the UV coordinates of the current sampling point.
  vec2 shadowAO = texture(textureRayTracingOutputShadowAO, TexCoords).xy;
  float shadow = shadowAO.x;
  float ao = shadowAO.y;
  // finalColor indicates the final color value.
  vec3 finalColor = color * pow(ao, 2.0) * shadow;
  ```
4. Call [HMS_XEG_DestroyRTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyrtvisiblemask) to destroy the extension instance handle to release resources when the extension is no longer used or the app exits.
  ```
  HMS_XEG_DestroyRTVisibleMask(rtVisibleMaskQuality);
  ```
