---
title: "Model Zoo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-zoo
fileName: cannkit-model-zoo
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Optimization"
updated: "2026-12-02 11:46:39"
---
# Model Zoo

#### Overview

Model Zoo provides a hardware-optimized model library that you can call directly. In this library, you can find network models for typical scenarios like image classification, object detection, semantic segmentation, and super resolution. In this section, you will learn how to use CANN to ensure the optimal performance, performance-friendly model architectures, and the recommendation levels. You will be able to quickly learn how to set parameters of operators to achieve the optimal performance and energy efficiency on hardware, and how to optimize the model architecture for high performance and low power consumption.

#### Downloading Models from Model Zoo

In the **Download** column, the CAFFEMODEL, PB, and ONNX files represent original floating-point models. These models are implemented based on related papers and have been adjusted for NPU hardware affinity. Therefore, the input dimensions of these models may differ from those described in the corresponding papers.

The .om model files are built by standard IR operators, among which **quant8_8.om** is generated through quantization. All models can be visualized using the [Netron](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-visualization-tool-usage) tool.

The following table lists the name, performance, download, and other information of models in Model Zoo.

| Scenario | Network Model (Single-Batch) | Floating-Point Performance[1] (ms) | Quantization Performance[1] (ms) | Model Download | SHA-256 Checksum | See [2]. |
| --- | --- | --- | --- | --- | --- | --- |
| Image classification | Alexnet | 9.92 | 4.49 | [CAFFE&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/ff/v3/WgKijE0NS1qcJIJL5rCDHQ/hwhiaimodelzoo-alexnet-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T021106Z&HW-CC-Expire=315360000&HW-CC-Sign=D03730E37B9EBFFAEC47644A30978962191B2F56541246DD226972B507656CB5) | 36307375e641bd7d4a334f2c4cf0eafdea498e9f152ea3c1c51a704677ec3835 | [Thesis & Implementation](https://arxiv.org/abs/1404.5997) |
| Image classification | Resnet18 | 2.63 | 1.24 | [CAFFE&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/03/v3/vTERUl8GTluL09tUnJ7Jmw/hwhiaimodelzoo-resnet18-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T022402Z&HW-CC-Expire=315360000&HW-CC-Sign=8E92414759326736AAF39644547243127EBD3B0BCD89FFCA605B3DB3C65AE0E9) | 46a553aa7f871bd7f20432e05b45e8dd29c353baba1d378ff46b97bf713aa691 | [Thesis & Implementation](https://arxiv.org/abs/1512.03385) |
| Image classification | VGG16 | 16.56 | 8.55 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/7d/v3/eZPETpR5R4Si0TOrRWLw2w/hwhiaimodelzoo-vgg16-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T022823Z&HW-CC-Expire=315360000&HW-CC-Sign=905787AC426B8DCDC60182A253C32A13C720EA9362AB59A7C92BEC875AE116C9) | 2d13fb620ffac15a45966a62128d659257b0872824a8de319fc1e86049643fa4 | [Thesis & Implementation](https://arxiv.org/abs/1409.1556) |
| Image classification | VGG19 | 18.34 | 8.73 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/56/v3/2WnJO0m7QVma59q77O5Tgw/hwhiaimodelzoo-vgg19-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T022920Z&HW-CC-Expire=315360000&HW-CC-Sign=018A47C3CB9793EC67755780CDA451FA9961EE09F35CC4EAB5BD1E1BEB69495D) | 4306f34da7d12e4347037b9cf303ff9b6b73a5981bd11a0e9e389393e2f9c0b2 | [Thesis & Implementation](https://arxiv.org/abs/1409.1556) |
| Image classification | Resnet50 | 5.15 | 3.54 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/21/v3/qy49dCmnScexkAVOm__KCg/hwhiaimodelzoo-resnet50-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T022504Z&HW-CC-Expire=315360000&HW-CC-Sign=FA63DE6045E2E2D322C6E74EE472016A9F5CDEAAC865905B5E5870F8A2FA1F34) | a099a6fbfb961f895ee20a33ba15331687c9c56c4ca9dc4e7edd186d288f0e1f | [Thesis & Implementation](https://arxiv.org/abs/1512.03385) |
| Image classification | Inception_v3 | 6.56 | 3.76 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/cb/v3/8JaIaepzSX6R18exmIFWvQ/hwhiaimodelzoo-inceptionv3-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260630T085304Z&HW-CC-Expire=315360000&HW-CC-Sign=CA58ACE971928E59BB3AFD5CD47A799128825E2D3968B8744969E43700EFA5F3) | c87b0af87eb890b3dc88bf3100911f205ef0f4a89444f76828f0f26ff3fe4c74 | [Thesis & Implementation](https://arxiv.org/abs/1512.00567) |
| Image classification | Inception_v4 | 11.90 | 7.29 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/b3/v3/Vjc-YJpSRwec6ZuFcVk5kw/hwhiaimodelzoo-inceptionv4-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260630T085407Z&HW-CC-Expire=315360000&HW-CC-Sign=E26B8A1EB8F28D5948FD1F120A66B8289A48120871ADFE521C2272C68EFABDCB) | 7e07ac3d437a4b77f6126edce8aaad9161f4966b8a7ccf4ab45c201c7822f103 | [Thesis & Implementation](https://arxiv.org/abs/1602.07261) |
| Image classification | Inception_Resnet_v2 | 15.91 | 5.59 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/76/v3/gW-gLgQORFCqM8jtSSCbtQ/hwhiaimodelzoo-inceptionresnetv2-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260630T085208Z&HW-CC-Expire=315360000&HW-CC-Sign=594BCE4D6A89EA26B393BF951A5D8A9C2246CEF4C0F341667FE1692B6B8EEDAF) | 7aa61159af9d249a1005bd90ac9b73d12e783d2d1f47d2e04e3ec4d769bf2946 | [Thesis & Implementation](https://arxiv.org/abs/1602.07261) |
| Image classification | Mobilenet_v1 | 2.16 | 0.52 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/39/v3/YkAePn2HSgmW8U72yxB9dg/hwhiaimodelzoo-mobilenetv1-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T021901Z&HW-CC-Expire=315360000&HW-CC-Sign=0598ABBEB750C398FAF627D097153B1E5E443F3EFDAFD79C8D73E0441E3D439B) | 28c5f9eb98a4d73a7f84dd6e1bef0509fa69cc604da0957d802e6f88bc146379 | [Thesis & Implementation](https://arxiv.org/abs/1704.04861) |
| Image classification | Mobilenet_v2 | 2.49 | 1.18 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/a8/v3/DQrCYEWFRaO5bHS3nwZFRQ/hwhiaimodelzoo-mobilenetv2-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T022001Z&HW-CC-Expire=315360000&HW-CC-Sign=F88D21FC15927FC4DCBCF17655233D0667A0D6BB4F03CC783B0284D598E64C12) | b1bca0efb898c1d3d1afda50803f172724c7b02e1b7abb07581656cf7401d622 | [Thesis & Implementation](https://arxiv.org/abs/1801.04381) |
| Image classification | Mobilenet_v2_1.4 | 3.16 | 1.67 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/79/v3/NfX95ubPQGeiB0LsdJSRyw/hwhiaimodelzoo-mobilenetv2v1p4-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T022202Z&HW-CC-Expire=315360000&HW-CC-Sign=3129FE9051C4F6C6D4069C5F594A94624F3648A8B51F566FF760165D8D5C14E9) | d78e276b5cec8c311ac4ac582a11efcaa7704fba798b0639809bdd7f6944256b | [Thesis & Implementation](https://arxiv.org/abs/1801.04381) |
| Image classification | Mobilenet_v3_Large | 3.29 | 2.33 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/7c/v3/IykFBaHlQKqZDbm8U_zTIg/hwhiaimodelzoo-mobilenetv3-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T022301Z&HW-CC-Expire=315360000&HW-CC-Sign=8E67F96AF0C59F6B4D49C4C7A6A043339B63A9862B02EC1AE0C9B00AF56394AC) | b6a6ef84e2002e751a953de619a0442dd36d473612cee55362761ef14583d591 | [Thesis & Implementation](https://arxiv.org/abs/1905.02244) |
| Image classification | Googlenet | 34.69 | 1.64 | [ONNX&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/9b/v3/u6ZoAIfDQLSAeVKWD50Xgg/hwhiaimodelzoo-googlenet-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T021502Z&HW-CC-Expire=315360000&HW-CC-Sign=1D044A076BD2904EA81909F197AE090D6F0C299DF95780E61BFA9BF972B553DF) | b080ac170fd7a70d511c54864f4e4d4740c1cbd015cbdd7849732ff3da9109a2 | [Thesis & Implementation](https://arxiv.org/abs/1409.4842) |
| Image classification | Squeezenet_v1 | 2.13 | 1.24 | [ONNX&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/c3/v3/aC83DdmoTnqUfRdIWCw3Jw/hwhiaimodelzoo-squeezenetv1-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T022600Z&HW-CC-Expire=315360000&HW-CC-Sign=AC61C21E7BD0917461C9E237926C05E458263451793E77FC876C08A4EFB93A32) | 0af69192a0139a82e7ab534a5331e03bfd6375e7bf4ed3432dfc292303004fb3 | [Thesis & Implementation](https://arxiv.org/abs/1602.07360) |
| Object detection | SSD_mobilenetv2_voc | 5.02 | 2.84 | [CAFFE&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/1f/v3/p97a_G8OSDinS9Hv3nLrEg/hwhiaimodelzoo-mobilenetv2ssd-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T022101Z&HW-CC-Expire=315360000&HW-CC-Sign=FA866A41FEE5C63241B7CA8D8DB529260A70969BE341D51B89F798E229974800) | 18623a50030858340b23a204b8c65a3fe713f6591c205e6880ff6fa7b3ef1e05 | [Thesis 1 & Implementation 1](https://arxiv.org/abs/1801.04381), [Thesis 2 & Implementation 2](https://arxiv.org/abs/1512.02325) The main model is the SSD detection network. |
| Object detection | Yolo_v5 | 4.74 | 4.33 | [ONNX&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/b4/v3/gP0tjMfUQQab0ygbagoowA/hwhiaimodelzoo-yolo-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T023001Z&HW-CC-Expire=315360000&HW-CC-Sign=2279D6034CC3A72D9D44AE64AC1ABCBDD0D6AE2A7716E27DC99552714A415BDC) | 498efe2105fa2ee3f67d3eba270869d51ff667e149bbe4c86927be0bb635a4e3 | [thesis & implementation] ([https://arxiv.org/abs/1804.02767](https://arxiv.org/abs/1804.02767)), [official source code] ([https://github.com/ultralytics/yolov5](https://github.com/ultralytics/yolov5)) |
| Semantic segmentation | FCN | 131.23 | 62.76 | [CAFFE&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/c6/v3/3FbS7dMZRJaxIeFgbr4YjQ/hwhiaimodelzoo-fcn-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T021321Z&HW-CC-Expire=315360000&HW-CC-Sign=118FDF0E45EB36FAFA31952BCC96EFE73532BADF9FF44216BBF801417D935407) | ee77a2e8cd4ba37de6c0587c4c814d4fe5ec1326ae5f6e248ea5e3fdccc0d8e2 | [Thesis & Implementation](https://arxiv.org/abs/1605.06211) |
| Semantic segmentation | DeepLab_v3 | 17.40 | 13.87 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/2d/v3/RtruZ--kSjGi0qJ0WYVzvg/hwhiaimodelzoo-deeplabv3-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T021200Z&HW-CC-Expire=315360000&HW-CC-Sign=0189D9A959DFBF450849D3DBE694138AE18A500E55D8576E4FBC66382D3C48C2) | 979eab9c9416f034ba2592dfa47f8b0aaa4a7aa9ea9c9e0cc1ad87e68ebb0885 | [Thesis & Implementation](https://arxiv.org/abs/1706.05587) |
| Super resolution | VDSR | 17.71 | 10.67 | [CAFFE&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/a1/v3/ftoOofw5SJ-jyVV3BcpiQg/hwhiaimodelzoo-vdsr-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T022700Z&HW-CC-Expire=315360000&HW-CC-Sign=F52EADBB5DD4B34AE13D6A264447423CE0DD86993BDB74D331236C6177EF3AFF) | a1063d88e341d6abcf293eb1ba7aee10b5856abd8cd6b8c51594b4375933dc7a | [Thesis & Implementation](https://arxiv.org/abs/1511.04587) |
| Super resolution | FSRCNN | 17.24 | 17.02 | [TF&OM](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_package_901_9/ec/v3/K4RspWrzQs-v5rrBUXijpg/hwhiaimodelzoo-fsr-100.520.020.011.zip?HW-CC-KV=V1&HW-CC-Date=20260521T021400Z&HW-CC-Expire=315360000&HW-CC-Sign=65EE4FD0F2C20118FE99BEBD830FFA5836E60A45A7D2FCDF8002AAC2C3C450E9) | 55c7206c1851ef9b187790a7f8dbba4b58dc4808a1df9798cc0053059b81644c | [Thesis & Implementation](https://arxiv.org/abs/1608.00367) |

- [1] This performance data test is based on Huawei smartphones equipped with Kirin 9000 chips.
- [2] The original model file is obtained by referring to the paper and model training in the implementation example.

In addition to the network model recommended in Model Zoo, you can also customize a network model. Performance-friendly operators and computing architectures are listed below.

#### CANN Operator Performance Guide

In terms of usability, the provided operator functions are not limited. This guide introduces how to maximize operator performance based on the operator implementation mode.

#### NN Operators

| IR Operator | Performance and Guide | Recommendation Level |
| --- | --- | --- |
| Activation | The current hardware performance is optimal. | ☆☆☆☆☆ |
| HardSwish | The current hardware performance is optimal. | ☆☆☆☆☆ |
| PRelu | The current hardware performance is optimal. | ☆☆☆☆☆ |
| BNInference | The current hardware performance is optimal. When Conv (depthwise) and Bn are used together, image fusion is performed. | ☆☆☆☆☆ |
| Convolution | The performance is optimal when the values of **Cin** and **Cout** are multiples of 16. | ☆☆☆☆☆ |
| QuantizedConvolution | The performance is optimal when the values of **Cin** and **Cout** are multiples of 32. | ☆☆☆☆☆ |
| ConvTranspose | - The performance is optimal when the values of **Cin** and **Cout** are multiples of 16. - The performance is optimal for kernel 1x1, 2x2, 3x3, and 8x8. | ☆☆☆☆☆ |
| BiasAdd | The current hardware performance is optimal. When Conv (depthwise) and BiasAdd are used together, image fusion is performed. | ☆☆☆☆☆ |
| Eltwise | The current hardware performance is optimal. | ☆☆☆☆☆ |
| LRN | The current hardware performance is good. - The average variance is calculated, leading to a heavy computing workload. Therefore, the performance is worse than that of batchNorm. - Mainly used for image enhancement and is sensitive to precision calculation. If the NPU uses FP16 for calculation, there may be precision risks. | ☆☆☆ |
| ConvolutionDepthwise | The current hardware performance is optimal. | ☆☆☆☆☆ |
| QuantizedConvolutionDepthwise | The current hardware performance is optimal. | ☆☆☆☆☆ |
| FullyConnection | The performance is limited by the DDR bandwidth. The operator is not limited by the computing power. Set the weight properly during algorithm design. | ☆☆☆☆☆ |
| QuantizedFullyConnection | The performance is limited by the DDR bandwidth. The operator is not limited by the computing power. Set the weight properly during algorithm design. | ☆☆☆☆☆ |
| PoolingD | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Scale | The current hardware performance is optimal. When Conv (depthwise) and Scale are used together, image fusion is performed. | ☆☆☆☆☆ |
| ShuffleChannel | The performance is better on phones using Kirin 9000 chips. On phones using other chips, the function can merely work, without optimizing the performance. | ☆ |
| ShuffleChannelV2 | Used for supporting operators in ANNs. The function works, but the performance is poor. | ☆ |
| Softmax | The current hardware performance is optimal. The performance is optimal for 4-dimensional input, when axis = 1, and softmax is implemented based on channel C. | ☆☆☆☆☆ |
| TopK | Used for supporting operators in ANNs. The function works, but the performance is poor. | ☆ |
| LogSoftmax | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Rank | Shape inference operator, which can be canceled during model compilation. | ☆☆☆☆☆ |
| ScatterNd | Irregular data migration. The performance is poor, and is not recommended for frequent use. | ☆☆☆ |
| LogicalXor | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Threshold | The current hardware performance is optimal. | ☆☆☆☆☆ |
| AxisAlignedBboxTransform | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Normalize | The current hardware performance is optimal. | ☆☆☆☆☆ |
| SVDF | The current hardware performance is optimal. | ☆☆☆☆☆ |
| ReduceMean | The current hardware performance is optimal. | ☆☆☆☆☆ |
| LayerNorm | The current hardware performance is optimal. - The average variance is calculated, leading to a heavy computing workload. Therefore, the performance is worse than that of batchNorm. - Mainly used for image enhancement and is sensitive to precision calculation. If the NPU uses FP16 for calculation, there may be precision risks. | ☆☆☆ |
| InstanceNorm | The current hardware performance is good. - The average variance is calculated, leading to a heavy computing workload. Therefore, the performance is worse than that of batchNorm. - Mainly used for image enhancement and is sensitive to precision calculation. If the NPU uses FP16 for calculation, there may be precision risks. | ☆☆☆ |
| PriorBox | The current hardware performance is optimal. | ☆☆☆☆☆ |
| LSTM | The current hardware performance is good, but the supported functions are limited. | ☆☆☆☆ |

#### Math Operators

| IR Operator | Performance and Guide | Recommendation Level |
| --- | --- | --- |
| Add | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Mul | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Expm1 | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Ceil | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Sin | The performance is poor. | ☆ |
| Cos | The performance is poor. | ☆ |
| Floor | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Log1p | The current hardware performance is optimal. | ☆☆☆☆☆ |
| LogicalAnd | The current hardware performance is optimal. | ☆☆☆☆☆ |
| LogicalNot | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Maximum | The performance is better on phones using Kirin 9000 chips. On phones using other chips, the function can merely work, without optimizing the performance. | ☆ |
| Minimum | The performance is better on phones using Kirin 9000 chips. On phones using other chips, the function can merely work, without optimizing the performance. | ☆ |
| Equal | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Reciprocal | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Sqrt | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Square | The current hardware performance is optimal. | ☆☆☆☆☆ |
| CastT | The performance is better on phones using Kirin 9000 chips. On phones using other chips, the function can merely work, without optimizing the performance. | ☆ |
| Sign | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Exp | The current hardware performance is optimal. | ☆☆☆☆☆ |
| FloorMod | The current hardware performance is optimal. | ☆☆☆☆☆ |
| GreaterEqual | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Greater | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Less | The current hardware performance is optimal. | ☆☆☆☆☆ |
| MatMul | The current hardware performance is optimal. | ☆☆☆☆☆ |
| RealDiv | The performance is poor. It is recommended that you use mul or Reciprocal+mul. | ☆ |
| Rint | The performance is better on phones using Kirin 9000 chips. On phones using other chips, the function can merely work, without optimizing the performance. | ☆ |
| Round | The performance is better on phones using Kirin 9000 chips. On phones using other chips, the function can merely work, without optimizing the performance. | ☆ |
| Rsqrt | The performance is better on phones using Kirin 9000 chips. On phones using other chips, the function can merely work, without optimizing the performance. | ☆ |
| Sub | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Range | The performance is optimal during model compilation. | ☆☆☆☆☆ |
| Acos | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Asin | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Log | The current hardware performance is optimal. | ☆☆☆☆☆ |
| LogicalOr | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Neg | The current hardware performance is optimal. | ☆☆☆☆☆ |
| ReduceProdD | The performance is better on phones using Kirin 9000 chips. On phones using other chips, the function can merely work, without optimizing the performance. | ☆ |
| ReduceSum | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Tan | The performance is poor. | ☆ |
| Power | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Pow | The performance is poor. | ☆ |
| ArgMaxExt2 | The current hardware performance is optimal. | ☆☆☆☆ |
| FloorDiv | The performance is poor. Not recommended. | ☆ |
| NotEqual | The current hardware performance is optimal. | ☆☆☆☆☆ |
| LessEqual | The current hardware performance is optimal. | ☆☆☆☆☆ |
| SquaredDifference | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Atan | The current hardware performance is optimal. | ☆☆☆☆☆ |
| BatchMatMul | The current hardware performance is optimal. | ☆☆☆☆☆ |
| ClipByValue | The current hardware performance is optimal. | ☆☆☆☆☆ |
| L2Normalize | The current hardware performance is optimal. | ☆☆☆☆☆ |
| ReduceMax | The performance is better on phones using Kirin 9000 chips. On phones using other chips, the function can merely work, without optimizing the performance. | ☆ |
| ReduceMin | The performance is better on phones using Kirin 9000 chips. On phones using other chips, the function can merely work, without optimizing the performance. | ☆ |

#### Array Operators

| IR Operator | Performance and Guide | Recommendation Level |
| --- | --- | --- |
| ConcatD | The current hardware performance is optimal. When **Cin** and **Cout** are both multiples of 16, image fusion is performed to achieve the optimal performance. | ☆☆☆☆☆ |
| FakeQuantWithMinMaxVars | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Reshape | The current hardware performance is optimal. In some scenarios, operators are fused and canceled. | ☆☆☆☆☆ |
| SplitD | The current hardware performance is optimal. When **Cin** and **Cout** are both multiples of 16, image fusion is performed to achieve the optimal performance. | ☆☆☆☆☆ |
| SplitV | The performance is poor due to out-of-order data rearrangement. | ☆ |
| Unpack | The performance is poor due to out-of-order data rearrangement. | ☆ |
| Flatten | The performance is poor due to out-of-order data rearrangement. | ☆ |
| Slice | The performance is poor due to out-of-order data rearrangement. | ☆ |
| ExpandDims | Shape inference operator, which can be canceled during model compilation. | ☆☆☆☆☆ |
| GatherV2D | The performance is poor due to out-of-order data rearrangement. | ☆ |
| GatherNd | The performance is poor due to out-of-order data rearrangement. | ☆ |
| Pack | The performance is poor due to out-of-order data rearrangement. | ☆ |
| SpaceToDepth | The performance is poor due to out-of-order data rearrangement. | ☆ |
| DepthToSpace | The performance is poor in most cases due to out-of-order data rearrangement. The performance is specially optimized and better in the four-grid scenario (**Cin** = **4**, **block** = **1**). | ☆☆ |
| StridedSlice | The performance is poor due to out-of-order data rearrangement. | ☆ |
| SpaceToBatchND | The performance is poor due to out-of-order data rearrangement. | ☆ |
| BatchToSpaceND | The performance is poor due to out-of-order data rearrangement. | ☆ |
| Tile | The performance is poor due to out-of-order data rearrangement. | ☆ |
| Size | Shape inference operator, which can be canceled during model compilation. | ☆☆☆☆☆ |
| Fill | The performance is poor due to out-of-order data rearrangement. | ☆ |
| Select | The function can merely work. | ☆☆ |
| PadV2 | The performance is good in the scenario where zeros are padded in the height and width directions. The performance is poor in other scenarios due to out-of-order data rearrangement. | ☆☆☆ |
| Squeeze | Shape inference operator, which can be canceled during model compilation. | ☆☆☆☆☆ |
| Pad | The performance is good in the scenario where zeros are padded in the height and width directions. The performance is poor in other scenarios due to out-of-order data rearrangement. | ☆☆☆ |
| MirrorPad | The performance is poor in other scenarios due to out-of-order data rearrangement. | ☆ |
| OneHot | The performance is poor in other scenarios due to out-of-order data rearrangement. | ☆ |
| Shape | Shape inference operator, which can be canceled during model compilation. | ☆☆☆☆☆ |
| Dequantize | The current hardware performance is optimal. | ☆☆☆☆☆ |
| Quantize | The current hardware performance is optimal. | ☆☆☆☆☆ |

#### Detection Operators

| IR Operator | Performance and Guide | Recommendation Level |
| --- | --- | --- |
| Permute | The hardware is not suitable for too many such operations due to out-of-order data rearrangement, although related optimizations have been made. | ☆☆☆ |
| SSDDetectionOutput | The current performance is optimal. | ☆☆☆☆☆ |

#### Image Operators

| IR Operator | Performance and Guide | Recommendation Level |
| --- | --- | --- |
| ImageData DynamicImageData ImageCrop ImageChannelSwap ImageColorSpaceConvertion ImageResize ImageDataTypeConversion ImagePadding | Operators related to AIPP image processing. The hardware performance is optimal. | ☆☆☆☆☆ |
| CropAndResize | The function works, but the performance is poor. | ☆ |
| ResizeBilinear ResizeBilinearV2 Interp | The hardware performance is optimal in most scenarios, but needs to be optimized in a few scenarios. | ☆☆☆☆☆ |
| ResizeNearestNeighbor Upsample | The hardware performance is optimal in most scenarios, but needs to be optimized in a few scenarios. | ☆☆☆☆☆ |
| Crop | The function works, but the performance is poor. | ☆ |
| NonMaxSuppressionV3D | The function works, but the performance is poor. | ☆ |

#### Performance-Friendly Computing Structure

| Application Scenario | Network Type | Recommendation Level | Recommendation Description |
| --- | --- | --- | --- |
| Classification network | AlexNet | ☆☆☆☆ | The weight of the full-connection layer is large, and the bandwidth is limited during inference. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | VGG16 | ☆☆☆☆ | The weight of the full-connection layer is large, and the bandwidth is limited during inference. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | VGG19 | ☆☆☆ | The weight of the full-connection layer is large, and the bandwidth is limited during inference. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | ResNet18/34/50/101/152 | ☆☆☆☆☆ | The weight of the model is moderate, and the hardware computing power usage is close to 100%. You can download the ResNet-50 model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | GoogleNet | ☆☆☆☆ | The hardware computing power usage is close to 75%. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | InceptionV3 | ☆☆☆☆ | The hardware computing power usage is close to 85%. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | InceptionV4 | ☆☆☆☆ | The hardware computing power usage is close to 85%. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | Inception_Resnet_v2 | ☆☆☆☆ | The hardware computing power usage is close to 90%. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | Xception | ☆☆☆☆ | The hardware computing power usage is close to 85%. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | MobileNet_v1 | ☆☆☆☆☆ | The weight of the model is moderate, and the hardware computing power usage is close to 95%. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | MobileNet_v2 | ☆☆☆☆☆ | The weight of the model is moderate, and the hardware computing power usage is close to 95%. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | MobileNet_v3 | ☆☆☆☆☆ | The weight of the model is moderate, and the hardware computing power usage is close to 95%. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | SqueezeNet | ☆☆☆☆☆ | The weight of the model is moderate, and the hardware computing power usage is close to 95%. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Classification network | DenseNet | ☆☆☆☆☆ | The weight of the model is moderate, and the hardware computing power usage is close to 95%. |
| Classification network | ShuffleNet_v1 ShuffleNet_v2 | ☆ | A large number of shuffleChannel operations are involved. The model transfers data between memories and is not computing-limited. The bandwidth of the network is limited. The shuffleChannel supports the function but does not ensure the optimal performance. |
| Classification network | Resnext | ☆☆☆☆ | The hardware computing power usage is close to 85%. |
| Classification network | EfficientNet | ☆☆☆☆☆ | The weight of the model is moderate, and the hardware computing power usage is close to 95%. |
| Classification network | SENet | ☆☆☆☆ | The hardware computing power usage is close to 75%. |
| Object detection | Faster_RCNN | ☆☆☆☆☆ | The hardware computing power usage is close to 85%. |
| Object detection | SSD | ☆☆☆☆ | The hardware computing power usage is close to 85%. Currently, this model can be generated only through the ATC process. |
| Object detection | FPN | ☆☆☆☆☆ | The hardware computing power usage is close to 90%. The post-processing is not included in the model, but is implemented by the algorithm independently. |
| Semantic segmentation | FCN | ☆☆☆☆☆ | The hardware computing power usage is close to 85%. As the model's computing workload is heavy, parameters need to be tailored during actual deployment. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Semantic segmentation | DeepLabV3 | ☆☆☆ | The hardware computing power usage is close to 60%. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Semantic segmentation | Unet | ☆☆☆ | The hardware computing power usage is close to 60%. |
| Semantic segmentation | MaskRcnn | ☆☆ | The hardware computing power usage is close to 80% (only for the TF-to-OM version, not supported in IR interconnection mode). |
| Semantic segmentation | PSPNet | ☆☆☆ | The pyramid pooling operators are not supported. The model is equivalent to multiple pools, but the performance is average. |
| Super resolution | VDSR | ☆☆☆☆☆ | The hardware computing power usage is close to 85%, which can meet the real-time super resolution requirements. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Super resolution | FSRCNN | ☆☆☆☆ | The hardware computing power usage is close to 70%, which can meet some real-time super resolution requirements. You can download the model from [Model Zoo](#downloading-models-from-model-zoo). |
| Super resolution | SRCNN | ☆☆☆☆ | The hardware computing power usage is close to 70%. The model meets partial real-time super-resolution requirements. |
| Super resolution | DnCNN | ☆☆☆☆ | The hardware computing power usage is close to 65%. Due to heavy computing workload, only partial real-time super-resolution requirements can be met. |
| Super resolution | DRCN | ☆☆☆☆ | The hardware computing power usage is close to 65%. Due to heavy computing workload, only partial real-time super-resolution requirements can be met. |
| Super resolution | DRRN | ☆☆☆ | The hardware computing power usage is close to 60%. Due to heavy computing workload, only partial real-time super-resolution requirements can be met. |
| Super resolution | EnhanceNet | ☆☆☆ | The hardware computing power usage is close to 60%. Due to heavy computing workload, only partial real-time super-resolution requirements can be met. |
| Voice and semantics | RNN | ☆☆ | Only a few functions are supported. |
| Voice and semantics | LSTM | ☆☆ | Only a few functions are supported. |
| Voice and semantics | Transformer | ☆☆☆☆ | The hardware computing power usage is close to 70%. |
| Voice and semantics | Bert | ☆☆☆☆ | The hardware computing power usage is close to 70%. |
