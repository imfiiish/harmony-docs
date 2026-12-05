---
title: "Input Kit简介"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/input-overview
fileName: input-overview
lang: cn
section: "指南与API参考 > 指南 > 系统 > 基础功能 > Input Kit（多模输入服务）"
updated: "2026-11-30 07:13:54"
---
# Input Kit简介

#### 功能介绍

Input Kit（多模输入Kit）为多种输入设备提供服务，如触控板、触摸屏、鼠标、键盘等。通过对这些输入设备上报驱动事件的归一化处理，确保不同输入设备与用户交互体验统一和流畅。

Input Kit除了提供基础的输入事件服务之外，还提供了获取输入设备列表、改变鼠标光标样式等功能和接口。

#### 运作机制

多模输入能力作为系统为应用提供的一种基础服务，通过处理上报的输入设备驱动事件，完成输入事件管理、接收、预处理、分发，通过inner SDK与JSkit上报应用，具体运行机制如下。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/l77XfWVjRAegsLDuGXrIVA/zh-cn_image_0000002826632053.png?HW-CC-KV=V1&HW-CC-Date=20261205T121156Z&HW-CC-Expire=31536000000&HW-CC-Sign=91D1DB4AB0E2425EDF2A9D9447ED936BBE1FB39F2F26E7B00DED3B0E6D93BEF6)

#### 模拟器支持情况

本Kit支持模拟器，但与真机存在差异，具体差异如下。

- 通用差异：详情请参见“模拟器与真机的差异”。
- 模拟器不支持鼠标光标属性相关设置。
