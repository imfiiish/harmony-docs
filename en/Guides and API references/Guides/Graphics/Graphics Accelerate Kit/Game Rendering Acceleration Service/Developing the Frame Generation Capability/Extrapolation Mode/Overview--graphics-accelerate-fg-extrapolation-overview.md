---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg-extrapolation-overview
fileName: graphics-accelerate-fg-extrapolation-overview
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service > Developing the Frame Generation Capability > Extrapolation Mode"
updated: "2026-12-02 11:47:22"
---
# Overview

In extrapolation mode, frame calculation is performed to generate a future predicted frame based on two adjacent real frames. As shown in the following figure, frame N-1 and frame N are two real frames and frame N+0.5 is a future predicted frame. There is no response latency caused by extrapolation because it does not change the interframe order of the rendering timeline and the display timeline. However, if there is a large difference between the two real frames or the camera/object motion direction changes abruptly, blurring artifacts can easily occur on the image edges and object edges in the predicted frame.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/RRgecQkcSnmPSkdZUWXk7g/en-us_image_0000002800110216.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B760A5425D013719AA0E2FCAE4FE8770F276FDBFAF8CC65A6E1AF91A6816D49)
