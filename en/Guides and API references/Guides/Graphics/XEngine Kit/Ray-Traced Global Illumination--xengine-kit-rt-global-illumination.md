---
title: "Ray-Traced Global Illumination"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/xengine-kit-rt-global-illumination
fileName: xengine-kit-rt-global-illumination
lang: en
section: "Guides and API references > Guides > Graphics > XEngine Kit"
updated: "2026-12-02 11:47:07"
---
# Ray-Traced Global Illumination

Starting from version 6.0.0(20), the ray-traced global illumination (RTGI) feature is supported.

XEngine Kit provides the RTGI feature, including dynamic diffuse global illumination (DDGI) and neural network global illumination (NNGI) algorithms.

#### Constraints

- Supported devices: This capability can be used on devices that support Vulkan ray tracing extensions [VK_KHR_acceleration_structure](https://docs.vulkan.org/refpages/latest/refpages/source/VK_KHR_acceleration_structure.html) and [VK_KHR_ray_query](https://docs.vulkan.org/refpages/latest/refpages/source/VK_KHR_ray_query.html).
- You can check whether the relevant extension is supported as follows:
  For Vulkan, use the extension query API [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties). If the query result contains **XEG_RTGI_EXTENSION_NAME**, the extension is supported. Otherwise, the extension is not supported.

#### Application Scenario

DDGI algorithm: It updates the probe illumination by frame based on the probe information in the viewport to implement real-time rendering of dynamic global illumination using ray tracing. In addition, it can be combined with device-cloud rendering to calculate dynamic global illumination based on the on-device ray tracing power. Based on the static global illumination information sent by the cloud, high-quality global illumination is generated in real time.

NNGI algorithm: It combines AI and ray tracing technologies to perform ray tracing rendering on a scene with a very small resolution (for example, 64 × 32), and then inputs the geometric data and ray tracing result of deferred rendering to the NPU to infer the global illumination result of the entire scene. In this way, the global illumination effect can be achieved with a small number of rays. In addition, based on the heterogeneous collaboration technology of Maleoon GPU, the NPU and GPU can work at the same time, reducing the overall latency.

#### API Description

The following lists APIs for RTGI setting. For details about more setting and query APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine).

| API | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_EnumerateDeviceExtensionProperties (VkPhysicalDevice physicalDevice, uint32_t *pPropertyCount, XEG_ExtensionProperties *pProperties) | Queries Vulkan extensions of XEngine Kit. |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CreateRTGI (VkDevice device, const void *pCreateInfo, XEG_RTGI *pRtGI) | Creates an **XEG_RTGI** object. |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CmdRenderRTGI (VkCommandBuffer commandBuffer, XEG_RTGI rtGI, const void *pDescription) | Records the rendering command. |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CmdSetSynchronization (VkCommandBuffer commandBuffer, const void *xegHandle) | Sets the synchronization signal and waits for the rendering result to be written to a specified image. When the RTGI feature is used, it is the GI rendering result that needs to be waited for before being written to a specified image. |
| VKAPI_ATTR void VKAPI_CALL HMS_XEG_DestroyRTGI (XEG_RTGI rtGI) | Destroys an **XEG_RTGI** object. |

#### DDGI Development Procedure

This section uses the Vulkan graphics APIs as an example to describe the XEngine Kit integration process.

#### Configuring Your Project

During HAP compilation, the native layer's .so files must be built with a dependency on **libxengine.so** from the NDK.

- Including the header files
  ```
  #include <xengine/xeg_vulkan_extension.h>
  // ...
  #include <xengine/xeg_vulkan_rtgi.h>
  ```
- Compiling **CMakeLists.txt**
  The following is part of the sample code of the **CMakeLists.txt** file:
  ```
  find_library(
      # Set the name of the path variable.
      xengine-lib
      # Specify the name of the NDK library that you want CMake to locate.
      xengine
  )
  # ...
  target_link_libraries(ohosmain PUBLIC
      # ...
      ${xengine-lib} RenderBehavior SceneLoader VulkanBase
  )
  ```

#### Service Process

- The following figure shows the main service process of integrating DDGI based on the Vulkan graphics API.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/Bvx2jRvARS6Mi6KYzetRgA/en-us_image_0000002800110252.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=F986B578B73BE15F6BB66A271A9855893565643355A093B9E1C8F42902BBF2BC)

