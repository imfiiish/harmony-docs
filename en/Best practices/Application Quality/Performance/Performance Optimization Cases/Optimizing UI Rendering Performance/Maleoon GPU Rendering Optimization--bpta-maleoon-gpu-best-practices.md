---
title: "Maleoon GPU Rendering Optimization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-maleoon-gpu-best-practices
fileName: bpta-maleoon-gpu-best-practices
lang: en
section: "Best practices > Application Quality > Performance  > Performance Optimization Cases > Optimizing UI Rendering Performance"
updated: "2026-11-23 13:53:14"
---
# Maleoon GPU Rendering Optimization

#### Overview

The following provides guidance to maximize performance on the Maleoon GPU, helping you efficiently complete rendering tasks based on the optimization practices of Maleoon GPU. To achieve this goal, you need to use GPU analysis tools such as [Graphics Profiler](https://developer.huawei.com/consumer/en/doc/Tools-Guides/overview-0000001050741459) to find the current performance bottleneck, and optimize the performance based on the following two principles: (All optimization suggestions in this topic are based on the two basic optimization principles.)

1. Based on the software and hardware architecture of the Maleoon GPU, execute the driver and hardware modules concurrently to fully release the chip capability.
2. Use hardware capabilities to efficiently execute tasks, thereby reducing the chip load.

The following figure shows the basic process of graphics rendering.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/1u42Yw8LTwKmJRTGaWrnXw/en-us_image_0000002795404544.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F6CBFF658CB919589BDBF8C69DE2A9EE07F6A1F8D730A2DF2A207292D0DBA82)

Requirements for getting started:

