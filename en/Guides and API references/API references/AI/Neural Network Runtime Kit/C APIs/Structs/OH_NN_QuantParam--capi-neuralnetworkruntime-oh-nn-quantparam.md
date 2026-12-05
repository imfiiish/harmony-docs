---
title: "OH_NN_QuantParam"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime-oh-nn-quantparam
fileName: capi-neuralnetworkruntime-oh-nn-quantparam
lang: en
section: "Guides and API references > API references > AI > Neural Network Runtime Kit > C APIs > Structs"
updated: "2026-12-02 11:53:37"
---
# OH_NN_QuantParam

```
typedef struct OH_NN_QuantParam {...} OH_NN_QuantParam
```

#### Overview

Defines the quantization information.

In quantization scenarios, the 32-bit floating-point data type is quantized into the fixed-point data type according to the following formula:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/gWXUvcmsTgOvvivnXvt9YQ/en-us_image_0000002800272322.png?HW-CC-KV=V1&HW-CC-Date=20261205T130643Z&HW-CC-Expire=31536000000&HW-CC-Sign=893EE62102719E4AB1E5AA937ED35E0B9D9FF768FAA88246EAC8EB211351C470)

where, **s** and **z** are quantization parameters, which are stored by **scale** and **zeroPoint** in OH_NN_QuantParam. **r** is a floating point number, **q** is the quantization result, **q_min** is the lower bound of the quantization result, and **q_max** is the upper bound of the quantization result. The calculation method is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/BrIcG60dROq4qzlsPLWkrw/en-us_image_0000002800112386.png?HW-CC-KV=V1&HW-CC-Date=20261205T130643Z&HW-CC-Expire=31536000000&HW-CC-Sign=551796AABBD92B4684BD531FE4148C612045180C2F2B25AF2DBD2B3DBE145806)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/BAP6PXOkTKygUwNW8RBrLg/en-us_image_0000002828552279.png?HW-CC-KV=V1&HW-CC-Date=20261205T130643Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AB7EFF486F762CF6B2DD3044BA2394A43434FFAAB9F3790661423F86377440F)

The **clamp** function is defined as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/dUErh8qmSaeZcvZKTg00Uw/en-us_image_0000002828672213.png?HW-CC-KV=V1&HW-CC-Date=20261205T130643Z&HW-CC-Expire=31536000000&HW-CC-Sign=876C09C9032A9F6C8108B6CDE6767A62A7CC7A6D92825447C4EB50BBEF1F5B3D)

**Since**: 9

**Deprecated from**: 11

**Substitute**: [NN_QuantParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime-nn-quantparam)

**Related module**: [NeuralNetworkRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime)

**Header file**: [neural_network_runtime_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t quantCount | Length of the numBits, scale, and zeroPoint arrays. In the per-layer quantization scenario, **quantCount** is usually set to **1**. That is, all channels of a tensor share a set of quantization parameters. In the per-channel quantization scenario, **quantCount** is usually the same as the number of tensor channels, and each channel uses its own quantization parameters. |
| const uint32_t *numBits | Number of quantization bits. |
| const double *scale | Pointer to the scale data in the quantization formula. |
| const int32_t *zeroPoint | Pointer to the zero point data in the quantization formula. |
