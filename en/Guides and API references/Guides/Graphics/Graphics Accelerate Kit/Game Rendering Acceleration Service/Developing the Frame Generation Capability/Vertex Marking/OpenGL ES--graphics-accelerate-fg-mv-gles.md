---
title: "OpenGL ES"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg-mv-gles
fileName: graphics-accelerate-fg-mv-gles
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service > Developing the Frame Generation Capability > Vertex Marking"
updated: "2026-12-02 11:47:23"
---
# OpenGL ES

#### Service Process

The following describes the service process of vertex marking for frame generation using OpenGL ES.

- Principle of motion estimation in enhanced mode
  In the development phase, you need to use the OpenGL ES API provided by the system's graphics driver library to add a start mark command and an end mark command before and after the draw calls to be marked. In the running phase, the vertex data processed by all marked draw calls is cached based on the Transform Feedback feature of OpenGL ES, and high-precision motion vectors are obtained after operations including vertex matching, motion estimation, and screen space projection. A predicted frame will finally be drawn. The following figure shows the process in the running phase.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/Wm-PFtE-RMuOOxB5wTUWsg/en-us_image_0000002800270152.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=11BE8E40FE5EFEB1206D811873D6281A71DBADDB7AF52FE33A1E52DA3DCAC6E7)
- Vertex marking principle
  A higher-precision motion vector map can be obtained for a marked object in the motion estimation phase, but at the expense of performance. It is essential to strike a balance between precision and performance. **You are advised to mark only moving objects in an image** because they only have a few vertices but their motion prediction is the most difficult. In this way, you can achieve an obvious image quality improvement without significantly compromising performance.
  **Mark the corresponding draw call in the rendering pass that affects the final depth buffer write.** For example, for a deferred pipeline, you are advised to mark draw calls in the gbuffer pass; for a forward pipeline with a pre-depth, you are advised to mark draw calls in the pre-depth pass; for a forward pipeline without a pre-depth, you are advised to mark draw calls in the base pass (also called forward pass). Do not mark draw calls for dynamic objects in the shadowmap pass.

#### Development Procedure

The following describes an example of using the OpenGL ES graphics API for frame generation. For details about the code, see [Graphics Development Sample (Frame Generation with GLES)](https://gitcode.com/harmonyos_samples/frame-generation-gles-samplecode-clientdemo-cpp).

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
2. Define **glHint** extension macros and mark object vertices that require higher-precision motion vectors.
  ```
  // Include a header file.
  #include <GLES3/gl32.h>
  // Define the extension macros of glHint.
  #define GL_DRAWCALL_HINT 0x8193
  #define GL_START 0x8194
  #define GL_END 0x8195
  
  // Declare the number of vertices of a dynamic object.
  GLsizei vertices;
  
  // Render frames cyclically.
  void UpdateAndRenderOpaqueScene()
  {
      // Perform pre-processing.
      glHint(GL_DRAWCALL_HINT, GL_START); // Start to record vertex data before drawing the dynamic object.
      glDrawArrays(GL_TRIANGLES, 0, vertices); // Draw vertices of the dynamic object.
      glHint(GL_DRAWCALL_HINT, GL_END); // Stop recording vertex data after drawing the dynamic object.
      // Perform post-processing.
  }
  ```
  **GL_DRAWCALL_HINT**, **GL_START**, and **GL_END** are extension macros unique to HarmonyOS 5.0.x or later. They are only defined and implemented by HarmonyOS on phones and tablets equipped with Maleoon 910 GPU or later. Marking does not work for other chip platforms but does not affect normal app running.
