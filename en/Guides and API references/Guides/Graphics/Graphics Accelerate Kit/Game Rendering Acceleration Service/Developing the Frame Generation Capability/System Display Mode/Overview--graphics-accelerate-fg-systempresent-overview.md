---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg-systempresent-overview
fileName: graphics-accelerate-fg-systempresent-overview
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Rendering Acceleration Service > Developing the Frame Generation Capability > System Display Mode"
updated: "2026-12-02 11:47:22"
---
# Overview

The system display mode function is supported since version 5.1.0 (18).

There are two modes for sending predicted frames for display, that is, system display mode and game display mode. Integrating the system display mode is much simpler. In game display mode, after the system completes frame prediction, the game app needs to proactively call a graphics API to send predicted frames for display. In system display mode, the game app still needs to trigger a frame generation task but no longer needs to send predicted frames for display. Instead, the system will perform this operation. Currently, the system display mode is only supported during frame generation in interpolation mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/9H-BAksgSJKkX3dwepZ0_A/en-us_image_0000002828550115.png?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=30B60823FE4AEC2E5D6DF39AD337B26C911BDC94F415EA005318C11A1F3926C7)
