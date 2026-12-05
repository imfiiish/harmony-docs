---
title: "模型转换前准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-preparing-for-model-conversion
fileName: cannkit-preparing-for-model-conversion
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 模型转换 > 离线模型转换"
updated: "2026-11-30 07:04:12"
---
# 模型转换前准备

CANN Kit当前仅支持Caffe、TensorFlow、ONNX和MindSpore模型转换为离线模型，其他格式的模型需要开发者自行转换为CANN Kit支持的模型格式。

1. 准备训练好的Caffe、TensorFlow、ONNX等模型。例如：[Caffe SqueezeNet V1.0](https://github.com/forresti/SqueezeNet)模型。
2. 参考[CANN工具包安装流程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-preparations#cann工具包安装流程)安装CANN工具包，使用CANN包中的ATC工具，将TensorFlow或Caffe模型转换为IR模型，使用方式请参见[模型转换示例](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-model-conversion-example)。

若TensorFlow或Caffe模型过大，可以在ATC转换之前使用轻量化工具（tools_dopt），使用方式请参见[模型轻量化](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-lightweight-tool-overview)。