Good understanding of standard graphics APIs such as [Vulkan](https://registry.khronos.org/vulkan/#apispecs) or [OpenGL ES](https://www.khronos.org/opengles/), and Shader encoding; basic knowledge of GPU performance optimization.

#### Optimizing the CPU

#### Memory

1. Allocating and Releasing Device Memory

This applies only to [Vulkan](https://registry.khronos.org/vulkan/#apispecs).

**vkAllocateMemory** uses delayed allocation (except protected memory) to prevent memory waste caused by the fact that the allocated memory is not actually used by the rendering thread. Before calling **vkBindImageMemory**/**vkBindBufferMemory**/**vkMapMemory** (if the memory supports the **VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT** attribute) to allocate the memory, call **vkAllocateMemory** to allocate the **device memory** object.

**[Recommended]**

Select the most suitable memory type for memory allocation as required, and allocate large blocks of memory of the same type for different types of resources (such as index buffer, vertex buffer, and uniform buffer) at a time based on user requirement, which improves allocation efficiency.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/XNFmmnWBTFi7Vh9QnI3WOg/en-us_image_0000002823964533.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B1F98184EC71BB669E5542B84A8FEAABBFA98F3F35B662AF752A4EA6B9D38E6)

- Use vkFreeMemory together with vkAllocateMemory to avoid memory leakage.
- Reuse the bound memory resources based on time division.
- If the CPU accesses the memory, use VK_MEMORY_PROPERTY_HOST_CACHED_BIT to apply for the memory.

**[Not recommended]**

Use **vkAllocateMemory** frequently. You can obtain the maximum number of memory allocation times supported by a device using the **maxMemoryAllocationCount limits**attribute.

**2. Accessing Device Memory**

This applies only to [Vulkan](https://registry.khronos.org/vulkan/#apispecs).

Based on the memory types described in **spec**, the following memory types are supported:

- VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT | VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT | VK_MEMORY_PROPERTY_HOST_COHERENT_BIT

- VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT | VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT | VK_MEMORY_PROPERTY_HOST_CACHED_BIT

- VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT | VK_MEMORY_PROPERTY_LAZILY_ALLOCATED_BIT

- VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT | VK_MEMORY_PROPERTY_PROTECTED_BIT

Different types of memory resources are used in different ways:

- The DEVICE_LOCAL | HOST_VISIBLE | HOST_COHERENT type is CPU non-cache memory, which is preferably used for CPU write-only resources.
- The DEVICE_LOCAL | HOST_VISIBLE | HOST_CACHED type should be accessed with the consistency considered. After the writing operation of this type, use the following APIs to synchronize the cache:
  - vkFlushMappedMemoryRanges: synchronizes the CPU modification to the GPU.
  - vkInvalidateMappedMemoryRanges: synchronizes the GPU memory update to the CPU.
  The preceding two operations consume certain performance.
- The DEVICE_LOCAL | LAZILY_ALLOCATED type allows only virtual address space but not physical pages to be allocated. If memory access exists, more physical pages are allocated on demand to support memory growth.
- The DEVICE_LOCAL | PROTECTED type classifies memory into protected device memory and unprotected device memory.
  - The protected device memory is visible only to the device (GPU) and is invisible to the host (CPU).
  - The unprotected device memory is visible to the device and host, which depends on the host visible attribute.

**[Recommended]**

- Use the DEVICE_LOCAL | HOST_VISIBLE | HOST_COHERENT memory for CPU write-only resources.
- Use the DEVICE_LOCAL | HOST_VISIBLE | HOST_CACHED memory for CPU readback resources.
- Use the DEVICE_LOCAL | LAZILY_ALLOCATED memory only for TRANSIENT_ATTACHMENT images.

**[Not recommended]**

Read data from the non-cache memory of the CPU frequently, which affects the performance.

#### Pipeline

This applies only to [Vulkan](https://registry.khronos.org/vulkan/#apispecs).

A pipeline is a set of states in the entire rendering process, including programmable shaders and non-programmable fixed function states. The parameter configuration of a pipeline affects the execution efficiency of the entire rendering process.

**1. Shader Stage**

**[Recommended]**

- In the shader, if the same sampler needs to be used to perform weighted processing (such as blurring processing) on the results of multiple samplings of the same texture and the weight and coordinates are mediump, you are advised to use the base sampling coordinates and multiple groups of offsets for sampling, and use a for loop to perform multiple sampling weighting operations. The base sampling coordinates, offset values, and weighted values must be uniform. For example, use the compilation constant or value from the uniform buffer (the number of loops is the compilation constant, and the maximum value is 64).
  ```
  vec2 baseCoord = vec2(0.0);
  vec2 offset[4] = {...};
  float weight[4] = {...};
  vec4 color = vec4(0.0);
  for (int i = 0; i < 4; i++) {
      color += weight[i] * texture(texSampler, baseCoord + offset[i]);
  }
  ```
- Use push constant to access a small amount of constant data in shader.
- Use the compile-time constant for the index subscript to access the uniform buffer array in the shader.
- Use the compile-time constant for the access position to access the uniform buffer in the shader.
- The product of the three dimensions of a workgroup size of the compute shader is an integer multiple of 32.
- In the fragment shader, use the input attribute as the sampling coordinate to perform sampling for less than or equal to eight times, and place all textures and samplers used for sampling in the same descriptor set.

**[Not recommended]**

- Use tessellation shader and geometry shader.
- Enable VkPhysicalDeviceProtectedMemoryFeatures::protectedMemory or VkPhysicalDeviceVulkan11Features::protectedMemory when creating a VkDevice.
- Use the discard command in the fragment shader to enable the depth test.
- Write gl_FragDepth in the fragment shader to enable the depth test.
- Write the storage image or storage buffer in the fragment shader to enable the depth test.
- Write gl_SampleMask in the fragment shader to enable the depth test.
- Use highp in fragment shader.
- Mismatch the output color value and the precision of the color attachment format in the fragment shader when blend needs to be enabled. For example, when the color format is VK_FORMAT_B10G11R11_UFLOAT_PACK32, for the R channel, the 11-bit float can represent the color more accurately when the expected color precision ranges from 0.0f to 1.0f. The larger the value, the lower the precision. When the expected colors of two adjacent pixels are 1024.0f and 1024.1f, 11 bits can accurately represent 1024.0f but cannot accurately represent 1024.1f. As a result, 1024.1f is stored as 1040.0f, causing sudden changes in the visual effect.

**2. Fixed State**

**[Recommended]**

- Arrange different vertex attributes continuously in the vertex buffer.
- Arrange the binding IDs of the vertex buffers to which different vertex attributes belong from 0 continuously. For example, if there are two vertex buffers, the performance is friendly when the binding IDs are set to 0 and 1, and the performance is not friendly when the binding IDs are set to 1 and 3.
- If the app needs to use vkCreateGraphicsPipelines for scenario preheating, fill the create info (mainly render pass, pipeline layout, blend state, multisample count and alpha to coverage) used in the actual scenario because the info affects the shader compilation. If the create info filled during preheating is inconsistent with the actual scenario, the pipeline cache does not take effect and preheating cannot be achieved.

**[Not recommended]**

Enable Alpha to Coverage when the depth test is enabled.

**[Impact]**

If multisample is enabled, multiple times of GPU running resources are consumed, reducing the execution efficiency.

#### Shader Compilation

This applies only to [OpenGL ES](https://www.khronos.org/opengles/).

It takes a long time to compile the shader for the first time (**glCompileShader**, **glLinkProgram**). If real-time compilation is performed during app running, frame freezing and frame loss may occur, affecting user experience.

**[Recommended]**

Compile the shader when the app is started.

**[Not recommended]**

Compile the shader in real time when the app is running.

#### Command Buffer

Command buffer usage flags affect the execution performance of the command buffer. When **SIMULTANEOUS_USE_BIT** is used, the execution performance of the command buffer deteriorates. If the secondary command buffer is used in a render pass, flags are not affected.

**[Recommended]**

Use **ONE_TIME_SUBMIT_BIT** flag to create a Command Buffer.

**[Not recommended]**

Use **SIMULTANEOUS_USE_BIT** for other types of command buffers except the secondary command buffer used in the render pass.

#### Draw Call Batching

The more the draw calls delivered by the game, the more the CPU overhead and the poorer the overall performance. It is recommended that the draw calls be combined to reduce the CPU overhead.

**[Recommended]**

Some typical scenarios for Draw call batching:

- Use the same shader but different resources.
  When the used resources such as vertex buffers or texture change, the draw can be combined by combining vertex buffers or using texture arrays.

- Use the same shader and mesh.
  Generally, multiple instances of the same geometric shape are used to draw stones, trees, and bushes. In this case, you are advised to use instance draw.

- Use Multi-Draw Indirect.

**[Not recommended]**

- Use a large number of draw calls with a small number of vertices.
- Change the pipeline status frequently, such as program and uniform. Try to process the draw calls corresponding to the same pipeline status in a centralized manner.

#### GPU Optimization

#### Vertex shading

**1. Precision**

To prevent the error of the subsequent shader stage from being amplified due to the deviation of the vertex shader position information, set the vertex shader precision on the Maleoon GPU to **highp**.

**[Recommended]**

Set the precision to **highp**.

**2. InstanceID**

**InstanceID** is often used in the calculation of the uniform buffer index value. In this case, the Maleoon GPU enables the **Single InstanceID** optimization based on whether the number of times of load mem can be effectively reduced. This optimization ensures that the **InstanceIDs** are consistent for tasks in the same group when they are running. In this way, the load mem of each group of tasks can obtain the corresponding data of the entire group by executing the first thread once. Further, if the size of all uniforms of the shader does not exceed 1024 bytes, the uniform buffer can be placed in the constant register. That is, the relative constant register specific to the Maleoon GPU can be used to replace the load mem operation, achieving optimal performance.

**[Recommended]**

- When InstanceID is used to calculate the uniform buffer index value, retain only valid data in the uniform buffer.
- If conditions permit, draw more points for each InstanceID to improve performance.
- When calculating the uniform buffer index value, do not use InstanceID in complex nesting.

**[Example]**

Original shader:

```
struct UnityType {
  vec4 MemberA[4];
  vec4 MemberB[4];
};
layout(std140) uniform UnityInstance {
  UnityType Array[32];
};
void main() {
  uint Idx = gl_InstanceID + uniformA.x;
  Idx = Idx << 2;
  TempVec.xy = uniformB.xy + Array[Idx / 4].MemberA[3].xy;
}
```

Recommended shader:

```
struct UnityType {
    vec4 MemberA[4];
};
layout(std140) uniform UnityInstance {
    UnityType Array[32];
};
void main() {
    uint Idx = gl_InstanceID + uniformA.x;
    Idx = Idx << 2;
    TempVec.xy = uniformB.xy + Array[Idx / 4].MemberA[3].xy;
}
```

**3. Vertex Layout**

The Maleoon GPU is based on the tile-based architecture, for which a separate pass (binning pass) is used only to calculate the vertex position of the vertex shader. Therefore, if the input vertex position-related attribute and all other attributes are stored in the same buffer, when the binning pass obtains the vertex shader input, a large amount of invalid input data is read because the continuous read granularity of the memory is large, and the memory bandwidth is greatly increased.

**[Recommended]**

Store vertex-related attributes in an independent buffer.

#### Per-Fragment Test

**Overdraw**

Overdraw is one of the core issues that affect the GPU performance. You can sort opaque primitives so that the subsequent primitives can be removed. The GPU also supports the removal solution that does not depend on primitive sorting at the hardware layer.

The Maleoon GPU has a set of hardware optimizations for the depth test. The main function is to supplement and optimize the depth test of the traditional graphics pipeline. The purpose is to remove some invalid drawing in advance based on coarser granularity blocks in the early stage, in this way, overheads of a next-stage pipeline are better reduced.

The **CompareOp** direction of a render pass is defined by the **CompareOp** direction of the draw that meets the depth culling condition for the first time. For example, if there are three draws in a render pass and their pass conditions for depth test are **less** (not meeting the culling constraint), **greater** (meeting the culling constraint), and **greater** (not meeting the culling constraint) respectively, the render pass performs depth culling in the **greater** direction.

**[Recommended]**

- Enable depth write enable if possible. If it is disabled, the depth removal value cannot be updated in the current draw. As a result, overdraw occurs.
- Use the same CompareOp for each draw in a render pass. When the CompareOp of a draw is opposite to the CompareOp of the main direction of the render pass, the depth culling and depth update cannot be performed in the current draw. As a result, overdraw occurs.
- The clear attachment should be placed at the beginning of a render pass or before the render pass is assigned with a major direction. If the clear attachment operation is performed for a draw after the main direction occurs, the depth culling and depth value update cannot be performed in this draw.

**[Not recommended]**

- When CompareOp of a draw is equal, not_equal, always, or never, the depth update of the draw cannot be performed.
- After the main direction of a render pass is determined, if CompareOp is always or not_equal in the subsequent process, depth culling cannot be performed and the depth culling value cannot be updated for the draw of always or not_equal and all subsequent draws.
- Enable both depth bound enable and depth write enable. In this case, depth culling and depth value update cannot be performed for the current draw and subsequent draws.
- Enable both blend write enable and depth write enable. In this case, the depth culling value cannot be updated for the current draw and subsequent draws, reducing the culling rate.
- Set discard, gl_SampleMask, gl_FragDepth, and alpha2coverage for the shader. In this case, the depth culling value of the current draw cannot be updated.
- When a render pass is bound to different groups of pipelines, the colorWriteMask of PipelineColorBlendAttachmentState may be inconsistent. As a result, the current draw cannot be deeply updated. If this condition is met and depth write enable is enabled, depth culling and depth value update cannot be performed for this draw and subsequent draws.

#### Fragment Shading

**1. Renderpass**

**1.1 Basic Configuration**

**Vulkan**

The Vulkan API defines the behavior of each attachment at the beginning and end of rendering. For example, **loadOp** defines how the GPU initializes the on-chip memory at the beginning of rendering, and **storeOp** defines whether to write data back to the main memory at the end of rendering.

**[Recommended]**

- If the initial content of the attachment is not depended on, set loadOp of the attachment to LOAD_OP_NONE for initialization.
- Set loadOp of the attachment to LOAD_OP_CLEAR to clear the memory.
- For an attachment that is not depended on, set storeOp to STORE_OP_NONE to save bandwidth.

**[Not recommended]**

- Use vkCmdClearColorImage or vkCmdClearDepthStencilImage to clear the image as an attachment.
- Use vkCmdClearAttachments to clear attachments.
- Use a shader to write a fixed color to clear the attachment.
- If the initial content of the attachment is not depended on, set loadOp of the attachment to LOAD_OP_LOAD.
- Configure unnecessary attachments.
- For an attachment that is not depended on, set storeOp to STORE_OP_STORE.

**OpenGL ES**

OpenGL ES does not have specific APIs to define the start and end of a render pass. Instead, the GPU driver infers the start and end based on the bound calls of the framebuffer.

The render pass of a framebuffer usually starts when the target of the framebuffer is bound as **GL_DRAW_FRAMEBUFFER** and ends when another framebuffer is bound as **GL_DRAW_FRAMEBUFFER**.

**[Recommended]**

- Add the glClear() function at the beginning of the full-screen render pass. If the glClear() function is not performed before a render pass, the GPU inserts a readback operation at the beginning of the render pass to read the initial content of the attachment from the memory to the GPU, which causes unnecessary bandwidth overheads.
- If the content of attachments is no longer needed in the subsequent rendering operation, call glInvalidateFramebuffer to notify the GPU. The GPU then performs optimization accordingly.

**[Not recommended]**

- Switch FBO back and forth.
  Each time the FBO is switched, the GPU needs to complete context switching, which causes overheads. Generally, unnecessary FBO switchovers are not frequently performed. However, some special scenarios can be easily ignored.
  For example, when you clear FBO A, start a new render pass on FBO B, and start rendering on FBO A, the first clear operation starts a render pass that contains only the clear operation. As a result, three render passes are executed, and extra readback operations are performed in the third rendering process. If the first clear operation is executed before the related FBO rendering, only two render passes are generated, and no extra readback operation is performed.
- Call glFlush and glFinish in a render pass, which causes performance overhead.
- When glReadPixels is used, the CPU waits until the GPU job execution is complete. Before the execution is complete, the CPU is in the blocked state, which damages the parallelism between the CPU and GPU.

**1.2 Multisample**

In most MSAA scenarios, the multisample attachment needs to be stored only in the on-chip memory of the GPU and does not need to be written back to the main memory. Instead, the multisample attachment needs to be parsed as a singlesample attachment and then written back to the main memory, that is, the extra bandwidth of the multisample attachment is never written back to the main memory, which improves efficiency.

**Vulkan**

**[Recommended]**

- Set loadOp of a multisample attachment to LOAD_OP_NONE or LOAD_OP_CLEAR.
- Set storeOp of a multisample attachment to STORE_OP_NONE.
- Set pResolveAttachments in subpass to parse a multisample to a singlesample.

**[Not recommended]**

- Set loadOp of a multisample attachment to LOAD_OP_LOAD.
- Set storeOp of a multisample attachment to STORE_OP_STORE.
- Use vkCmdResolveImage to parse a multisample image into a singlesample image.
- Perform resolve operations on the depth attachment.

**OpenGL ES**

**[Recommended]**

Use **GL_EXT_multisampled_render_to_texture** to resolve the on-chip multisampled data of the GPU and write the resolved data back to a non-multisampled texture.

**[Not recommended]**

Write the multisampled data back to the multisampled texture in the memory, and then call **glBlitFramebuffer** to resolve the data.

**2. Texture Prefetch**

Texture Prefetch is an acceleration technology for resource prefetch on Maleoon GPUs, which accelerates shader execution by pre-reading a sampling operation before the shader is executed.

**[Recommended]**

The Texture Prefetch in the shader must meet the following conditions:

- The sampling coordinates are input variables. If the fragment shader contains a sampling operation, the sampling coordinates are the result of the linear operation between the input variable and the immediate or uniform value. You can execute the linear operation in the vertex shader. For details, see [Example].
- The following sampling functions support texture prefetch.
  |  |
  | --- |
  | gvec4 texture(gsampler2D sampler, vec2 P, [float bias]); bias is imm value or some other uniform variable |
  | gvec4 textureLod(gsampler2D sampler, vec2 P, float lod); lod is imm value or some other uniform variable |
  | gvec4 textureProj(gsampler2D sampler, vec4(or vec3) P, [float bias]); bias = 0.0 (or no bias parameter) |
  | gvec4 textureLodOffset(gsampler2D sampler, vec2 P, float lod, ivec2 offset); lod is imm value or some other uniform variable |

**[Not recommended]**

Using coordinates from the vertex shader directly in if condition statements within the fragment shader for prefetching purposes can result in significant bandwidth overhead.

**[Example]**

Original shader:

```
// Vertex shader
#version 300 es
in vec4 in_position;
in vec2 in_coord;
out vec2 texCoord;
void main() {
    gl_Position = in_position;
    texCoord = in_coord;
}

// Fragment shader
#version 300 es
precision highp int;
precision highp float;
in vec2 texCoord;
uniform vec2 texOffset;
layout(location = 0) out highp vec4 fragColor0;
layout(location = 0) uniform highp sampler2D sampler0;
void main() {
    vec2 coord = texCoord + texOffset;
    fragColor0 = texture(sampler0, coord);
}
```

Recommended shader:

```
// Vertex shader
#version 300 es
in vec4 in_position;
in vec2 in_coord;
out vec2 texCoord;
uniform vec2 texOffset;
void main() {
    gl_Position = in_position;
    texCoord = in_coord + texOffset;
}

// Fragment shader
#version 300 es
precision highp int;
precision highp float;
in vec2 texCoord;
uniform vec2 texOffset;
layout(location = 0) out highp vec4 fragColor0;
layout(location = 0) uniform highp sampler2D sampler0;
void main() {
    fragColor0 = texture(sampler0, texCoord);
}
```

**3. Texture Reuse**

Texture Reuse is an instruction combination method. Because texture is frequently used in fragment shader and consumes a large number of resources, Maleoon GPU uses Texture Reuse to optimize 2D textures that meet conditions.

**[Recommended]**

Texture Reuse consists of three modes: TSLOOP, POLOOP, and OFFSETLOOP.

- TSLOOP: uses different samplers but the same texcoord.
  Recommended shader:
  ```
  highp vec4 t0 = texture(texture_unit0, texcoord, bias);
  highp vec4 t1 = texture(texture_unit1, texcoord, bias);
  highp vec4 t2 = texture(texture_unit2, texcoord, bias);
  highp vec4 t3 = texture(texture_unit3, texcoord, bias);
  ```
- POLOOP: uses the same sampler and texcoord but different offsets.
  The offset supports immediate mode.
  Recommended shader:
  ```
  vec4 t0 = texelFetchOffset(texture_unit0, texcoord0, lod, offset0);
  vec4 t1 = texelFetchOffset(texture_unit0, texcoord0, lod, offset1);
  vec4 t2 = texelFetchOffset(texture_unit0, texcoord0, lod, offset2);
  vec4 t3 = texelFetchOffset(texture_unit0, texcoord0, lod, offset3);
  ```
- OFFSETLOOP: uses the same sampler and texcoord base (texcoord0) but different offsets.
  The offset supports immediate and uniform modes.
  Recommended shader:
  ```
  vec4 t0 = texture(texture_unit0, texcoord0 + vec2(-0.25, 0), bias0);
  vec4 t1 = texture(texture_unit0, texcoord0 + vec2(0.0, 0.25), bias1);
  vec4 t2 = texture(texture_unit0, texcoord0 + vec2(0.0, 0.0), bias2);
  vec4 t3 = texture(texture_unit0, texcoord0 + vec2(-0.25, 0.25), bias3);
  ```

The three types of textures are reused by the Maleoon GPU to reduce the number of transmission times and power consumption.

**4. Advanced Sampling**

Texture Reuse is further optimized that the calculation result can be directly calculated in the sampling unit. POLOOP and OFFSETLOOP are supported.

**[Recommended]**

Based on different application scenarios of Texture Reuse, three advanced sampling optimizations are added: Convolution, Max, and Min.

- Convolution: performs convolution operations.
  The sampler supports **lowp** or **mediump**, and weight supports **mediump** and immediate or uniform mode.
  Recommended shader:
  ```
  uniform lowp/mediump sampler2D texture_unit0;
  uniform highp float w[4];
  vec4 t0 = texelFetchOffset(texture_unit0, texcoord0, lod, offset0);
  vec4 t1 = texelFetchOffset(texture_unit0, texcoord0, lod, offset1);
  vec4 t2 = texelFetchOffset(texture_unit0, texcoord0, lod, offset2);
  vec4 t3 = texelFetchOffset(texture_unit0, texcoord0, lod, offset3);
  vec4 conv_enable = w[0] * t0 + w[1] * t1 + w[2] * t2 + w[3] * t3;
  ```
- Max: obtains the maximum value.
  The sampler supports **lowp** or **mediump**.
  Recommended shader:
  ```
  uniform lowp/mediump sampler2D texture_unit0;
  vec4 t0 = texelFetchOffset(texture_unit0, texcoord0, lod, offset0);
  vec4 t1 = texelFetchOffset(texture_unit0, texcoord0, lod, offset1);
  vec4 t2 = texelFetchOffset(texture_unit0, texcoord0, lod, offset2);
  vec4 t3 = texelFetchOffset(texture_unit0, texcoord0, lod, offset3);
  vec4 max_enable = max(max(max(t0, t1), t2), t3);
  ```
- Min: obtains the minimum value.
  The sampler supports **lowp** or **mediump**.
  Recommended shader:
  ```
  uniform lowp/mediump sampler2D texture_unit0;
  vec4 t0 = texelFetchOffset(texture_unit0, texcoord0, lod, offset0);
  vec4 t1 = texelFetchOffset(texture_unit0, texcoord0, lod, offset1);
  vec4 t2 = texelFetchOffset(texture_unit0, texcoord0, lod, offset2);
  vec4 t3 = texelFetchOffset(texture_unit0, texcoord0, lod, offset3);
  vec4 min_enable = min(min(min(t0, t1), t2), t3);
  ```

For the three types of textures, Maleoon GPU further reduces the transmitted information and power consumption on the basis of reuse.

#### Blend

In Maleoon GPU, blend can be implemented using fixed functions (hardware acceleration) or shaders (software). The specific factors include the blend mode and the format of the color attachment for blend.

**[Recommended]**

- Set blend mode to add or sub.
  This feature applies only to Maleoon 910 GPUs.
- If the blend is not required for the app and the color attachment is in the following format, you are advised to set VkPipelineColorBlendAttachmentState::colorWriteMask to 0xf and assign values to the four color output channels of the attachment in the fragment shader.
  - A2R10G10B10_UINT_PACK32
  - A2R10G10B10_SINT_PACK32
  - A2B10G10R10_UINT_PACK32
  - A2B10G10R10_SINT_PACK32
  - A2R10G10B10_UNORM_PACK32
  - A2R10G10B10_SNORM_PACK32
  - A2B10G10R10_UNORM_PACK32
  - A2B10G10R10_SNORM_PACK32
  - R5G6B5_UNORM_PACK16
  - B5G6R5_UNORM_PACK16
  - R5G5B5A1_UNORM_PACK16
  - B5G5R5A1_UNORM_PACK16
  - A1R5G5B5_UNORM_PACK16
- If blend is not required for the app and the format of the color attachment is B10G11R11_UFLOAT_PACK32, you are advised to set VkPipelineColorBlendAttachmentState::colorWriteMask to 0x7 and assign values to the three output color channels corresponding to the attachment in the fragment shader.

**[Not recommended]**

- Set blend mode to min or max.
  This feature applies only to Maleoon 910 GPUs.

- If blend needs to be enabled for the app, the color attachment is in the following format:
  - R32_SFLOAT
  - R32G32_SFLOAT
  - R32G32B32_SFLOAT
  - R32G32B32A32_SFLOAT
  - R16_UNORM
  - R16G16_UNORM
  - R16G16B16_SNORM
  - R16G16B16A16_UNORM
- Enable blend for opaque primitives.

- Use a large number of EXT_shader_framebuffer_fetch in the shader, which affects the GPU's execution efficiency. It is recommended that you disable the framebuffer fetch function for Maleoon GPUs.
  - This applies only to OpenGL ES.
  - For Maleoon 920 and later GPUs, EXT_shader_framebuffer_fetch is recommended when a single triangle covers the full screen.

#### Transfer

This applies only to [Vulkan](https://registry.khronos.org/vulkan/#apispecs).

The **transfer** command is used to copy data on the GPU. Aligning data to a proper alignment and properly merging the copied areas help improve performance.

**[Recommended]**

- When vkCmdCopyImageToBuffer/vkCmdCopyImageToBuffer2 is used, align the address corresponding to the buffer offset to optimalBufferCopyOffsetAlignment (Unit: byte).
- When vkCmdCopyImageToBuffer/vkCmdCopyImageToBuffer2 is used, align the rowStride of the buffer to optimalBufferCopyRowPitchAlignment (Unit: byte).
- When vkCmdCopyImage/vkCmdCopyImage2/vkCmdBlitImage/vkCmdBlitImage2 is used, if the image format is FORMAT_D24_UNORM_S8_UINT and two aspects (copy/blit depth and stencil) are required, use a region and set aspectMask to VK_IMAGE_ASPECT_DEPTH_BIT | VK_IMAGE_ASPECT_STENCIL_BIT.

#### Compute

**1. Compute Shading**

**1.1 Workgroup size**

Adjusting the workgroup size is a simple and effective optimization method.

**[Recommended]**

- Adapt the compute shader in the app to the Maleoon GPU.
- When the workgroup size is 32 or 64, the Maleoon GPU runs more efficiently.

**1.2 Barrier**

Data parallelism and task parallelism are inevitably correlated, which need to wait for other tasks or data to perform the next calculation. In this case, the OpenCL synchronization mechanism is used, which is called Barrier.

**[Recommended]**

If the workgroup size is less than 32 (simd32), the hardware can ensure that all threads in the workgroup are in the same warp. Therefore, you can omit the workgroup-level barriers to improve performance.

**1.3 Loop Reduction**

Loop reduction uses OpenCL to effectively implement array summation. The Maleoon GPU supports the subgroup feature of Vulkan and OpenCL.

**[Recommended]**

Use the extensions of the subgroup feature to implement loop reduction.

**2. OpenCL**

**2.1 Available APIs**

As a framework that supports multiple computing devices, [OpenCL](https://registry.khronos.org/OpenCL/) provides APIs of multiple standards for different scenarios. To obtain better performance in Maleoon GPUs, the following OpenCL APIs are recommended.

**[Recommended]**

- Conduct a one-time compilation for kernels during app launch.
  Compile the OpenCL operator only once during app launch and save **binary** for later use. This reduces the time required for multiple compilations.
- Use as many work-items as possible for clEnqueueNDRangeKernel.
  The advantage of the GPU shader is multi-core and multi-thread operations. The number of work-items of **clEnqueueNDRangeKernel** should be as large as possible to give full play to the advantage of multi-warps.
- Use asynchronous operations to avoid CPU blocking caused by task submission and execution.
  Call **clFlush()** after calling one or more **clEnqueueNDRange()**, and then call **clWaitForEvent()**. The synchronization operation needs to wait on the CPU side after the task is delivered, blocking the CPU task execution.
- To obtain the optimal performance, set the workgroup size to 32, 64, or a multiple of 32.
- If the value of global size cannot be exactly divided by the value of workgroup size, supplement the value to the value of workgroup size or use non-uniform workgroup.
- To obtain the optimal OpenCL performance, poll the workgroup size to optimize the degree of parallelism.
- Use the extended features of cl_arm_import_memory_dma_buf.
  ```
  cl_mem clImportMemoryARM(cl_context context,
      cl_mem_flags flags,
      const cl_import_properties_arm *properties,
      void *memory,
      size_t size,
      cl_int *errorcode_ret);
  ```

**2.2 Kernel Operator**

Kernel operator is the core module of OpenCL. The writing of operators affects the performance of OpenCL programs in terms of data transmission between the host and device, degree of parallelism of operator execution, and memory access mode. To achieve better performance of the OpenCL kernel operator on the Maleoon GPU, the following recommended usage of the kernel operator is provided.

**[Recommended]**

- Use proper built-in functions.
  Generally, if the precision is acceptable, use built-in functions such as **half_or native_** to obtain better performance than mathematical functions.
  ```
  native_sin();
  native_cos();
  native_tan();
  native_divide();
  native_exp();
  native_sqrt();
  half_sqrt();
  ```

- Use the optimal compilation option.
  For scenarios with lower precision and heavy computing unit load, use **-cl-fast-relaxed-math**.
- Combine some small kernels that have high data similarity.
  If there are a series of operators that have high data similarity and simple logic in the process, combine small kernels properly. However, do not combine operators whose data does not depend on each other.
- Split some complex operators.
  If the logic of some operators has a large number of barriers or the register usage is too high, you can split these operators to reduce the number of registers used by a single operator and improve the parallelism of warp.
- Use vectorization operations in operators to avoid quantization of loaded data.
  Use vectorized logic such as **vload16()** to improve data loading efficiency and the number of EU instructions.
- Use a correct data type.
  - Use the data type as small as possible to reduce the amount of data to be loaded.
  - If the precision is acceptable, use ushort or uchar to replace int.
- Centralize temporary variables in the OpenCL operator to prevent register overflow.
  Do not use a large number of temporary variables in the OpenCL operator. Use them in a centralized manner to reduce the use of registers. When the number of registers used in assembly instructions exceeds 64, the parallelism of warp is greatly reduced.
- Use constant registers in the operator. (Use the restrict and const keywords for the input buffer.)
  If the **const** keyword is used in the operator, the register can be optimized as a constant register during compilation.
- Replace online compilation with offline binary compilation.
  Use the **hv_clcc** offline binary compilation to reduce the binary compilation time and improve the overall performance.
- Align vload3 data operations with vector4.
  When the global memory is loaded by using vload3, the memory data needs to be aligned based on the vector4 format.
- Use constant and __attribute__(max_constant_size (number of bytes)), and use the FAU constant register.
  For the uniform buffer, use the **constant** and **max_constant_size** keywords to store related parameters to the FAU constant register to save the execution time of loading data by multiple threads.

**[Not recommended]**

- Perform unnecessary type conversion in the operator.
  If data types are converted in an operator, the data alignment format may change. In this case, extra operations are required during data loading, which reduces the execution efficiency.
- If the data type is converted in the operator, the read-only buffer optimization cannot be used.
  For the global memory, do not convert data in the algorithm. For example, if the input global memory is **int** or **short**, do not convert it to **char**, add an offset, and then convert it to **int** or **short**. Otherwise, the read-only buffer optimization cannot be used, and the advantage of high bandwidth of the read-only buffer cannot be utilized.
- Use a large number of branch logics in the operator.
  Use the same jump branch for multiple threads in the warp. If the algorithm contains too many branches, such as switch, if, and while, the threads in the warp use different branch logic. As a result, ALU goes through all branch logics, reducing the operator performance.
- Use a large number of atomic operations in the operator.
  If a large number of atomic operations of the global memory are used in an operator, the parallelism of the warp is reduced. You are advised to use atomic operations of the shared memory.

#### Window System Integration

This applies only to [Vulkan](https://registry.khronos.org/vulkan/#apispecs).

Use **vkCreateSwapchainKHR** to create a swap chain to display the drawing result. You can use **minImageCount** of **VkSwapchainCreateInfoKHR** to customize the number of available images in the swap chain. The app applies for an available image resource from the swap chain through **vkAcquireNextImageKHR**, executes the drawing task, and sends the drawn image back to the swap chain through **vkQueuePresentKHR** to display the drawing result.

You can define a large **minImageCount** to ensure that available image resources can be allocated each time. However, if the GPU can complete drawing within a time much shorter than Vsync, this behavior may cause image tearing and significantly increase the memory overhead. If the drawing task load is heavy and the GPU cannot complete drawing within a Vsync period, a small **minImageCount** value such as **2** will significantly reduce the frame rate.

**[Recommended]**

- Set minImageCount to 2 in low load mode.
- Set minImageCount to 3 or 4 in heavy load mode.
- Call vkAcquireNextImageKHR before the last vkCmdBeginRenderPass (which is used to prepare the render target to present) of the current frame.
- Ensure that the preTransform value of the swap chain matches the currentTransform value returned by vkGetPhysicalDeviceSurfaceCapabilityKHR.
- If vkAcquireNextImageKHR or vkQueuePresentKHR returns VK_SUBOPTIMAL_KHR or VK_ERROR_OUT_OF_DATE_KHR, you are advised to rebuild the swap chain based on the surface attribute change.

#### Resource

**1. Texture**

**1.1 HEBC**

HEBC is a unique hardware compression algorithm of the Maleoon GPU, which stores texture data in a lossless compression format and reduces the power consumption and bandwidth of data transmission. To enable HEBC, refer to the following recommendations:

**Vulkan**

**[Recommended]**

- The Image tiling must be optimal.
- The image type must be IMAGE_TYPE_2D.
- The value of Image usage can only be one of the following:
  - IMAGE_USAGE_COLOR_ATTACHMENT_BIT
  - IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT
  - IMAGE_USAGE_SAMPLED_BIT
  - IMAGE_USAGE_TRANSFER_SRC_BIT
  - IMAGE_USAGE_INPUT_ATTACHMENT_BIT
  - IMAGE_USAGE_TRANSFER_DST_BIT
- The formats supported by images are as follows:
  | No. | Supported Formats |
  | --- | --- |
  | 1 | FORMAT_A4B4G4R4_UNORM=2 |
  | 2 | FORMAT_A4R4G4B4_UNORM=3 |
  | 3 | FORMAT_B5G6R5_UNORM=4 |
  | 4 | FORMAT_R5G6B5_UNORM=5 |
  | 5 | FORMAT_A1B5G5R5_UNORM=6 |
  | 6 | FORMAT_A1R5G5B5_UNORM=7 |
  | 7 | FORMAT_B5G5R5A1_UNORM=8 |
  | 8 | FORMAT_R8_UNORM=9 |
  | 9 | FORMAT_R8_UINT=13 |
  | 10 | FORMAT_R8_SINT=14 |
  | 11 | FORMAT_R8G8_UNORM=16 |
  | 12 | FORMAT_R8G8_UINT=20 |
  | 13 | FORMAT_R8G8_SINT=21 |
  | 14 | FORMAT_R8G8B8_UNORM=23 |
  | 15 | FORMAT_R8G8B8_UINT=27 |
  | 16 | FORMAT_R8G8B8_SINT=28 |
  | 17 | FORMAT_R8G8B8_SRGB=29 |
  | 18 | FORMAT_B8G8R8_UNORM=30 |
  | 19 | FORMAT_B8G8R8_UINT=34 |
  | 20 | FORMAT_B8G8R8_SINT=35 |
  | 21 | FORMAT_B8G8R8_SRGB=36 |
  | 22 | FORMAT_R8G8B8A8_UNORM=37 |
  | 23 | FORMAT_R8G8B8A8_UINT=41 |
  | 24 | FORMAT_R8G8B8A8_SINT=42 |
  | 25 | FORMAT_R8G8B8A8_SRGB=43 |
  | 26 | FORMAT_B8G8R8A8_UNORM=44 |
  | 27 | FORMAT_B8G8R8A8_UINT=48 |
  | 28 | FORMAT_B8G8R8A8_SINT=49 |
  | 29 | FORMAT_B8G8R8A8_SRGB=50 |
  | 30 | FORMAT_B10G10R10A2_UNORM=58 |
  | 31 | FORMAT_B10G10R10A2_UINT=62 |
  | 32 | FORMAT_R10G10B10A2_UNORM=64 |
  | 33 | FORMAT_R10G10B10A2_UINT=68 |
  | 34 | FORMAT_R16_UINT=74 |
  | 35 | FORMAT_R16_SINT=75 |
  | 36 | FORMAT_R16_SFLOAT=76 |
  | 37 | FORMAT_R16G16_UINT=81 |
  | 38 | FORMAT_R16G16_SINT=82 |
  | 39 | FORMAT_R16G16_SFLOAT=83 |
  | 40 | FORMAT_R16G16B16_UINT=88 |
  | 41 | FORMAT_R16G16B16_SINT=89 |
  | 42 | FORMAT_R16G16B16_SFLOAT=90 |
  | 43 | FORMAT_R16G16B16A16_UINT=95 |
  | 44 | FORMAT_R16G16B16A16_SINT=96 |
  | 45 | FORMAT_R16G16B16A16_SFLOAT=97 |
  | 46 | FORMAT_R32_UINT=98 |
  | 47 | FORMAT_R32_SINT=99 |
  | 48 | FORMAT_R32_SFLOAT=100 |
  | 49 | FORMAT_R11G11B10_UFLOAT=122 |
  | 50 | FORMAT_D16_UNORM=124 |
  | 51 | FORMAT_D24_X8_UNORM=125 |
  | 52 | FORMAT_D32_SFLOAT=126 |
  | 53 | FORMAT_D24_UNORM_S8_UINT=129 |
  | 54 | FORMAT_D32_SFLOAT_S8_UINT=130 |

**OpenGL ES**

**[Recommended]**

- The texture size is greater than 32 and less than or equal to 8192.
- The internal formats of the textures that support compression are as follows:
  | No. | Supported Formats |
  | --- | --- |
  | 1 | GL_RGB8_OES |
  | 2 | GL_RGBA8_OES |
  | 3 | GL_BGRA8_EXT |
  | 4 | GL_RGBA4 |
  | 5 | GL_RGB565 |
  | 6 | GL_RGB5_A1 |
  | 7 | GL_DEPTH_COMPONENT16 |
  | 8 | GL_DEPTH_COMPONENT24_OES |
  | 9 | GL_DEPTH24_STENCIL8_OES |
  | 10 | GL_DEPTH_COMPONENT32F |
  | 11 | GL_DEPTH32F_STENCIL8 |
  | 12 | GL_RGB10_EXT |
  | 13 | GL_RGB10_A2_EXT |
  | 14 | GL_R8_EXT |
  | 15 | GL_RG8_EXT |
  | 16 | GL_R16F |
  | 17 | GL_RG16F |
  | 18 | GL_RGBA16F |
  | 19 | GL_R11F_G11F_B10F |
  | 20 | GL_SRGB8_ALPHA8 |
  | 21 | GL_RGB10_A2UI |
  | 22 | GL_RGBA16UI |
  | 23 | GL_RGBA8UI |
  | 24 | GL_RGBA16IGL_RGBA8I |

**[Not recommended]**

When the compressed texture bound to the image unit through **glBindImageTexture** is accessed by **imageLoad** or **imageStore**, the decompression process is triggered on the driver side.

The decompressed texture is not recompressed in a subsequent rendering process, and exists in an uncompressed state.

**1.2 Filtering**

Anisotropic filtering is used to avoid an excessive blur effect of mip-map, but anisotropic filtering and trilinear filtering reduce texture sampling performance. In Maleoon GPU, the YUV texture does not support anisotropic filtering.

**[Recommended]**

To achieve better performance in Maleoon GPUs, you are advised to:

- Use AF and trilinear filtering only when necessary. When AF is used, check the performance to achieve a balance between performance and effect.
- Try to avoid applying the results of anisotropic filtering and trilinear filtering to the step function or control code end (such as if-else code structure).
- Check whether anisotropic filtering or trilinear filtering is required for image quality.

**1.3 Three-Channel Texture Buffer**

This applies only to [OpenGL ES](https://www.khronos.org/opengles/).

Avoid using GLSL **texelFetch()** to sample the three-channel texture buffer. Otherwise, the performance may be affected.

**[Not recommended]**

Use GLSL **texelFetch()** to sample the three-channel texture buffer.

**1.4 Feedback Loops**

When a texture is sampled and written at the same time, **Spec** defines the simultaneous read and write scenario as feedback loops. The result of feedback loops is not defined.

**[Not recommended]**

Use feedback loops.

**2. Buffer**

This applies only to [OpenGL ES](https://www.khronos.org/opengles/).

If **glMapBufferRange** contains **MAP_UNSYNCHRONIZED_BIT**, the GPU driver does not need to pay attention to the buffer memory status and directly returns the buffer address to the user. Even if the buffer memory is being used, no error is reported. The subsequent read and write operations on the buffer memory are undefined. This flag allows you to map the buffer without waiting for the previous operation to complete, which may improve performance but also brings risks of data errors.

**[Recommended]**

When the buffer does not have any read or write dependency, call **glMapBufferRange** with **MAP_UNSYNCHRONIZED_BIT**, which improves the performance.

**[Not recommended]**

When it is not ensured that the buffer does not have any read or write dependency, call **glMapBufferRange** without **MAP_UNSYNCHRONIZED_BIT**. Otherwise, data errors may occur.

#### Synchronization

This applies only to [Vulkan](https://registry.khronos.org/vulkan/#apispecs).

Vulkan provides multiple synchronization primitives for apps. You can use these synchronization primitives to ensure the execution sequence of GPU tasks and ensure that the execution result meets the expectation. The synchronization primitives such as Barrier, Event, and Semaphore can be used as the tool for synchronizing GPU tasks. You can deliver **srcStageMask** and **dstStageMask** to specify the **pipelineStages** to be waited and the waiting **pipelineStages**.

In common game apps, graphics jobs are used to draw game images. Therefore, the load is heavy and the frame rate is affected. Therefore, do not let other types of jobs (such as Transfer and Compute) block graphics jobs. If there is such a requirement, try to eliminate or reduce the blocking time.

**[Recommended]**

- Reduce unnecessary synchronization operations. The srcStageMask in a synchronization operation should contain as few pipelineStages as possible.
- Submit the transfer or compute jobs waited by graphics as soon as possible to unblock graphics, and deliver vkCmdPipelineBarrier() as soon as possible.
- Execute the graphics jobs waiting for the transfer or compute jobs as late as possible to prevent the graphics jobs from being blocked and the GPU drawing performance from deteriorating.
- If a compute or transfer job depends on a graphics job, try to execute the job concurrently with other graphics jobs to improve the concurrency of heavy-load jobs such as graphics jobs.

For example, in the following sequence, the graphics are idle when the compute is executed. As a result, the graphics concurrency is low.

```
vkCmdBeginRenderPass(renderpass1);
vkCmdDraw();
vkCmdEndRenderPass();
vkCmdPipelineBarrier(src: rendering, dst:compute);
vkCmdDispatch();
vkCmdPipelineBarrier(src: compute, dst:rendering);
vkCmdBeginRenderPass(renderpass2);
vkCmdDraw();
vkCmdEndRenderPass();
```

The following figure shows the job execution sequence. There is a large gap between graphics jobs, and compute and graphics jobs are executed in serial mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/v7XHkSqgQ7GO7Pyx2DgPaA/en-us_image_0000002823964535.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D41E66A318195907F9E159E8A3EAC622879004132E4080D2CA185CFB25CBFFC)

To avoid the preceding problem, you are advised to execute the parallel graphics task and compute task at the same time. The API sequence is as follows:

```
vkCmdBeginRenderPass(renderpass1);
vkCmdDraw();
vkCmdEndRenderPass();
vkCmdPipelineBarrier(src:rendering, dst:compute);
vkCmdDispatch();
vkCmdBeginRenderPass(renderpass3);
vkCmdDraw();
vkCmdEndRenderPass();
vkCmdPipelineBarrier(src:compute, dst:rendering);
vkCmdBeginRenderPass(renderpass2);
vkCmdDraw();
vkCmdEndRenderPass();
```

The following figure shows the job execution sequence. In this case, compute and graphics jobs can be executed concurrently.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/2OJoQCUIR_Ctw8AGvyobqw/en-us_image_0000002795564484.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=97A97797D8BF5173308A828C014C9160B7723734084930009A809691F8BD5C15)

**[Not recommended]**

- DstStageMask contains the VK_PIPELINE_STAGE_DRAW_INDIRECT_BIT, VK_PIPELINE_STAGE_VERTEX_*, VK_PIPELINE_STAGE_TESSELLATION_*, or VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT bits.
- SrcStageMask contains the VK_PIPELINE_STAGE_VERTEX_* bits. If they must be used, deliver vkCmdPipelineBarrier() earlier.

Impact

Inappropriate synchronization operations may deteriorate the parallelism of different types of jobs in the Maleoon GPU, affecting the GPU performance.

#### Subpass Merge

This applies only to [Vulkan](https://registry.khronos.org/vulkan/#apispecs).

Vulkan supports multi-subpass rendering. This function enables the GPU to obtain the color attachment and depthstencil attachment from a subpass without writing them back to the main memory. The color attachment and depthstencil attachment are directly used as the input attachment in the subsequent subpass on the chip. This optimization is called subpass merge.

In some application scenarios (such as delayed coloring), if multiple subpasses are configured to merge subpasses, the efficiency is greatly improved.

The Maleoon GPU hardware allows the subsequent subpasses to directly read the output results of the previous subpasses from the tile buffer based on the proper tiler granularity and execution sequence when the following conditions are met. This avoids writing data to the DDR and reading data from the DDR, which consumes much bandwidth.

**[Recommended]**

The merge-subpass solution can be implemented when the following conditions are met:

- The total number of subpasses is greater than 1.
- All attachments must be singlesample.
- The first subpass can have a maximum of eight color attachments, and other subpasses can have a maximum of four color attachments. The total number of color attachments of all subpasses cannot exceed eight.
- If the depthstencil attachments of all subpasses exist, they must be the same.
- The depthstencil attachment can have only one write operation.
- The output of the previous subpass must be used as the input attachment of the subsequent subpass.
- The format of the input attachment cannot be srgb.
  This feature applies only to Maleoon 910 GPUs.
- In non-multiview and non-multilayer scenarios.
- SrcAccessMask and dstAccessMask contain only the following bits:
  - INPUT_ATTACHMENT_READ_BIT
  - COLOR_ATTACHMENT_READ_BIT
  - COLOR_ATTACHMENT_WRITE_BIT
  - DEPTH_STENCIL_ATTACHMENT_READ_BIT
  - DEPTH_STENCIL_ATTACHMENT_WRITE_BIT

**[Not recommended]**

- Set storeOp of input attachment to STORE_OP_STORE.
- Perform read and write operations on the same attachment in a subpass.

#### Shader Encoding Optimization

#### Avoiding Complex Shaders

Different from CPU optimization, when optimizing the GPU, you need to pay special attention to the concurrent execution of shaders and use the GPU parallel computing capability. This is more important than optimizing a single shader. The concurrency is divided into two levels. On one hand, if there is no dependency between different shaders, execute the shaders concurrently. On the other hand, different threads (vertex/pixel...) of the same shader must be executed concurrently.

The resources required for shader execution may be exclusively occupied at the GPC/EU level. That is, if a shader applies for too many resources, other shaders may fail to be executed concurrently. For example, if a shader uses too many GPR resources, one warp task is concurrently executed in an EU. As a result, the GPU computing power cannot be fully utilized. GPU resources on mobile devices are more compact, which requires more attention.

**[Recommended]**

Do not use a shader with more than 800 lines. If such a complex calculation is required, split the shader into multiple shaders. Although extra overhead is generated when draw is split when the computing volume is the same, the EU concurrency can be improved to prevent the GPU from being stuck on several shaders and blocking the execution of other shaders, which provides better performance.

#### Memory Access Vectorization

Using vectorization on the memory access operation in the Maleoon GPU is more efficient. Vectorized memory access can reduce the access cycle and bandwidth.

**[Recommended]**

Recommended shader:

```
struct FCocTileSample {
    vec4 Fgd;
};
void main() {
    uint u12 = 0u;
    FCocTileSample t10[3];
    while (u12 < 3u) {
        t10[int(u12)].Fgd = a;
        u12++;
    }
}
```

**[Not recommended]**

Original shader:

```
struct FCocTileSample {
    float FgdMinCoc;
    float FgdMaxCoc;
    float BgdMinCoc;
    float BgdMaxCoc;
};
void main() {
    uint u12 = 0u;
    FCocTileSample t10[3];
    while (u12 < 3u) {
        t10[int(u12)].FgdMinCoc = a;
        t10[int(u12)].FgdMaxCoc = b;
        t10[int(u12)].BgdMinCoc = c;
        t10[int(u12)].BgdMaxCoc = d;
        u12++;
    }
}
```

#### Using Low Precision

The Maleoon GPU supports both high-precision and low-precision computing, and has deep optimization on low-precision computing in software and hardware.

**[Recommended]**

- Using low precision in the shader can speed up the shader execution, and using low precision in the input or output can effectively reduce the bandwidth. Therefore, you are advised to use low precision in fragment shader and compute shader when the visual effect is not affected.
- On OpenGL ES and Vulkan GLSL, you can change the precision of global variables or temporary variables to mediump to perform low-precision operations. On SPIR-V, you can use relaxed-precision decoration for variables or results to perform low-precision operations. Note that the lowp in the Maleoon GPU is implemented based on the mediump.

Recommended shader:

```
precision highp float;
varying mediump vec4 in0;
mediump vec2 var0 = in0.xw;
mediump vec2 var1 = in0.zy;
mediump vec2 var2 = (var0 + var1) / 2.0f;
```

**[Not recommended]**

Use low-precision calculation in the following scenarios:

- Position calculation.
- Coordinate calculation, especially sampling coordinates.

Original shader:

```
precision highp float;
varying vec4 in0;
vec2 var0 = in0.xw;
vec2 var1 = in0.zy;
vec2 var2 = (var0 + var1) / 2.0f;
```

#### Generating Optimized SPIR-V

If HLSL or GLSL is used to develop Vulkan apps, you need to use a tool to convert the shader to the SPIR-V format. However, the converted shader may be different from the original HLSL or GLSL shader.

**[Recommended]**

Use glslang 11.0 or later and ensure that the generated SPIR-V contains sufficient optimization information, such as relaxed-precision description.

#### Uniforms

The Maleoon GPU can convert some uniform data into the register of the shader core to reduce frequent uniform data load.

**[Recommended]**

- Use a maximum of 1024 bytes of uniform data in a shader.
- Avoid unnecessary uniform dynamic indexing.
- Do not merge irrelevant dynamic data into uniform vector or uniform matrix.

**[Not recommended]**

The following uniform data cannot be converted into registers:

- Too much uniform data, causing the constant registers in the shader core to be used up.
- Uniform data that is dynamically indexed, and the compiler cannot be optimized by using technologies such as loop unroll and dynamic index register.

#### Uniform Expressions

The Maleoon GPU can complete some scalar operations on the coprocessor before the draw call is executed, mainly including calculation of expressions related to uniform and immediate. The calculation result is provided for the entire draw call. Therefore, the uniform expressions in the Maleoon GPU do not occupy the running time of the GPU.

**[Recommended]**

Adjust the calculation sequence and combine the calculation processes of uniform and immediate to reduce the frequent alternation between uniform calculation and common calculation.

#### Uniform Relative Indexing

A general practice of the Maleoon GPU for uniform relative indexing is to store a complete uniform buffer of a dynamic index in a memory, and then load a corresponding uniform value from the memory by using an index calculated during running.

**[Recommended]**

- Reduce unnecessary uniform dynamic indexing because the overhead of loading data from the memory is high.
- If necessary, you can extend the lifecycle of the entire variable through vectorization to reduce the number of times that the memory is loaded.

**[Example]**

Original shader:

```
if (_61.x) {
    vec3 _513 = (-_37.xyz) * _462._m0[_440 / 8]._m0.www + _462._m0[_440 / 8]._m0.xyz;
    _179.x = _516 + _462._m0[_440 / 8]._m3.w;
    _516 *= _462._m0[_440 / 8]._m2.x;
    _516 *= _462._m0[_440 / 8]._m3.w;
    _559 = dot(_462._m0[_440 / 8]._m3.xyz, _71.xyz);
    _559 = (_559 * _462._m0[_440 / 8]._m2.z) + _462._m0[_440 / 8]._m2.w;
}
```

Recommended shader:

```
if (_61.x) {
    vec4 ldubo_mo = _462._m0[_440 / 8]._m0.xyzw;
    vec4 ldubo_m2 = _462._m0[_440 / 8]._m2.xyzw;
    vec4 ldubo_m3 = _462._m0[_440 / 8]._m3.xyzw;
    vec3 _513 = (-_37.xyz) * ldubo_mo.www + ldubo_mo.xyz;
    _179.x = _516 + ldubo_m3.w;
    _516 *= ldubo_m2.x;
    _516 *= ldubo_m3.w;
    _559 = dot(ldubo_m3.xyz, _71.xyz);
    _559 = (_559 * ldubo_m2.z) + ldubo_m2.w;
}
```

#### Branch

Branching is costly on the GPU. The reasons are as follows:

- The branch causes the threads in a warp to fork, in which only some threads may be active at the same time. As a result, the thread usage decreases. The Maleoon GPU uses the big-core structure (SIMD32/SIMD64). The more branches, the lower the utilization.
- The GPU hardware requires additional hardware units to record information about branch and branch combination. These resources are limited, and too many branches may reduce the warp concurrency.
- Branches bring more variable factors to compiler optimization, and most graphics rendering is online compilation. Therefore, the optimization effect and compilation time need to be balanced.
- Compared with a common branch, a uniform branch can avoid forking, but has other impacts. Avoid using branches during development.

**[Recommended]**

- Reduce the complex branch structure and the nesting depth. The nesting depth should be fewer than eight layers.
- You can use min(), max(), clamp(), mix(), and ternary operators to reduce simple branch jumps.
- If redundant calculation is not costly, the branch structure can be removed to reserve the redundant calculation.
- Use macro constants instead of uniform variables.
- Use push constants instead of uniform variables at Vulkan.

**[Not recommended]**

Some shaders change the relative indexing of the memory to if-else or switch-case for compatibility. Such operations are not good for the GPU, resulting in poor performance. The Maleoon GPU supports relative indexing of all memory types. In some scenarios, the compiler can be optimized. Therefore, retain relative indexing.

**[Example]**

Original shader:

```
vec4 UniformArrayDynamicIndex(int i) {
    if (i <= 0) return UArray[0];
    else if (i == 1) return UArray[1];
    else if (i == 2) return UArray[2];
    else if (i == 3) return UArray[3];
    else if (i == 4) return UArray[4];
    else if (i == 5) return UArray[5];
    else if (i == 6) return UArray[6];
    else if (i == 7) return UArray[7];
    else if (i == 8) return UArray[8];
    else if (i == 9) return UArray[9];
    else if (i == 10) return UArray[10];
    else if (i == 11) return UArray[11];
    else if (i == 12) return UArray[12];
    else if (i == 13) return UArray[13];
    else if (i == 14) return UArray[14];
    else if (i == 15) return UArray[15];
    else if (i == 16) return UArray[16];
    else if (i == 17) return UArray[17];
    else if (i == 18) return UArray[18];
    else if (i == 19) return UArray[19];
    else if (i == 20) return UArray[20];
    else if (i == 21) return UArray[21];
    else if (i == 22) return UArray[22];
    else if (i == 23) return UArray[23];
    else if (i == 24) return UArray[24];
    else if (i == 25) return UArray[25];
    else if (i == 26) return UArray[26];
    else if (i == 27) return UArray[27];
    else if (i == 28) return UArray[28];
    else if (i == 29) return UArray[29];
    else if (i == 30) return UArray[30];
    else if (i == 31) return UArray[31];
    return UArray[0];
}
```

Recommended shader:

```
vec4 UniformArrayDynamicIndex(int i) {
    if (i <0 || i > 31)
        i = 0;
    return UArray[i];
}
```

#### Loop

Loop running generates a large number of forks and branch instructions. The performance is poor on the GPU.

**[Recommended]**

If the loop must be used, you are advised to:

- Use constants first and then uniform variables for the number of for loops.
- Simplify the conditions of the for loop so that the start value and step value of the for loop are constants or constant expressions.

Recommended shader:

```
for (i = 0; i < 2 ; i++) {}
```

**[Not recommended]**

Original shader:

```
i = 0;
for (;;) {
    if (((i * 2 ) + 1 >=4)) {
        break;
    }
    i++;
}
```
