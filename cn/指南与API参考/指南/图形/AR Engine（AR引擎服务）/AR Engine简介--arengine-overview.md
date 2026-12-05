---
title: "AR Engine简介"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arengine-overview
fileName: arengine-overview
lang: cn
section: "指南与API参考 > 指南 > 图形 > AR Engine（AR引擎服务）"
updated: "2026-11-30 07:04:52"
---
# AR Engine简介

AR Engine（AR引擎服务）是一个用于在HarmonyOS上构建增强现实应用的引擎，提供了运动跟踪、环境跟踪等空间计算能力。

#### 能力介绍

AR Engine主要包含运动跟踪与平面识别特性、平面语义及物体语义特性、环境Mesh识别特性、深度估计特性、图像跟踪特性、高精几何重建特性、人脸识别与跟踪特性、人体骨骼点识别与跟踪特性。

通过这些能力，应用可以实现虚拟世界与现实世界的融合，给用户提供全新的视觉体验和交互方式。

#### 环境识别与运动跟踪能力

- 运动跟踪：实时获取设备位置和姿态。
- 平面识别：识别环境中的平面。
- 命中检测：获取碰撞检测结果后可以在识别的平面上放置虚拟物体。
- 平面语义：识别环境中的平面类型。
- 物体语义：识别平面上的物体形状。
- 环境Mesh识别：获取环境Mesh数据。
- 深度估计：获取环境的深度信息。
- 高精几何重建：高精几何重建主要包含稠密点云绘制、体积测量、空间识别三大能力。

#### 人体骨骼识别与跟踪能力

- 人体骨骼点识别与跟踪：识别环境中的人体骨骼点信息。

#### 人脸识别与跟踪能力

- 人脸识别与跟踪：识别环境中的人脸信息。

#### 图像识别与跟踪能力

- 图像跟踪：识别环境中已预置在AR Engine中的图像并输出图像位置和姿态。

#### 坐标系说明

#### AR Engine重力对齐世界坐标系

- 以相机启动时相机中心为坐标原点；
- 重力方向为Y轴，向上+Y，向下-Y；
- 设备水平前后移动为X轴，由近及远+X，由远及近-X；
- 设备水平左右移动为Z轴，向右+Z，向左-Z。

**图1** 重力对齐世界坐标系示意图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/jgke_M8BSEGwhp5ek4fKvQ/zh-cn_image_0000002826512329.png?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A023F01C09698718A1D8A2D6B349F4B6A25037D85CEC3D5BD87C0BD20CE64B6)

#### AR Engine重力对齐北向坐标系

- 以相机启动时相机中心为坐标原点；
- 重力方向为Y轴，向上+Y，向下-Y；
- 指南针北向为+X轴，南向为-X轴；
- 指南针东向为+Z轴，西向为-Z轴；
- 重力对齐北向坐标系为固定坐标系，不受设备位姿变化影响。

**图2** 重力对齐北向坐标系示意图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/zt84touxTlqgr-NCcEXYjg/zh-cn_image_0000002798152332.png?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E75376D17E8A8325494B96DD1A1762C5721CA0D9C838CD1A4EF1B64BE32CCD0)

#### AGP世界坐标系

- 以相机启动时相机中心为坐标原点；
- 设备垂直方向为Y轴，向上+Y，向下-Y；
- 设备水平前后移动为Z轴，向前+Z，向后-Z；
- 设备水平左右移动为X轴，向左+X，向右-X。

**图3** AGP世界坐标系示意图

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/aMXzHkpgQ3237R-SFk1fxg/zh-cn_image_0000002797992404.png?HW-CC-KV=V1&HW-CC-Date=20261205T121203Z&HW-CC-Expire=31536000000&HW-CC-Sign=D26388B4D47E4B84C4AEDD7242745AA10437FEC68C1E20050E4ADB1D1E077216)

#### 约束与限制

- 在调用AR Engine能力前，需要先通过[canIUse](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/syscap#使用caniuse判断syscap是否可调用)查询您的目标设备是否支持SystemCapability.AREngine.Core系统能力。
- 支持的设备类型：Phone、Tablet。从6.1.0(23)版本开始，新增支持TV。
- 不同设备支持的特性范围有所差异，可以通过以下方式查询设备是否支持对应的特性：
  - 对于C API，使用HMS_AREngine_CheckSupported拓展特性查询接口进行查询。
  - 对于ArkTS API，使用arViewController.isARTypeSupported拓展特性查询接口进行查询。
  两种方式均返回对应的特性是否支持，具体使用方式参考各个特性的示例代码。
- 支持机型的产品型号也可以参考[社区问答贴](https://developer.huawei.com/consumer/cn/forum/topic/0204192741933553355?fid=0104164651529951067)。

#### 支持的国家/地区

本Kit当前仅支持在中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）接入使用。

#### 模拟器支持情况

本Kit暂不支持模拟器。
