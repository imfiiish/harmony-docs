---
title: "Vulkan"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg-mv-vulkan
fileName: graphics-accelerate-fg-mv-vulkan
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service > Developing the Frame Generation Capability > Vertex Marking"
updated: "2026-12-02 11:47:24"
---
# Vulkan

#### Service Process

The following describes the service process of vertex marking for frame generation using Vulkan.

- Principle of motion estimation in enhanced mode
  In the development phase, you need to use the Vulkan API provided by the system's graphics driver library to add a start mark command and an end mark command before and after the draw calls to be marked. In the running phase, the vertex data processed by all marked draw calls is cached based on the Transform Feedback feature of Vulkan, and high-precision motion vectors are obtained after operations including vertex matching, motion estimation, and screen space projection. A predicted frame will finally be drawn. The following figure shows the process in the running phase.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/aJHHOYlGRESWgcINFIAhEw/en-us_image_0000002800110218.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=395D0E782411692F4E5CE2ECD79F8FDDDB44F463BC6DF133F5310C0F3D95C11D)
- Vertex marking principle
  A higher-precision motion vector map can be obtained for a marked object in the motion estimation phase, but at the expense of performance. It is essential to strike a balance between precision and performance. **You are advised to mark only moving objects in an image** because they only have a few vertices but their motion prediction is the most difficult. In this way, you can achieve an obvious image quality improvement without significantly compromising performance.
  **Mark the corresponding draw call in the rendering pass that affects the final depth buffer write.** For example, for a deferred pipeline, you are advised to mark draw calls in the gbuffer pass; for a forward pipeline with a pre-depth, you are advised to mark draw calls in the pre-depth pass; for a forward pipeline without a pre-depth, you are advised to mark draw calls in the base pass (also called forward pass). Do not mark draw calls for dynamic objects in the shadow map pass.

#### Development Procedure

The following describes an example of using the Vulkan graphics API for frame generation. For details about the code, see [Graphics Development Sample (Frame Generation with Vulkan)](https://gitcode.com/harmonyos_samples/frame-generation-vulkan-samplecode-clientdemo-cpp).

1. Configure the metadata. Set **GraphicsAccelerateKit_VBMV** to **true** to support vertex marking.
  ```
  {
      "module": {
          // Other configuration items...
          "metadata": [
              {
                  "name": "GraphicsAccelerateKit_VBMV",
                  "value": "true"
              }
          ]
      }
  }
  ```
2. Include header files.
  ```
  // Include the frame generation header file frame_generation_vk.h.
  #include <graphics_game_sdk/frame_generation_vk.h>
  ```
3. Create a query pool. Use **vkCmdBeginQuery** and **vkCmdEndQuery** to mark draw calls.
  ```
  // Define the variables.
  VkQueryPool queryPool;
  VkQueryPoolCreateInfo createInfo{};
  VkCommandBuffer cmd_buffer{};
  VkDevice device;
  VkQueryType VK_QUERY_TYPE_HISS_MOTION_VECTOR_DRAW_TRACKING_HUAWEI = static_cast<VkQueryType>(1000000000);
  
  // Create a query pool. Set queryCount to 1. After queryType configuration, the query pool is used only for vertex marking and cannot be used for managing queries.
  createInfo.sType = VK_STRUCTURE_TYPE_QUERY_POOL_CREATE_INFO;
  createInfo.queryType = VK_QUERY_TYPE_HISS_MOTION_VECTOR_DRAW_TRACKING_HUAWEI;
  createInfo.queryCount = 1;
  vkCreateQueryPool(device, &createInfo, nullptr, &queryPool);
  
  // Render frames cyclically.
  void DrawDynamicObject()
  {
      // Start to record vertex data before drawing a dynamic object.
      vkCmdBeginQuery(cmd_buffer, queryPool, 0, 0);
      // Draw the dynamic object.
      vkCmdDraw(cmd_buffer, 3, 1, 0, 0);
      // Stop recording vertex data after drawing the dynamic object.
      vkCmdEndQuery(cmd_buffer, queryPool, 0);
  }
  ```
