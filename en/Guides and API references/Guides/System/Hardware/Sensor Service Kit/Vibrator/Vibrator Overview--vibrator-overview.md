---
title: "Vibrator Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/vibrator-overview
fileName: vibrator-overview
lang: en
section: "Guides and API references > Guides > System > Hardware > Sensor Service Kit > Vibrator"
updated: "2026-12-02 11:53:00"
---
# Vibrator Overview

The **vibrator** module extends the vibrator service via maximizing utilization of vibrator hardware capabilities. By innovatively integrating vibration and interaction, the module takes user interaction efficiency and usability to the next level.

#### Working Principles

The vibrator is a Misc device that consists of four modules: Vibrator API, Vibrator Framework, Vibrator Service, and HDF layer.

**Figure 1** Vibrator in Misc devices

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/DNd-ZUQsSUmt8bZTUBQOhA/en-us_image_0000002828669747.png?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2C4758B907559CCCE629D28EBD4FD040978CE9B765CCC25816FD39406CE5212)

- Vibrator API: provides basic vibrator APIs, which can be used to query the vibrator list and the vibration effect, and start or stop the vibrator.
- Vibrator framework: manages the framework layer of the vibrator and communicates with the Misc Device Service.
- Misc device service: manages services of controllers.
- HDF layer: adapts to different devices.

#### Constraints

When using a vibrator, you must declare the **ohos.permission.VIBRATE** permission before you can control the vibration effect.