1. When a user enters the game's initialization scene, call the HMS_XEG_EnumerateDeviceExtensionProperties API to query the list of features supported by XEngine Kit. Check whether the returned list contains XEG_RTGI_EXTENSION_NAME. If not, the current device does not support this feature, and the process ends.
2. Create the information required for DDGI and call the HMS_XEG_CreateRTGI API to create a DDGI instance.
3. When the game is running, render the textures required by the DDGI feature.
4. Call HMS_XEG_CmdRenderRTGI to execute the global illumination rendering task.
5. Call HMS_XEG_CmdSetSynchronization to set the synchronization signal and wait for the rendering result to be written to the specified image.
6. The game uses the global illumination textures to perform other rendering tasks, such as UI rendering. Perform the final presentation operation after the frame rendering is completed.
7. When the game exits, call the HMS_XEG_DestroyRTGI API to destroy the DDGI instance.

#### Integrating RT DDGI of XEngine Kit (Vulkan)

Vulkan graphics APIs are used to set up the image rendering pipeline and integrate RT DDGI at the native layer. The rendering results are displayed on the screen through [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

This section describes how to use RT DDGI through the Vulkan graphics APIs.

Before calling XEngine Kit capabilities, you need to use [SysCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#what-is-systemcapability-syscap) to check whether your target device supports the **SystemCapability.Graphic.XEngine** system capability.

1. Call [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) to obtain the extensions supported by XEngine Kit. The RT DDGI APIs can be used only when the **XEG_RTGI_EXTENSION_NAME** extension is supported.
  ```
  // Query the Vulkan extensions supported by XEngine Kit.
  std::vector<std::string> supportedExtensions;
  uint32_t propertyCount;
  // engineResource.physicalDevice physical device, which needs to be initialized.
  HMS_XEG_EnumerateDeviceExtensionProperties(engineResource.physicalDevice, &propertyCount, nullptr);
  if (propertyCount > 0) {
      std::vector<XEG_ExtensionProperties> properties(propertyCount);
      if (HMS_XEG_EnumerateDeviceExtensionProperties(engineResource.physicalDevice, &propertyCount,
          &properties.front()) == VK_SUCCESS) {
          for (auto ext : properties) {
              supportedExtensions.push_back(ext.extensionName);
          }
      }
  }
  // Check whether RT DDGI is supported.
  if (std::find(supportedExtensions.begin(), supportedExtensions.end(), XEG_RTGI_EXTENSION_NAME) ==
      supportedExtensions.end()) {
      // Handle the error.
      // ...
  }
  ```
2. Declare the instance handle.
  ```
  XEG_RTGI xegRTGI;
  ```
3. Call [HMS_XEG_CreateRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_creatertgi) to create an RT DDGI instance.
  ```
  // The rendering width (renderWidth), height (renderHeight), and scale factor (scaled) can be customized.
  VkExtent2D outputSize;
  outputSize.width = renderWidth;
  outputSize.height = renderHeight;
  VkExtent2D scaled;
  scaled.width = 1;
  scaled.height = 1;
  // Set the structure type to CREATE INFO.
  ddgiCreateInfo.sType = XEG_STRUCTURE_TYPE_DDGI_CREATE_INFO;
  // Specify the extension as null.
  ddgiCreateInfo.pNext = nullptr;
  // Set the quality mode to QUALITY.
  ddgiCreateInfo.qualityMode = XEG_RTGI_QUALITY_MODE_QUALITY;
  // Specify the maximum number of volumes to be rendered concurrently in the current scene. The value range is [1, 9].
  ddgiCreateInfo.numberVolume = VOLUME_NUMBER;
  // Specify the rendering resolution downscale factor. The recommended value range is [1, 4]. The value must be greater than or equal to 1.
  ddgiCreateInfo.scaledView = scaled;
  // Specify the rendering width and height of the output GI image.
  ddgiCreateInfo.viewSize = outputSize;
  // Specify whether to enable the device-cloud mode. The value true indicates yes and the value false indicates no.
  ddgiCreateInfo.enableCloud = false;
  HMS_XEG_CreateRTGI(engineResource.device, &ddgiCreateInfo, &xegRTGI);
  ```
4. Call [HMS_XEG_CmdRenderRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderrtgi) for each frame to execute the rendering command.
  ```
  // ddgiVolumeEntryParameters is an XEG_DDGIVolumeEntryParameters object.
  // Volume index, which must be unique. The value range is [0, 65535].
  ddgiVolumeEntryParameters[volumeID].volumeIndex = uint32_t(ddgiVolumePara[volumeID].volumeIndex);
  // Number of rays emitted by probes. The value range is [1, 1024].
  ddgiVolumeEntryParameters[volumeID].raysPerProbe = uint32_t(ddgiVolumePara[volumeID].raysPerProbe);
  // Maximum ray intersection distance.
  ddgiVolumeEntryParameters[volumeID].probeMaxRayDistance = 1000.0f;
  // Coordinates of the volume center.
  ddgiVolumeEntryParameters[volumeID].volumePosition[0] =
      ddgiVolumePara[volumeID].probeGridOrigin[0] + offsetX * ddgiVolumePara[volumeID].probeSpacing[0];
  ddgiVolumeEntryParameters[volumeID].volumePosition[1] =
      ddgiVolumePara[volumeID].probeGridOrigin[1] + offsetY * ddgiVolumePara[volumeID].probeSpacing[1];
  ddgiVolumeEntryParameters[volumeID].volumePosition[NUM_TWO] =
      ddgiVolumePara[volumeID].probeGridOrigin[NUM_TWO] +
      offsetZ * ddgiVolumePara[volumeID].probeSpacing[NUM_TWO];
  // Probe spacing. The value must be greater than 0.
  ddgiVolumeEntryParameters[volumeID].probeSpacing[0] = ddgiVolumePara[volumeID].probeSpacing[0];
  ddgiVolumeEntryParameters[volumeID].probeSpacing[1] = ddgiVolumePara[volumeID].probeSpacing[1];
  ddgiVolumeEntryParameters[volumeID].probeSpacing[NUM_TWO] =
      ddgiVolumePara[volumeID].probeSpacing[NUM_TWO];
  // Volume lighting channel mask.
  ddgiVolumeEntryParameters[volumeID].volumeLightingChannelMask = 0xFFFFFFFF;
  // Number of probes. The value range is [1, 32].
  ddgiVolumeEntryParameters[volumeID].volumeProbeGridCounts[0] =
      uint32_t(ddgiVolumePara[volumeID].probeCounts[0]);
  ddgiVolumeEntryParameters[volumeID].volumeProbeGridCounts[1] =
      uint32_t(ddgiVolumePara[volumeID].probeCounts[1]);
  ddgiVolumeEntryParameters[volumeID].volumeProbeGridCounts[NUM_TWO] =
      uint32_t(ddgiVolumePara[volumeID].probeCounts[NUM_TWO]);
  // Gamma correction factor for lighting. The value cannot be 0.
  ddgiVolumeEntryParameters[volumeID].volumeProbeIrradianceEncodingGamma =
      ddgiVolumePara[volumeID].irradianceGamma;
  // Historical weight of probe lighting. The value range is [0.0, 1.0].
  ddgiVolumeEntryParameters[volumeID].probeHysteresis = ddgiVolumePara[volumeID].historicalWeight;
  // Probe change threshold.
  ddgiVolumeEntryParameters[volumeID].probeChangeThreshold = 1.0;
  // Probe luminance threshold.
  ddgiVolumeEntryParameters[volumeID].probeBrightnessThreshold = 1.0;
  // Probe normal offset.
  ddgiVolumeEntryParameters[volumeID].volumeNormalBias = ddgiVolumePara[volumeID].biasNormal;
  // Probe view offset.
  ddgiVolumeEntryParameters[volumeID].volumeViewBias = ddgiVolumePara[volumeID].biasDir;
  // Volumetric lighting blending distance.
  ddgiVolumeEntryParameters[volumeID].volumeBlendDistance = 1.0;
  // Volumetric edge falloff range.
  ddgiVolumeEntryParameters[volumeID].volumeBlendDistanceBlack = 1.0;
  // Probe backface detection threshold.
  ddgiVolumeEntryParameters[volumeID].probeBackfaceThreshold = 1.0;
  // Minimum forward distance of the probe.
  ddgiVolumeEntryParameters[volumeID].probeMinFrontfaceDistance = 1.0;
  // Volumetric lighting scale factor. The value must be a non-negative value.
  ddgiVolumeEntryParameters[volumeID].volumeIrradianceScalar = 1.0;
  // Ray emission intensity multiplier. The value must be a non-negative value.
  ddgiVolumeEntryParameters[volumeID].emissiveMultiplier = 1.0;
  // Lighting intensity multiplier. The value must be a non-negative value.
  ddgiVolumeEntryParameters[volumeID].lightingMultiplier = ddgiVolumePara[volumeID].lightingMultiplier;
  // Specify whether to forcibly update all probes. If it is set to true, all probes are forcibly updated. If it is set to false, only some of the probes are updated.
  ddgiVolumeEntryParameters[volumeID].bForceUpdate = false;
  // probeSH[volumeID].textureImageView indicates the VkImageView of the user-created 3D image for storing the second-order spherical harmonic coefficients of the probe irradiance.
  // It stores the rendering output of the current API. By performing trilinear interpolation sampling on this rendering output, GI lighting values can be computed.
  ddgiVolumeEntryParameters[volumeID].probeIrradianceSH = probeSH[volumeID].textureImageView;
  ```
  ```
  // ddgiDescription is an XEG_DDGIDescription object.
  ddgiDescription.sType = XEG_STRUCTURE_TYPE_DDGI_DESCRIPTION;
  // Specify the extension as null.
  ddgiDescription.pNext = nullptr;
  // gBufferNormal.textureImageView indicates the VkImageView of the normal map you have created.
  ddgiDescription.inputNormalImage = gBufferNormal.textureImageView;
  // gBufferDepth.textureImageView indicates the VkImageView of the depth image you have created.
  ddgiDescription.inputDepthImage = gBufferDepth.textureImageView;
  // gBufferAlbedo.textureImageView indicates the VkImageView of the color and metallic image you have created.
  ddgiDescription.inputBasecolorMetallicImage = gBufferAlbedo.textureImageView;
  // rayDirection.textureImageView indicates the VkImageView of the emission direction image you have created.
  ddgiDescription.inputDirectionImage = rayDirection.textureImageView;
  // rayHitRadiance.textureImageView indicates the VkImageView of the ray intersection radiance and distance image you have created.
  ddgiDescription.inputRayRadianceDistanceImage = rayHitRadiance.textureImageView;
  // rayHitNormal.textureImageView indicates the VkImageView of the ray intersection normal and metallic image you have created.
  ddgiDescription.inputRayHitNormalAndMetallicImage = rayHitNormal.textureImageView;
  // probeRenderList.buffer indicates the VkBuffer of the input probe index buffer you have created.
  ddgiDescription.inputVolumeIndexAndProbeIndex = probeRenderList.buffer;
  // inputProbeCount indicates the number of input probes.
  ddgiDescription.inputProbeCount = inputProbeCount;
  // outputProbeList.buffer indicates the VkBuffer of the output probe index buffer you have created.
  ddgiDescription.outputVolumeIndexAndProbeIndex = outputProbeList.buffer;
  // outputProbeCount.buffer indicates the VkBuffer of the output probe count buffer you have created.
  ddgiDescription.outputProbeCount = outputProbeCount.buffer;
  // outputGIImage.textureImageView indicates the VkImageView of the global illumination image you have created.
  ddgiDescription.outputGIImage = outputGIImage.textureImageView;
  // VOLUME_NUMBER indicates the number of used volumes.
  ddgiDescription.enableVolumeNumber = VOLUME_NUMBER;
  ddgiDescription.pVolumeEntryParameters = ddgiVolumeEntryParameters.data();
  // ...
  HMS_XEG_CmdRenderRTGI(commandBuffer, xegRTGI, &ddgiDescription);
  ```
5. If the deferred rendering pipeline is used, after calling the [HMS_XEG_CmdRenderRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderrtgi) API, call the [HMS_XEG_CmdSetSynchronization](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdsetsynchronization) API to set the synchronization signal and wait for the GI rendering result to be written to the specified image. The [HMS_XEG_CmdSetSynchronization](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdsetsynchronization) API must be called for each frame.
  ```
  // Write the GI rendering result to the specified image.
  HMS_XEG_CmdSetSynchronization(commandBuffer, xegRTGI);
  ```
6. Call [HMS_XEG_DestroyRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyrtgi) to destroy the instance.
  ```
  if (xegRTGI != nullptr) {
      HMS_XEG_DestroyRTGI(xegRTGI);
  }
  ```

#### NNGI Development Procedure

This section uses the Vulkan graphics APIs as an example to describe the XEngine Kit integration process.

#### Configuring Your Project

During HAP compilation, the native layer's .so files must be built with a dependency on **libxengine.so** from the NDK.

- Including the header files
  ```
  #include "xengine/xeg_vulkan_extension.h"
  #include "xengine/xeg_vulkan_rtgi.h"
  ```
- Compiling **CMakeLists.txt**
  The following is part of the sample code of the **CMakeLists.txt** file:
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

#### Service Process

The following figure shows the main service process of integrating NNGI based on the Vulkan graphics API.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/KY1mjuTITGeI1rOze91yBQ/en-us_image_0000002828550147.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=21311DE59D8285AD8A593CC295714F57DAD86C5F86AA118F3B08BBA4A64E2DB9)

1. When a user enters the game's initialization scene, call the HMS_XEG_EnumerateDeviceExtensionProperties API to query the list of features supported by XEngine Kit. Check whether the returned list contains XEG_RTGI_EXTENSION_NAME. If not, the current device does not support this feature, and the process ends.
2. Create the information required for NNGI and call the HMS_XEG_CreateRTGI API to create an NNGI instance.
3. When the game is running, render the textures required by the NNGI feature.
4. Call HMS_XEG_CmdRenderRTGI to execute the global illumination rendering task.
5. Call HMS_XEG_CmdSetSynchronization to execute the training task.
6. The game uses the global illumination textures to perform other rendering tasks, such as UI rendering. Perform the final presentation operation after the frame rendering is completed.
7. When the game exits, call the HMS_XEG_DestroyRTGI API to destroy the NNGI instance.

#### Integrating RT NNGI of XEngine Kit (Vulkan)

Vulkan graphics APIs are used to set up the image rendering pipeline and integrate RT NNGI at the native layer. The rendering results are displayed on the screen through [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

This section describes how to use RT NNGI through Vulkan graphics APIs.

Before calling XEngine Kit capabilities, you need to use [SysCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#what-is-systemcapability-syscap) to check whether your target device supports the **SystemCapability.Graphic.XEngine** system capability.

1. Call [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) to obtain the extensions supported by XEngine Kit. The RT NNGI APIs can be used only when the **XEG_RTGI_EXTENSION_NAME** extension is supported.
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
      
  // Check whether RT NNGI is supported.
  if (std::find(supportedExtensions.begin(), supportedExtensions.end(), XEG_RTGI_EXTENSION_NAME) ==
      supportedExtensions.end()) {
      // Handle the error.
      // ...
  }
  ```
2. Declare the instance handle.
  ```
  XEG_RTGI xegRtgi;
  ```
3. Call [HMS_XEG_CreateRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_creatertgi) to create an RT NNGI instance.
  ```
  // XEG_NNGICreateInfo indicates the information required for creating an XEG_NNGI object.
  XEG_NNGICreateInfo xegNngiCreateInfo;
  // Set the structure type to CREATE INFO.
  xegNngiCreateInfo.sType = XEG_STRUCTURE_TYPE_NNGI_CREATE_INFO;
  // Specify the extension as null.
  xegNngiCreateInfo.pNext = nullptr;
  // Set the quality mode to QUALITY.
  xegNngiCreateInfo.qualityMode = XEG_RTGI_QUALITY_MODE_QUALITY;
  // NNGI_RENDER_WIDTH and NNGI_RENDER_HEIGHT indicate the resolution width and height of the specified inference input image, respectively.
  xegNngiCreateInfo.inferenceInputSize = {NNGI_RENDER_WIDTH, NNGI_RENDER_HEIGHT};
  // NNGI_IL_WIDTH and NNGI_IL_HEIGHT indicate the resolution width and height of the specified inference output image, respectively.
  xegNngiCreateInfo.inferenceOutputSize = {NNGI_IL_WIDTH, NNGI_IL_HEIGHT};
  // nngiPathtracer.width and nngiPathtracer.height indicate the resolution width and height of the specified training image, respectively.
  xegNngiCreateInfo.trainingSize = {nngiPathtracer.width, nngiPathtracer.height};
  // Logical device. You need to initialize it.
  VkResult res = HMS_XEG_CreateRTGI(device, &xegNngiCreateInfo, &xegRtgi);
  ```
4. Call [HMS_XEG_CmdRenderRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderrtgi) for each frame to execute the rendering command.
  ```
  // Set the structure type to NNGI DESCRIPTION.
  xegNNGIDescription.sType = XEG_STRUCTURE_TYPE_NNGI_DESCRIPTION;
  // Specify the extension as null.
  xegNNGIDescription.pNext = nullptr;
  // Set camera matrices for inference images. You need to initialize them for actual use. The following are examples only.
  memcpy(xegNNGIDescription.inferenceCameraViewMatrix, (float*)glm::value_ptr(camera->matrices.view),
         sizeof(xegNNGIDescription.inferenceCameraViewMatrix));
  memcpy(xegNNGIDescription.inferenceCameraProjectionMatrix, (float*)glm::value_ptr(camera->matrices.perspective),
         sizeof(xegNNGIDescription.inferenceCameraProjectionMatrix));
  // inputNormalView indicates the VkImageView of the inference input normal vector image you have created.
  xegNNGIDescription.inferenceInputNormalImage = inputNormalView;
  // inputDepthView indicates the VkImageView of the inference input depth image you have created.
  xegNNGIDescription.inferenceInputDepthImage = inputDepthView;
  // inputAlbedoView indicates the VkImageView of the inference input base color and metallic image you have created.
  xegNNGIDescription.inferenceInputBaseColorMetallicImage = inputAlbedoView;
  // outputGIView indicates the VkImageView of the inference output global illumination image you have created.
  xegNNGIDescription.inferenceOutputGIImage = outputGIView;
  // Set camera matrices for training images. You need to initialize them for actual use. The following are examples only.
  memcpy(xegNNGIDescription.trainingCameraViewMatrix, (float*)glm::value_ptr(trainCameraViewMatrix),
         sizeof(xegNNGIDescription.trainingCameraViewMatrix));
  memcpy(xegNNGIDescription.trainingCameraProjectionMatrix, (float*)glm::value_ptr(trainCameraProjMatrix),
         sizeof(xegNNGIDescription.trainingCameraProjectionMatrix));
  // inputPositionView indicates the VkImageView of the training input position image you have created.
  xegNNGIDescription.trainingInputPositionImage = inputPositionView;
  // inputNormalView indicates the VkImageView of the training input normal vector image you have created.
  xegNNGIDescription.trainingInputNormalImage = inputUnpacNormalView;
  // inputAlbedoNormalView indicates the VkImageView of the training input base color and metallic image you have created.
  xegNNGIDescription.trainingInputBaseColorMetallicImage = inputAlbedoNormalView;
  // inputTrainGIView indicates the VkImageView of the training input global illumination image you have created.
  xegNNGIDescription.trainingInputGIImage = inputTrainGIView;
  // xegNNGIDescription.isSceneUnbounded specifies whether the rendering scene is unbounded. Currently, only false is supported.
  xegNNGIDescription.isSceneUnbounded = false;
  // xegNNGIDescription.sceneAabb indicates the VkAabbPositionsKHR of the rendering bounding box range you have created.
  xegNNGIDescription.sceneAabb = {sceneAabbMin.x, sceneAabbMin.y, sceneAabbMin.z,
                                     sceneAabbMax.x, sceneAabbMax.y, sceneAabbMax.z};
  // ...
  if (useDDKNNGI && xegRtgi != nullptr) {
      VkResult res = HMS_XEG_CmdRenderRTGI(commandBuffer, xegRtgi, &xegNNGIDescription);
      // ...
  }
  ```
5. After calling the [HMS_XEG_CmdRenderRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdrenderrtgi) API, call the [HMS_XEG_CmdSetSynchronization](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdsetsynchronization) API to perform the training step. The [HMS_XEG_CmdSetSynchronization](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdsetsynchronization) API must be called for each frame.
  ```
  VkResult res = HMS_XEG_CmdSetSynchronization(commandBuffer, xegRtgi);
  ```
6. Call [HMS_XEG_DestroyRTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_destroyrtgi) to destroy the instance.
  ```
  if (xegRtgi != nullptr) {
      HMS_XEG_DestroyRTGI(xegRtgi);
  }
  ```
