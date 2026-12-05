---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-introduction
fileName: graphics-accelerate-launch-introduction
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > Game Launch Acceleration Service > Second-Level Game Launch"
updated: "2026-12-02 11:47:11"
---
# Overview

With the second-level game launch function, your game can switch to a specific game scene upon user exit, and the system automatically creates a memory snapshot for this scene. During the next cold start, if no asset has been updated, your game can launch directly from the memory snapshot, skipping the lengthy loading process and delivering an instant launch and access experience.

#### Constraints

The second-level game launch function is supported on phones and tablets since version 6.0.0(20), and on PCs/2-in-1 devices since version 6.1.0(23).

#### Basic Concepts

| Concept | Description |
| --- | --- |
| Switching Scenario | When a user exits your game, it needs to switch to a specific scene so that the system can automatically create a memory snapshot for the scene. This allows your game to launch directly into the scene upon next cold start as long as there are no asset updates. Since the game sign-in screen has the advantages of low memory usage and relatively stable running status, you are advised to save the **game sign-in screen** as a memory snapshot upon game exit. This can significantly reduce compatibility issues during the scene switching process. |

#### User Experience

When a game is launched, the opening animation is automatically skipped, and the game screen is displayed directly.

- Loading a memory snapshot
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/pQF0JWq6S9epV6MX-J1mRQ/en-us_image_0000002828550133.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CEAA67073E117327EE97BE5D46FE5E843D6B91A6F2F2AB34A73B6177BBC12CC)
- Not loading a memory snapshot
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/Xnl7dwPRRVCj8xJxC9NeIQ/en-us_image_0000002828670059.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130453Z&HW-CC-Expire=31536000000&HW-CC-Sign=1098A0D80686401899D9B3D238955625B23C624CB2F95FABD4635C91D8075715)

#### Quick Tutorial

Before starting development, you can follow instructions in the [Codelab](https://developer.huawei.com/consumer/en/codelabsPortal/home) to experience how to quickly integrate this kit into an app.
