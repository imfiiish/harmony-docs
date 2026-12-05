---
title: "获取设备位姿（C/C++）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arengine-c-get-pose
fileName: arengine-c-get-pose
lang: cn
section: "指南与API参考 > 指南 > 图形 > AR Engine（AR引擎服务） > 运动跟踪"
updated: "2026-11-30 07:04:55"
---
# 获取设备位姿（C/C++）

本章节给出了关键开发步骤，完整代码可以参考[示例代码](https://gitcode.com/harmonyos_samples/arengine_-sample-code_-clientdemo_cpp)。

#### 约束与限制

从5.0.0(12)开始，获取设备位姿能力支持部分Phone、部分Tablet设备。请参考[硬件要求](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arengine-preparations#硬件要求)判断设备是否支持运动跟踪及平面识别特性（[ARENGINE_FEATURE_TYPE_SLAM](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arengine-capi-arengine#arengine_featuretype)）。

#### 创建ARSession

开发者可以参考[管理AR会话](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arengine-c-arsession)创建ARSession。

#### 获取设备当前位姿

1. 创建一个空位姿变量cameraPose。
  ```
  AREngine_ARPose *cameraPose = nullptr;
  CHECK(HMS_AREngine_ARPose_Create(arSession, nullptr, 0, &cameraPose));
  ```
2. 获取当前时刻相机位姿信息，并存储在cameraPose变量中。
  ```
  CHECK(HMS_AREngine_ARCamera_GetPose(arSession, arCamera, cameraPose));
  ```
3. 从cameraPose中获取相机位姿的不同分量，包括平移分量和旋转分量。
  ```
  float poseRaw[7] = { 0.0f };
  HMS_AREngine_ARPose_GetPoseRaw(arSession, cameraPose, poseRaw, ARENGINE_POSE_RAW_SIZE);
  ```
