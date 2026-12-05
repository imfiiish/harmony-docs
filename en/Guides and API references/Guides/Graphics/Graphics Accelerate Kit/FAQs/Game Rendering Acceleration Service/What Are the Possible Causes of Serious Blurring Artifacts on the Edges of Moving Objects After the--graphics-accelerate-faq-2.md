---
title: "What Are the Possible Causes of Serious Blurring Artifacts on the Edges of Moving Objects After the Extrapolation Mode of Frame Generation Is Enabled?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-faq-2
fileName: graphics-accelerate-faq-2
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Rendering Acceleration Service"
updated: "2026-12-02 11:47:16"
---
# What Are the Possible Causes of Serious Blurring Artifacts on the Edges of Moving Objects After the Extrapolation Mode of Frame Generation Is Enabled?

For the extrapolation mode, the eighth bit (from right to left) of the stencil buffer needs to be marked to distinguish static objects (bit value: **0**) from dynamic objects (bit value: **1**), and you can set other seven bits by yourself. If the mark is incorrect or missing, serious blurring artifacts may occur on the edges of dynamic objects.

**Symptom**

In the demo, a serious blurring artifact occurs. For example, the head and body of a moving character are detached, and the head of the character tilts to the right.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/r02_fVp3QravzuE2z7J1QA/en-us_image_0000002800270174.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=60DAB05F704A691180997A2DCA59C23151C1AAE9986DB63B4EF6BA2D406D980E)

**Cause Analysis**

According to captured frames, it is found that the stencil value of the head area is **0** (binary value: 00000000) and the stencil value of the body area is **0x80** (binary value: 10000000). Both the head and body areas are target areas of a moving object and the eighth bit of their stencil values should be marked as **1**. However, the stencil value of the head area is incorrectly set, resulting in head detachment from the body in generated frames.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/zmkv7nWGT7SxcvK5EZPCog/en-us_image_0000002800110240.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=46E2D3E12D87A283BF272FD71C6F6F3BF0C1F3C48D722BA2C1F7E5EFBFAAD9C6)

**Solution**

The main cause of head-body detachment is that the stencil value of the motion area is not uniformly marked as 1xxx xxxx. Therefore, change the stencil value of the head area of the moving character to **0x80** (corresponding to **10000000** in binary, with the eighth bit marked as **1**). Then, the head and body areas have the same stencil value and the head-body detachment disappears, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/NCMd8YT_TdiZVOIN4zZHrg/en-us_image_0000002828550137.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=722C0BC13F7A636DC90CDFA140DADE670DB81BBEBC55BE0A4AB42E6A300AC2C3)

**Sample Code**

Check whether the stencil value in the dynamic object material shader is correctly set. The stencil value should be **0xxx xxxx** for static objects and **1xxx xxxx** for dynamic objects.

```
Shader "Standard_with_stencil"
{
    Properties
    {
        /* ... */
        _LightingStencilRef("Lighting Stencil Reference", Float) = 128 // Change the stencil value of the dynamic object material to 1xxx xxxx to eliminate head-body detachment.
        [Enum(UnityEngine.Rendering.CompareFunction)] _LightingStencilComp("Lighting Stencil Comparison", Float) = 8
        _StencilReadMask("Stencil Read Mask", Float) = 255
        _StencilWriteMask("Stencil Write Mask", Float) = 255
    }
    SubShader
    {
        /* ... */
        Pass
        {
            /* ... */
            Stencil
            {
                Ref[_LightingStencilRef]
                Comp[_LightingStencilComp]
                ReadMask[_StencilReadMask]
                WriteMask[_StencilWriteMask]
                Pass Replace
            }
        }
    }
}
```

The passes for setting stencil values vary according to the shaders in different pipelines.

- Universal Render Pipeline (URP) of Tuanjie Engine
  Set stencil values in each pass with **DepthOnly** (that is, **Tags {"LightMode" = "DepthOnly" }**) or **DepthNormals** (that is, **Tags {"LightMode" = "DepthNormals" }**).
- Built-in Render Pipeline of Tuanjie Engine
  Set stencil values in each pass with **ForwardBase** (that is, **Tags {"LightMode" = "ForwardBase" }**) or **ForwardAdd** (that is, **Tags {"LightMode" = "ForwardAdd" }**).
