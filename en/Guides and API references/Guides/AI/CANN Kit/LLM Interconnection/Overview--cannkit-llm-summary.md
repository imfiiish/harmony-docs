---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-llm-summary
fileName: cannkit-llm-summary
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > LLM Interconnection"
updated: "2026-12-02 11:46:39"
---
# Overview

CANN LM Engine is a large model inference solution built upon CANN Kit. It provides unified acceleration encapsulation for compute pipelines and compute acceleration for large model workloads.

The Large Language Model (LLM) Engine is one of its specific application scenarios. In this scenario, it encapsulates the LLM compute pipelines with high-efficiency multi-step orchestration, memory reuse, and zero-copy data transfer. Additionally, it offers features including LoRA extension, multimodal extension, memory optimization, KV cache management optimization, speculative decoding, and device-cloud collaborative computing. These features ensure optimal energy efficiency and minimal system resource footprint. A comprehensive toolchain is also provided to assist you with model quantization, NPU affinity adaptation, and model conversion.

#### CANN LM Engine Component

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/f5PKilU5S5-kXthRvm-NPA/en-us_image_0000002828670551.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=69C4BF5C1CD568B61EDEC4F0BAB260B0658C662B02829A4D573C00C0AB460C4B)

- CANN LM Engine: CANN LM Engine provides end-to-end acceleration encapsulation for compute pipelines for large model services based on [Compute Acceleration Services and Standard APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit-llm-engine).
- CANN toolchain: provides model conversion, quantization, and Ascend C [toolchains](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-preparations).
- CANN hardware: acceleration based on the NPU, GPU, or CPU.

#### Model Requirement

The current version supports the Qwen2.5-1.5B, DeepSeek-R1-Distill-Qwen-1.5B, Glm-1.5b, Qwen2.5-7B-Instruct, and Qwen3-8B models.

#### Hardware

kirin X90 platform.

#### Quick Start

Based on the CANN hardware acceleration capability, the CANN LLM Engine provides high-performance and low-power LLMs, helping users obtain better experience based on the CANN hardware environment.

You can follow the pipeline sequence below to integrate an LLM into the CANN hardware environment:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/bb2OlZ7pRD-3fT-U8lWQAg/en-us_image_0000002800270664.png?HW-CC-KV=V1&HW-CC-Date=20261205T130508Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECFD545CF7BF71FCA4C6A4EC646E140E71F1E2F727AD0834EB4A003F8028E7C3)

1. Quantize the LLM. The input is the original model, and the output is the quantized weight and quantization parameter file.
2. Export the model structure to the ONNX format. The input is the original model structure and the quantized weight generated in the first step, and the output is the ONNX model and the NPU affinity adaptation of the model structure.
3. Convert the ONNX model to the CANN model structure format. The input is the ONNX model and quantization parameter file, and the output is the model defined in CANN format.
4. Integrate the LLM based on the CANN LLM Engine.
