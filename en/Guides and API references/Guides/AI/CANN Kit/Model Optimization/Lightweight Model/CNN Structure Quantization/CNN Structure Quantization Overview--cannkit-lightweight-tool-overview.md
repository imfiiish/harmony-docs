---
title: "CNN Structure Quantization Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-lightweight-tool-overview
fileName: cannkit-lightweight-tool-overview
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Optimization > Lightweight Model > CNN Structure Quantization"
updated: "2026-12-02 11:46:44"
---
# CNN Structure Quantization Overview

#### Overview

The lightweighting tool is an automatic tool that integrates model compression and neural architecture search (NAS). It is designed specifically for the NPU architecture and can perform in-depth optimization on deep neural networks. It helps developers automatically complete model lightweighting and neural architecture generation. Currently, the non-training mode, plugin-based quantization mode, and NAS training are supported.

- Non-training mode: You can input a model directly to reduce its size without retraining it. This mode is applicable if you wish to streamline the quantization process.
- Plugin-based quantization mode: Model quantization APIs are provided for you to calibrate or retrain floating-point models. This mode is easy to use, and is applicable if you have high requirements on the precision.
- NAS training: The classification, detection, and segmentation networks are supported. After configuring required search parameters and API functions, you can use the NAS tool to search for network models that meet the computing power restrictions. This mode is applicable if you wish to generate network architecture automatically.

| Mode | Supported Framework | Supported Strategy | Supported Device |
| --- | --- | --- | --- |
| Non-training quantization | TensorFlow and PyTorch | Quant_INT8-8 | Supports both CPU and GPU. When GPU is used, training is supported on a single server with a single graphics card. |
| Non-training quantization | ONNX | Quant_INT8-8, Quant_INT16-8 | Supports both CPU and GPU. When GPU is used, training is supported on a single server with a single graphics card. |
| Plugin-based quantization | TensorFlow | Quant_INT8-8 | Supports GPUs, on a single server with a single graphics card. |
| Plugin-based quantization | PyTorch | Quant_INT8-8, Quant_INT16-8 | Supports GPUs, on a single server with a single graphics card. |
| NAS training | TensorFlow and PyTorch | NASEA | Supports GPUs, on a single server with a single or multiple graphics cards. |

**Quant_INT8-8**: indicates 8-bit quantization for data and 8-bit quantization for weights.

**Quant_INT16-8**: indicates 16-bit quantization for data and 8-bit quantization for weights.

For quantization in the ONNX and PyTorch frameworks, the weight quantization granularity is **per-channel**. Historical platforms earlier than Kirin 9020 do not support per-channel quantization of the **Linear** operator. To avoid this issue, you can skip quantizing the **Linear** operator.

For details about the model benefits on the NPU through model size reduction and NAS, see [Model Benefits](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-benefits).

