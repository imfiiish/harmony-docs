---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg-mv-overview
fileName: graphics-accelerate-fg-mv-overview
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service > Developing the Frame Generation Capability > Vertex Marking"
updated: "2026-12-02 11:47:22"
---
# Overview

Vulkan is supported for vertex marking since version 6.0.0(20).

The frame generation capability provides two motion estimation modes, that is, basic mode and enhanced mode. If you choose the enhanced mode, you need to additionally mark the draw calls for drawing vertices. Compared with the basic mode, the enhanced mode has a better frame generation effect in game scenes where the camera and objects move quickly, with significantly less blurring artifacts. This section describes the motion estimation principles and vertex marking methods of the enhanced mode.

Draw calls refer to the draw commands processed in the graphics driver library (providing the OpenGL ES and Vulkan graphics APIs). Examples of draw calls include **glDrawElements**, **glDrawArrays**, **glDrawElementsInstanced**, and **vkCmdDraw**.

| Motion Estimation Mode | Description |
| --- | --- |
| Basic mode | Motion estimation is performed based on the color, depth, and camera matrix information about historical frames. |
| Enhanced mode | The geometric vertex information about historical frames is used for more accurate motion estimation to draw predicted frames with higher quality, but you have to mark the draw calls for drawing vertices. This mode applies only to phones and tablets equipped with Maleoon 910 GPU or later. On an unsupported device, it will switch to the basic mode by default. |
