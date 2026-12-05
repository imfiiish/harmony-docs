---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg-interpolation-overview
fileName: graphics-accelerate-fg-interpolation-overview
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service > Developing the Frame Generation Capability > Interpolation Mode"
updated: "2026-12-02 11:47:22"
---
# Overview

In interpolation mode, frame calculation is performed to generate an intermediate predicted frame between two adjacent real frames. As shown in the following figure, frame N-1 and frame N are two real frames and frame N-0.5 is a predicted frame between them. The pixel points of an interpolated predicted frame can usually be found in the previous and next frames, so the frame generation effect in interpolation mode is better than that in extrapolation mode. There may be a response latency of one to two frames because frame N can be displayed only after frame N-0.5 is generated and displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/7xJpD6vzQMSYv08CVMErgg/en-us_image_0000002828550109.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2B243E23AA61C38DD07696EE0C6702A1C2CDE02B093178FDABFDCBD134A3B54)
