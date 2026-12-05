---
title: "Overview of AI Framework Operator Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overview-of-ai-framework-operator
fileName: cannkit-overview-of-ai-framework-operator
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C Operator Deployment > AI Framework Operator Adaptation"
updated: "2026-12-02 11:46:49"
---
# Overview of AI Framework Operator Adaptation

This section describes how to call custom operators in the AI framework. As shown in the following figure, PyTorch and TensorFlow support only the graph mode.

To call custom operators in the AI framework, you need to provide the code implementation file required for calling the DDK framework and plugin development. The following describes how to adapt operators using the ONNX framework. The development process of the TensorFlow framework is the same as that of the ONNX framework.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/czIuFwDcQZGDoV6ZASx7fA/en-us_image_0000002828550615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=636F135F6A71B90DBB7649975979FDC8D96E831570DA58F42E84DDC8FE04C4FB)
