---
title: "如何处理ATC离线模型输出算子类型错误？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-faqs-4
fileName: cannkit-faqs-4
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > CANN Kit常见问题"
updated: "2026-11-30 07:04:05"
---
# 如何处理ATC离线模型输出算子类型错误？

Caffe网络中具有相同类型名但计算功能不同的层。比如DetectionOutput层，需要使用算子映射指明为FSRDetectionOutput、SSDDetectionOutput等检测算子类型，否则ATC生成离线模型会执行失败。为了避免出现错误，以下两种方案二选一即可。

- 方案1：可以在ATC命令中加入--op_name_map参数，参考[ATC参数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-overall-parameter)中op_name_map参数设置。
- 方案2：可以在原始网络proto模型文件中将输出算子类型指定为SSDDetectionOutput等算子类型，如下图所示。
  **图1** 输出算子类型修改前（左）和修改后（右）
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/csIgZf0USfq3WQ21cFz_uA/zh-cn_image_0000002826633001.png?HW-CC-KV=V1&HW-CC-Date=20261205T121216Z&HW-CC-Expire=31536000000&HW-CC-Sign=7147B3901ECDD7EE69CC693F36FB6099CE55F2ADAFB5C1A2C05C7B1A25FE58DF)
