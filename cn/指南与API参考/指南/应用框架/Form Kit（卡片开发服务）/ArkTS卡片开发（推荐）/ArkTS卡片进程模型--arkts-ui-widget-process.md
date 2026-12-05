---
title: "ArkTS卡片进程模型"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-ui-widget-process
fileName: arkts-ui-widget-process
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > Form Kit（卡片开发服务） > ArkTS卡片开发（推荐）"
updated: "2026-11-30 07:10:05"
---
# ArkTS卡片进程模型

本文主要介绍，卡片从创建到显示整个过程中各个进程的含义。具体请参考卡片进程模型。

**图1** 卡片进程模型

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/pcs7CqAATCeXzBd0NGWOBQ/zh-cn_image_0000002826631809.png?HW-CC-KV=V1&HW-CC-Date=20261205T121147Z&HW-CC-Expire=31536000000&HW-CC-Sign=86FA899C3A702D6B44501879054888CF2307CB2A7B9F15ED3D32CA4E08F17D70)

- 卡片使用方进程：显示卡片的宿主进程，例如桌面进程。
- 卡片渲染服务进程：系统内统一加载渲染卡片UI的进程，所有卡片渲染在同一个进程内，不同的应用卡片通过虚拟机隔离。
- 卡片管理服务进程：系统内统一卡片生命周期的系统SA服务。
- 卡片提供方进程：提供卡片的应用进程，包括应用自身UIAbility运行的主进程，以及卡片单独的FormExtensionAbility进程。两个进程之间内存隔离，但是共享相同的文件沙箱。
