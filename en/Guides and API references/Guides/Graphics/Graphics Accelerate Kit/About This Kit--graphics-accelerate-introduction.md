---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-introduction
fileName: graphics-accelerate-introduction
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit"
updated: "2026-12-02 11:47:05"
---
# About This Kit

Graphics Accelerate Kit is a comprehensive solution that combines advanced graphics rendering acceleration and asset management optimization. It aims to enhance the performance and user experience of graphics processing apps through hardware-software co-optimization. It applies to scenarios such as gaming, augmented reality (AR), virtual reality (VR), UI interaction rendering, and 3D animation. Gaming, in particular, exemplifies a GPU-intensive rendering use case on devices. This kit provides four core services: game rendering acceleration service, game asset acceleration service, game launch acceleration service, and game buddy service.

#### Service Introduction

- Game Rendering Acceleration Service
  The game rendering acceleration service is a system-level graphics acceleration solution featuring hardware-software synergy. It helps game apps quickly build rendering acceleration capabilities such as frame generation, adaptive buffer resolution (ABR), and Open GPU Turbo X (OpenGTX), addressing the pain points such as unsmooth game running, frame freezing or loss, and overheating after long-time running.
  | Functional Module | Description |
  | --- | --- |
  | [Frame Generation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-fg) | In game scenes of high target frame rates with heavy GPU loads, the frame generation capability uses the hardware-software integrated motion estimation and motion compensation (MEMC) technology to efficiently insert predicted frames between real frames in a game, based on the time-domain and spatial-domain information in render pipelines. This not only maintains the original image quality to the maximum extent but also remarkably improves the game frame rate and smoothness, achieving lower system load and power consumption as well as longer phone battery life. |
  | [ABR](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-abr) | In game scenes of heavy GPU loads, the ABR capability detects the game and device status, adaptively determines the scale factor of resolutions, and adjusts the resolutions based on frame buffers (buffers for short hereinafter). It helps game apps achieve a more stable frame rate and lower power consumption. |
  | [OpenGTX](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-opengtx) | In game scenes of high frame rates and heavy loads, the OpenGTX capability uses the low-temperature polycrystalline oxide technology (LTPO, for a dynamic frame rate or refresh rate) to dynamically detect the game rendering status, game scenes, and device status and adaptively adjust the game frame rate and the System on Chip (SoC) frequency or Double Data Rate (DDR) frequency of devices. This effectively reduces the system load and power consumption without affecting user experience. |
- Game Asset Acceleration Service
  The game asset acceleration service uses technologies such as background task scheduling and preloading to efficiently update and manage assets in the background. This helps reduce player waiting time and enhance retention by providing a faster, smoother game launch experience.
  | Functional Module | Description |
  | --- | --- |
  | [Background Download of Assets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-introduction) | Silently downloads asset files, such as level packages, 3D character models, and textures, to user devices, minimizing the time users have to wait for asset download after launching a game. This addresses the problem of slow game launch, providing users with an instant play experience. |
- Game Launch Acceleration Service
  The game launch acceleration service is a system-level launch optimization solution. It introduces the second-level launch and pre-launch mechanisms to improve the launch performance of games, reduce the launch waiting time, and realize smoother launch experience.
  | Functional Module | Description |
  | --- | --- |
  | [Second-Level Launch](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launch-introduction) | Enables the system to automatically create a memory snapshot when a user exits a game. During the next cold start, the game can directly load this memory snapshot for instant game launch and access, eliminating the usual lengthy loading process and significantly enhancing the gameplay experience. |
  | [Game Pre-launch](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-preload-introduction) | The system loads games in advance for initialization and asset loading when resources are sufficient based on users' habits. This significantly shortens the game launch time and improves user experience. |
- Game Buddy Service
  The game buddy service provides basic capabilities such as game status awareness and game screenshot for game buddy apps.
  | Functional Module | Description |
  | --- | --- |
  | [Game status awareness](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-gamebuddyservice-development) | Receives game status change notifications from the foreground and background. The game buddy service can continuously monitor game status changes. When the game status changes, the game buddy service notifies the registered client app. |
  | [Game Screenshot](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-gamebuddyservice-development) | Obtains the current screenshot of a game in file descriptor mode. |

#### Constraints

#### Supported Countries/Regions

Currently, this kit is available only in the Chinese mainland.

#### Supported Devices

| Core Service | Supported Device |
| --- | --- |
| Game rendering acceleration service | Phone, tablet, TV |
| Game asset acceleration service | Phones, tablets, and PCs/2-in-1 devices |
| Game launch acceleration service | Phones, tablets, and PCs/2-in-1 devices |
| Game buddy service | Phone |

#### Supported Emulators

Currently, this kit is not supported on the Emulator.
