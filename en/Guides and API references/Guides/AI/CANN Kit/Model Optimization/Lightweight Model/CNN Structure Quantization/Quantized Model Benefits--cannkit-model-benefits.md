---
title: "Quantized Model Benefits"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-benefits
fileName: cannkit-model-benefits
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Optimization > Lightweight Model > CNN Structure Quantization"
updated: "2026-12-02 11:46:47"
---
# Quantized Model Benefits

#### Benefits of Quant_INT8-8

Take ResNet-18 as an example. Using the size reduction tool (Quant_INT8-8) can yield the following benefits.

| Framework | Dataset | Model | Original Precision | Precision After Retraining | Non-quantitative OM Offline Model Size (MB) | Quant_INT8-8 Quantized OM Offline Model Size (MB) |
| --- | --- | --- | --- | --- | --- | --- |
| TensorFlow | ImageNet | resnet-18(v2) | 70.0% | 70.0% | 22.457 | 11.9 |

#### Benefits of Classification Networks in NAS Mode

Take ResNet-18 as an example. Using the size reduction tool (NAS mode) can yield the following benefits.

| Framework | Dataset | Model | Parameter Count (MB) | Precision |
| --- | --- | --- | --- | --- |
| TensorFlow | ImageNet | ResNet-18 | 11.69 | 70.32% |
| TensorFlow | ImageNet | NASEA | 10.93 | 72.13%[1] |
| PyTorch | ImageNet | ResNet-18 | 11.69 | 69.6% |
| PyTorch | ImageNet | NASEA | 11.4 | 72.88% |

#### Benefits of Detection Networks

| Framework | Dataset | Model | Computation Workload (GB) | mAP@[.5, .95][2] |
| --- | --- | --- | --- | --- |
| SSD (backbone: ResNet-18) | COCO | ResNet-18 | 11.6 | 17.8[3] |
| SSD (backbone: ResNet-18) | COCO | NASEA | 9.25 | 18.4[3] |

#### Benefits of Segmentation Networks

| Framework | Dataset | Model | Computation Workload (GB) | mIOU[4] |
| --- | --- | --- | --- | --- |
| TensorFlow | VOC | ResNet-18 + Deeplab v3 | 40.9 | 54.1[5] |
| TensorFlow | VOC | NASEA | 28.3 | 56.1[5] |
| PyTorch | VOC | ResNet-18 + Deeplab v3 | 43.7 | 64.2 |
| PyTorch | VOC | NASEA | 30.7 | 65.1 |

[1] The precision is obtained by using the Tensorpack retraining model.

[2] The indicator is calculated as follows: obtain the APs for IoU from 0.5 to 0.95 with a step of 0.05, and then calculate the average of all APs.

[3] The precision is obtained by tests based on the COCO val2017 dataset.

[4] This indicator indicates the Mean Intersection over Union (MIoU). The IoU of each category is calculated first, and then the average value is calculated.

[5] The precision is obtained by tests based on the VOC val2012 dataset.
