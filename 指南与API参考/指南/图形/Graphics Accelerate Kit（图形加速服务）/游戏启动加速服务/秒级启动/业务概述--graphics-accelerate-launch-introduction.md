---
title: "业务概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-launch-introduction
fileName: graphics-accelerate-launch-introduction
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > 游戏启动加速服务 > 秒级启动"
updated: "2026-11-30 07:05:01"
---
# 业务概述

秒级启动是在游戏退出时，开发者先切换场景，系统再自动为该场景制作内存镜像。在该游戏下一次无资源更新冷启动时，可以直接进入内存镜像界面，实现游戏的秒开秒进，无需再经过漫长的加载过程。

#### 约束与限制

秒级启动自6.0.0(20)版本起支持Phone、Tablet设备，并在6.1.0(23) 版本中新增对PC/2in1设备的支持。

#### 基本概念

| 概念 | 说明 |
| --- | --- |
| 切换场景 | 游戏退出时，开发者需要先切换游戏场景，系统再根据该场景自动制作内存镜像。等到下一次游戏无资源包更新冷启动时，游戏直接到达该游戏场景。 因为游戏登录界面具备内存占用率低、处于相对稳定的运行状态等优势，建议开发者在游戏退出时将**游戏登录界面**保存为内存镜像，大幅降低切换场景过程中的适配问题。 |

#### 用户体验

打开游戏时，自动跳过游戏开头动画，直达游戏界面。

- 加载内存镜像
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/YL08gpP1Tx6-1Afz1vhtzw/zh-cn_image_0000002797992534.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121204Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D6174B445123B12C76580B8C30BAFB4E32C7BF406E9565636E55E8F66648419)
- 未加载内存镜像
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/dZjjLODGS_Sz3FMN7ppfbw/zh-cn_image_0000002826632401.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121204Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE7F688F365ADC209AFAA14046B407E6E2A06D1DE5AF382D73D3CF78B0F8B547)

#### 快速上手体验

在正式开发之前，开发者可以通过[Codelab](https://developer.huawei.com/consumer/cn/codelabsPortal/carddetails/tutorials_LaunchAcceleration-ArkTS)快速体验秒级启动的开发过程。
