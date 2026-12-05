---
title: "High-Performance GPU Sorting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/xengine-kit-high-performance-gpu-sorting
fileName: xengine-kit-high-performance-gpu-sorting
lang: en
section: "Guides and API references > Guides > Graphics > XEngine Kit > Maleoon API"
updated: "2026-12-02 11:47:08"
---
# High-Performance GPU Sorting

Starting from version 6.0.0(20), the high-performance GPU sorting feature is supported.

The High Performance Shaders (HPS) feature of XEngine Kit provides the GPU sorting capability. Compared with other sorting capabilities, this capability benefits from Huawei's Maleoon GPU with integrated hardware-software optimization, resulting in superior performance.

#### Constraints

You can check whether the relevant extension is supported as follows:

For Vulkan, use the extension query API [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties). If the query result contains **XEG_HPS_RADIX_SORT_EXTENSION_NAME**, the extension is supported. Otherwise, the extension is not supported.

#### API Description

The following APIs are required for high-performance GPU sorting. For details about these APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine).

| API | Description |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CreateHPS (VkDevice device, const XEG_HPSCreateInfo *pCreateInfo, XEG_HPS *pHps) | Creates an **XEG_HPS** instance. |
| VKAPI_ATTR void VKAPI_CALL HMS_XEG_DestroyHPS (XEG_HPS hps) | Destroys an **XEG_HPS** instance. |
| VKAPI_ATTR VkResult VKAPI_CALL HMS_XEG_CmdRadixSortHPS (VkCommandBuffer commandBuffer, XEG_HPS hps, const XEG_HPSRadixSortDescription *pDescription) | Records the HPS radix sort command. Before using this API, you need to call the **HMS_XEG_EnumerateDeviceExtensionProperties** API to check whether the **XEG_HPS_RADIX_SORT_EXTENSION_NAME** extension is supported. |

#### Service Process

- The following uses Vulkan app rendering as an example to describe the service process of high-performance GPU sorting.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/kyRaL6c_SO6NCVpyw5d6qg/en-us_image_0000002800270186.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C0D36007F48F8060594800454A6FB858CA719CD23CB4A9923E2F3A446CFDD0B)

1. The app calls the HMS_XEG_EnumerateDeviceExtensionProperties API to obtain the list of extension properties supported by XEngine Kit. Check whether the returned list contains XEG_HPS_RADIX_SORT_EXTENSION_NAME. If not, the current device does not support this feature, and the process ends.
2. The app prepares HPS-related resources (such as keyBuffer and valueBuffer).
3. The app calls the HMS_XEG_CreateHPS API to create an HPS instance.
4. The app calls the HMS_XEG_CmdRadixSortHPS API to record the sorting command and submit it to the GPU queue for execution.
5. When sorting is no longer needed, the app calls the HMS_XEG_DestroyHPS API to destroy the HPS instance and release GPU resources occupied by this instance. After the destruction, the HPS handle becomes invalid and cannot be used anymore.

#### Development Procedure

This section uses Vulkan app rendering as an example to describe how to develop high-performance GPU sorting.

#### Configuring Your Project

During HAP compilation, the native-layer .so files depend on related XEngine Kit libraries and header files provided in the NDK.

- Including header files
  ```
  #include "sort_implement.h"
  #include <algorithm>
  #include <xengine/xeg_vulkan_extension.h>
  #include <xengine/xeg_extension_defs.h>
  ```
- Adding library dependencies to **CMakeLists.txt**
  Add the following code to **CMakeLists.txt** to include the dependency on the XEngine Kit dynamic library:
  ```
  find_library(
      # Set the name of the path variable.
      xengine-lib
      # Specify the name of the NDK library that you want CMake to locate.
      xengine
  )
  
  target_link_libraries(nativerender PUBLIC
      # ...
      ${xengine-lib})
  ```

#### Integrating High-Performance GPU Sorting (Vulkan)

High-performance GPU sorting of XEngine Kit can be used independently. The related code is implemented at the native layer.

Before calling XEngine Kit capabilities, you need to use [SysCap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/syscap#what-is-systemcapability-syscap) to check whether your target device supports the **SystemCapability.Graphic.XEngine** system capability.

1. Call the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API to obtain the extensions supported by XEngine Kit. The high-performance GPU sorting APIs can be used only when the **XEG_HPS_RADIX_SORT_EXTENSION_NAME** extension is supported.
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
  // Check whether the XEngine Kit high-performance GPU sorting API is supported.
  if (std::find(supportedExtensions.begin(), supportedExtensions.end(), XEG_HPS_RADIX_SORT_EXTENSION_NAME) ==
      supportedExtensions.end()) {
      // Handle the error.
      // ...
      isSupportHPSSort = false;
  } else {
      isSupportHPSSort = true;
  }
  ```
2. Prepare HPS-related resources.
  ```
  VkDevice device;
  // ...
  VkQueue queue;
  ```
  ```
  struct {
      // Key to be sorted.
      vks::Buffer keyBuffer;
      // Value corresponding to the key.
      vks::Buffer valueBuffer;
      // Number of elements to be sorted.
      vks::Buffer gsCountIndirectBuffer;
  } sortBuffers;
  ```
3. Declare the instance handle.
  ```
  XEG_HPS xegHPS { VK_NULL_HANDLE };
  ```
4. Call the [HMS_XEG_CreateHPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_createhps) API to instantiate the handle.
  ```
  // Construct the input descriptor.
  XEG_HPSRadixSort sortEXT{
      XEG_STRUCTURE_TYPE_HPS_RADIX_SORT,
      nullptr
  };
      
  XEG_HPSCreateInfo info {};
  info.sType = XEG_STRUCTURE_TYPE_HPS_CREATE_INFO;
  info.pNext = &sortEXT;
  
  // Instantiate the handle.
  HMS_XEG_CreateHPS(device, &info, &xegHPS);
  ```
5. Construct the sorting descriptor and call the [HMS_XEG_CmdRadixSortHPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_cmdradixsorthps) API to record the sorting command.
  ```
  VkCommandBufferBeginInfo cmdBufInfo = vks::initializers::commandBufferBeginInfo();
  // Record the sorting command.
  VK_CHECK_RESULT(vkBeginCommandBuffer(drawCmdBuffers[currentBuffer], &cmdBufInfo));
      
  HMS_XEG_CmdRadixSortHPS(drawCmdBuffers[currentBuffer], xegHPS, &sortDescription);
      
  VK_CHECK_RESULT(vkEndCommandBuffer(drawCmdBuffers[currentBuffer]));
  ```
6. Submit the sorting command.
  ```
  // Submit the command buffer.
  VkResult res;
  {
      VkSubmitInfo submitInfo{};
      submitInfo.sType = VK_STRUCTURE_TYPE_SUBMIT_INFO;
      submitInfo.waitSemaphoreCount = 0;
      submitInfo.signalSemaphoreCount = 0;
      submitInfo.pSignalSemaphores = nullptr;
      submitInfo.commandBufferCount = 1;
      submitInfo.pCommandBuffers = &drawCmdBuffers[currentBuffer];
      submitInfo.pWaitSemaphores = nullptr;
      res = vkQueueSubmit(queue, 1, &submitInfo, nullptr);
  }
  if (res != VK_SUCCESS) {
      // Handle the error.
      // ...
  }
  // Wait until the execution is complete.
  vkDeviceWaitIdle(device);
  ```
7. Destroy the HPS instance.
  ```
  if (xegHPS) {
      HMS_XEG_DestroyHPS(xegHPS);
  }
  ```
