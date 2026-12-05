---
title: "NPU异构部署"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-optimization
fileName: cannkit-optimization
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 端侧部署 > 部署性能优化"
updated: "2026-11-30 07:04:13"
---
# NPU异构部署

#### 概述

异构是CANN Kit提供的异构计算能力，能够使开发者App在华为平台上充分享受到硬件平台的计算加速性能，同时提供非华为硬件平台的模型计算兼容性和计算加速，使开发者App开发过程归一化，不再需要为不同硬件平台适配不同模型或者计算框架，减少App开发及维护的难度。

异构的原理如下图所示，指定OP1、OP2、OP5~OPn在CPU上进行推理，OP3、OP4在NPU上进行推理。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/Etm9cbhGSpqob4lrqg-uBw/zh-cn_image_0000002797993098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8CA4AD5EA88CF8D32C76CDE11123926B6333E3FA30D447FD5641CE687EC9AB3)

实现异构可以通过在线调优方式，以下为在线调优参数设置接口，接口使用见[在线调优开发步骤](#在线调优开发步骤)。如要使用更丰富的设置和查询接口，请参见[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cannkit)。

**表1** 在线调优接口及功能介绍

| 接口名 | 描述 |
| --- | --- |
| OH_NN_ReturnCode HMS_HiAIOptions_SetTuningMode(OH_NNCompilation* compilation, HiAI_TuningMode tuningMode); | 芯片调优模式配置。 |
| OH_NN_ReturnCode HMS_HiAIOptions_SetTuningCacheDir(OH_NNCompilation* compilation, const char* cacheDir); | 芯片调优缓存目录配置。 |

#### 在线调优开发步骤

1. 设置芯片调优模式。
  - 调用OH_NNCompilation_ConstructWithOfflineModelFile，通过模型文件路径读取模型，创建模型编译实例。
  - 调用HMS_HiAIOptions_SetTuningMode向模型编译实例中设置芯片调优模式调优选项。
2. 调用[HMS_HiAIOptions_SetTuningCacheDir](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cannkit#hms_hiaioptions_settuningcachedir)向模型编译实例中设置芯片调优缓存目录调优选项。
3. 执行模型编译。
  设置好所需调优选项参数后，通过调用[OH_NNCompilation_Build](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_build)，传入创建模型编译实例，即可执行模型编译，编译成功则返回编译后的模型指针。后续流程同[模型推理](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-model-inference)。

#### 在线调优示例说明

以下示例代码设置调优参数SetTuningMode及SetTuningCacheDir，实现在线调优。

```
// 选择辅助调优模式
OH_NN_ReturnCode ret = HMS_HiAIOptions_SetTuningMode(compilation, HIAI_TUNING_MODE_HETER);
if (ret != OH_NN_SUCCESS) {
    OH_LOG_ERROR(LOG_APP, "HMS_HiAIOptions_SetTuningMode failed");
    return ret;
}
// 设置辅助调优的缓存目录
const char* cacheDir = "/data/storage/el2/base/files";
ret = HMS_HiAIOptions_SetTuningCacheDir(compilation, cacheDir);
if (ret != OH_NN_SUCCESS) {
    OH_LOG_ERROR(LOG_APP, "HMS_HiAIOptions_SetTuningCacheDir failed");
    return ret;
}
return OH_NN_SUCCESS;
```
