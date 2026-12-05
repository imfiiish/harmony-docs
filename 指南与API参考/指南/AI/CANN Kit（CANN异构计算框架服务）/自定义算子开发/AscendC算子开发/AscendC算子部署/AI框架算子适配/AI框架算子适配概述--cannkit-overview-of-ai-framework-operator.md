---
title: "AI框架算子适配概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-overview-of-ai-framework-operator
fileName: cannkit-overview-of-ai-framework-operator
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 自定义算子开发 > AscendC算子开发 > AscendC算子部署 > AI框架算子适配"
updated: "2026-11-30 07:04:30"
---
# AI框架算子适配概述

本章节内容介绍AI框架调用自定义算子的方法。如下图所示，PyTorch和TensorFlow仅支持图模式。

AI框架调用时，除了需要提供DDK框架调用时需要的代码实现文件，还需要对插件进行适配开发。下文仅展示通过ONNX框架进行算子适配，TensorFlow框架开发流程与ONNX框架开发流程一致。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/yVRerHvUQ6Sp-TQKCvlktA/zh-cn_image_0000002826513055.png?HW-CC-KV=V1&HW-CC-Date=20261205T121216Z&HW-CC-Expire=31536000000&HW-CC-Sign=C661C22D3C28462C19844DB260FF7BE0685E53F2BE9971C55755673865252A7B)
