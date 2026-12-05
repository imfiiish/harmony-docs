---
title: "Transformer Quantization Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-transformer-quant-overview
fileName: cannkit-transformer-quant-overview
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Optimization > Lightweight Model > Transformer Quantization"
updated: "2026-12-02 11:46:44"
---
# Transformer Quantization Overview

#### Overview

The lightweighting tool provides quantization and fine-tuning capabilities for Transformer models. Currently, it supports low-bit quantization of large language models, plugin-based quantization, and LoRA fine-tuning of quantized base models. After the quantization is complete, you can extract quantization parameters and export the ONNX model through the quantized model export process for OMC/OMG offline model compilation.

- Low-bit quantization of large language models: 4-bit quantization is supported for large language models. Activation tensors support static quantization with s16 and dynamic quantization with s8. Static quantization uses the standard two-stage process: weight quantization and activation quantization. Dynamic quantization can be completed after weight quantization and is recommended for developers who want to quickly compress large models.
- Plugin-based quantization mode: Model quantization APIs are provided for you to calibrate or retrain floating-point models. This mode is easy to use, and is applicable if you have high requirements on the precision.
- Quantized base model + LoRA fine-tuning: A LoRA branch is added to the quantized base model for training in specific scenarios. This quantized base model + LoRA structure enables quantization loss recovery and continued training for downstream tasks.
- Quantized model export: Both quantized base model and quantized LoRA weights are supported. Quantization parameters are extracted and ONNX models are exported based on the quantization policy file and quantization weights.

| Mode | Supported Framework | Supported Strategy | Supported Device |
| --- | --- | --- | --- |
| Low-bit quantization of large language models | PyTorch | Quant_INT8-4_ECO | Supports GPUs/NPUs, on a single server with a single graphics card. |
| Plugin-based quantization | PyTorch | Quant_aigc_ptq, Quant_aigc_qat, Quant_INT8-4_ECO | Supports GPUs/NPUs, on a single server with a single graphics card. |
| LoRA fine-tuning on a quantized base model | PyTorch | LoRA branch Quant_INT16-8 | Supports GPUs/NPUs, on a single server with a single graphics card. |

Quant_aigc_ptq: 8-bit data quantization and 8-bit weight quantization. Quantization parameters are calibrated.

Quant_aigc_qat: 8-bit data quantization (default, can be set to 16-bit) and 8-bit weight quantization. Quantization parameters support training and fine-tuning.

Quant_INT8-4_ECO: dynamic 8-bit data quantization and 4-bit weight quantization. Quantization parameters support training and fine-tuning.

#### Application Scope

- Plugin-based quantization supports GPU/NPU training on a single server with a single graphics card.
- Large language models now support low-bit quantization on GPUs and NPUs.
- LoRA fine-tuning of the quantized base model supports GPU/NPU training on a single server with a single graphics card.

#### System Requirements

If you are using PyTorch, prepare the following before using this tool:

- Python >= 3.10
- Ubuntu 22.04
- PyTorch 2.7.1
- opencv-python
- The GPU must be a graphics card that supports CUDA, and the NPU must be an Ascend compute card.

#### Developer Guide

You can select an appropriate optimization method based on the scenarios listed.

| Developer Scenario | Toolchain Function | Recommended Tool | Advantage |
| --- | --- | --- | --- |
| - Insufficient datasets and training resources - High usability requirement - Performing lower 4-bit quantization for the large language model | Quant_INT8-4_ECO | [One-Stop Quantization for LLMs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-large-language-one-stop) | Dynamic quantization recommended, no model reconstruction required and friendly to beginners |
| - Certain programming capability - Model training project in hand - Transformers structure | Quant_aigc_ptq, Quant_aigc_qat Quant_INT8-4_ECO | [Plugin-based Quantization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-plug-in-quantification) | Open APIs, allowing users to perform quantization based on model optimization projects |
| - The quantized model requires further training in specific scenarios. - Fixing quantization precision loss | LoRA branch Quant_INT16-8 | [LoRA Fine-Tuning on a Quantized Base Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-external-lora-fine-tuning) | Only LoRA parameters are trained, resulting in low training cost. |
| - Deployment required after quantization | Quantization parameter file and ONNX model | [Exporting a Quantized Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-quant-model-export) | Supporting quantized base model and external LoRA weights |

The lightweighting tool is stored in the **tools_dopt** directory.

| Directory and File | Description |
| --- | --- |
| tools_dopt/dopt_pytorch_py3 | Provides the tools and demo for plugin-based quantization in the PyTorch framework, low-bit quantization for large language models, and LoRA fine-tuning on a quantized base model. |