After tailoring the model by using the size reduction tool, you can convert the model to an offline model (OM) by using the ATC. For details, see [Quantization Model Conversion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-conversion-example#model-conversion-with-quantization-using-the-caffe-model-as-an-example).

The size reduction tool is stored in the **tools_dopt** directory.

| Directory and File | Description |
| --- | --- |
| tools_dopt/dopt_tf_py3 | Provides the tools and demo of non-training, plugin-based quantization, and NAS modes in the TensorFlow framework. |
| tools_dopt/dopt_pytorch_py3 | Provides the tools and demo of non-training, plugin-based quantization, and NAS modes in the PyTorch framework. |
| tools_dopt/dopt_onnx_py3 | Provides the non-training tool in the ONNX framework. |

#### Supported Scope

- Plugin-based quantization supports GPU training on a single server with a single graphics card.
- Non-training quantization is supported for CPU and GPU.
- The NAS tool supports quantization on a single server with a single or multiple graphics cards, for skeleton search in classification, detection, and segmentation scenarios. For details about the operating environment, see [Environment Setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-network-structure-search-training#environment-setup).

#### System Requirements

- If you are using TensorFlow, prepare the following before using this tool:
  - Python >= 3.10
  - Ubuntu 22.04
  - Tensorflow 2.8.0
  - GPU(s) supporting CUDA® graphics cards (optional for non-training quantization mode)
- If you are using PyTorch, prepare the following before using this tool:
  - Python >= 3.10
  - Ubuntu 22.04
  - PyTorch 1.11 or >= 2.5
  - opencv-python
  - GPU(s) supporting CUDA® graphics cards (optional for non-training quantization mode)
- If you are using ONNX, prepare the following before using this tool:
  - Python >= 3.10
  - Ubuntu 22.04
  - ONNX Runtime >= 1.15
  - ONNX >= 1.14

#### Developer Guide

The following lists the procedures and toolchain functions in different scenarios. You can select an appropriate optimization method based on the scenarios listed.

#### TensorFlow Developers

| **Developer Scenario** | **Dependency** | **Toolchain Function** | **Recommended Tool** | Advantage |
| --- | --- | --- | --- | --- |
| - Insufficient datasets and training resources - High usability requirement | - TensorFlow environment - Model PB file (manual conversion required) - Calibration dataset | Quant_INT8-8 | [TensorFlow Non-training Quantization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-no-training-and-quantization#tensorflow-model-quantization-in-non-training-mode) | No TensorFlow coding required, friendly to beginners |
| -High precision requirement -Sufficient datasets and training resources - Certain programming capability - Model training project in hand | - TensorFlow environment - Model .ckpt file - Training set - Test set - You need to quantize the model by calling the size reduction tool API and then retrain the model in the training project. | Quant_INT8-8 | [TensorFlow Plugin-based Quantization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-plugin-based-quantization#tensorflow-plugin-based-quantization) | Guaranteed model precision |
| - Automatically generating an applicable network architecture | - [Environment Setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-network-structure-search-training#environment-setup) - Training set - Test set - You need to write the model API code based on the instructions. | Searches for and generates a network architecture | [NAS Training](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-network-structure-search-training) | Automatically searches for excellent network architectures in specific scenarios based on the configuration information provided |

#### PyTorch Developers

| **Developer Scenario** | **Dependency** | **Toolchain Function** | **Recommended Tool** | **Advantage** |
| --- | --- | --- | --- | --- |
| - Insufficient datasets and training resources - High usability requirement | - PyTorch environment - Model parameter .pth file - Python model definition - Calibration dataset | Quant_INT8-8 | [PyTorch Non-training Quantization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-no-training-and-quantization#pytorch-model-quantization-in-non-training-mode) | No PyTorch coding required, friendly to beginners |
| -High precision requirement -Sufficient datasets and training resources - Certain programming capability | - PyTorch environment - Model parameter .pth file - Training set - Test set - You need to quantize the model by calling the size reduction tool API and then retrain the model. | Quant_INT8-8, Quant_INT16-8 | [PyTorch Plugin-based Quantization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-plugin-based-quantization#pytorch-plugin-based-quantization) | Guaranteed model precision |
| - Automatically generating an applicable network architecture | - [Environment Setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-network-structure-search-training#environment-setup) - Training set - Test set - You need to write the model API code based on the instructions. | Searches for and generates a network architecture | [NAS Training](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-network-structure-search-training) | Automatically searches for excellent network architectures in specific scenarios based on the configuration information provided |

#### ONNX Developers

| **Developer Scenario** | **Preparation** | **Toolchain Function** | **Recommended Tool** | Advantage |
| --- | --- | --- | --- | --- |
| - Insufficient datasets and training resources - High usability requirement | - ONNX Runtime environment - ONNX model - Calibration dataset | Quant_INT8-8, Quant_INT16-8 | [ONNX Non-training Quantization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-no-training-and-quantization#onnx-model-quantization-in-non-training-mode) | No coding required, friendly to beginners |
