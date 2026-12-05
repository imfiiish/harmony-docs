---
title: "OH_NN_QuantParam"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-neuralnetworkruntime-oh-nn-quantparam
fileName: capi-neuralnetworkruntime-oh-nn-quantparam
lang: cn
section: "指南与API参考 > API参考 > AI > Neural Network Runtime Kit（Neural Network运行时服务） > C API > 结构体"
updated: "2026-11-30 07:15:20"
---
# OH_NN_QuantParam

```
typedef struct OH_NN_QuantParam {...} OH_NN_QuantParam
```

#### 概述

量化信息。

在量化的场景中，32位浮点型数据根据以下公式量化为定点数据：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/eZ6D-xIOSbGSPU3_xQa4nA/zh-cn_image_0000002797994650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121320Z&HW-CC-Expire=31536000000&HW-CC-Sign=722173A66E37AB631268C27FE132068748E4CA98E862F761430E2B2C371E0078)

其中s和z是量化参数，在OH_NN_QuantParam中通过scale和zeroPoint保存，r是浮点数，q是量化后的结果，q_min是量化后下界，q_max是量化后的上界，计算方式如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/zYcKrReaR8yEh397KWxzKg/zh-cn_image_0000002826634519.png?HW-CC-KV=V1&HW-CC-Date=20261205T121320Z&HW-CC-Expire=31536000000&HW-CC-Sign=6172CE5E6597F8618AA503B8484F1E4EEA0748E72EE0A57315D9382FEB71A92A)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/wag4bxSDQAm0DFU90TRsOA/zh-cn_image_0000002826514581.png?HW-CC-KV=V1&HW-CC-Date=20261205T121320Z&HW-CC-Expire=31536000000&HW-CC-Sign=04E13296A88B5D5764D7C6036BE1C97F56AE23C7687B8BC31390169733D13E04)

clamp函数定义如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/iYv-wnX1T1yJ_U0yu_JEkA/zh-cn_image_0000002798154586.png?HW-CC-KV=V1&HW-CC-Date=20261205T121320Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A5701A70FE7BB23E360A0CA8D7A4FF00C9033F86086B2F2FE41244B529FDADC)

**起始版本：** 9

**废弃版本：** 11

**替代接口：** [NN_QuantParam](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-neuralnetworkruntime-nn-quantparam)

**相关模块：** [NeuralNetworkRuntime](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-neuralnetworkruntime)

**所在头文件：** [neural_network_runtime_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-neural-network-runtime-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t quantCount | 指定numBits、scale和zeroPoint数组的长度。在per-layer量化的场景下，quantCount通常指定为1，即一个张量所有通道共享一套量化参数；在per-channel量化场景下，quantCount通常和张量通道数一致，每个通道使用自己的量化参数。 |
| const uint32_t *numBits | 量化位数。 |
| const double *scale | 指向量化公式中scale数据的指针。 |
| const int32_t *zeroPoint | 指向量化公式中zero point数据的指针。 |
