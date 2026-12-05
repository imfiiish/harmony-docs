---
title: "Vibrator Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-vibrator-overview
fileName: atomic-vibrator-overview
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Device Management > Vibrator"
updated: "2026-11-19 02:50:24"
---
# Vibrator Overview

The vibrator module maximizes motor capabilities by integrating responsive feedback with user interaction. This unified design delivers precise, customized vibration patterns that enhance both usability and interaction efficiency, providing a sophisticated tactile experience.

#### Working Principles

The vibrator is a misc device that consists of four modules: Vibrator API, Vibrator Framework, Vibrator Service, and HDF.

**Figure 1** Vibrator in misc devices

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/rjYFNbs7QeO9N8VxG2xsBw/en-us_image_0000002816266823.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=F01913EAC6DD8457D7897F3BC900F33A9E4A533881E6F0D07912C0EE82B908DD)

- Vibrator API: provides basic vibrator APIs, including the APIs for obtaining the vibrator list, querying the vibrator by effect, and triggering and stopping vibration.
- Vibrator Framework: manages the framework layer of the vibrator and communicates with the Misc Device Service.
- Vibrator Service: manages services of vibrators.
- HDF layer: adapts to different devices.

#### Constraints

When using a vibrator, you must declare the **ohos.permission.VIBRATE** permission before you can control the vibration effect.
