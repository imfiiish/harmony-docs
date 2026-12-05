---
title: "Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-glossary
fileName: cannkit-glossary
lang: en
section: "Guides and API references > Guides > AI > CANN Kit"
updated: "2026-12-02 11:46:39"
---
# Glossary

#### A

#### AIPP

AI Pre-Process (AIPP) is a module that preprocesses input data for AI inference. It converts image data in different formats into the standard input format of the NPU, which is referred to as "hardware image preprocessing." This allows for model adaptation without the need for retraining, resulting in improved inference performance.

#### AscendC; CANN operator development programming language

The C++ operator development APIs provided by Huawei Ascend and Kirin AI processors encapsulate hardware architecture abstraction, programming paradigms, and base and high-level APIs for custom operator development.

#### Ascend Tensor Compiler (ATC)

ATC is an offline model conversion tool provided by CANN Kit. It converts network models trained using frameworks such as Caffe, TensorFlow, ONNX, and MindSpore into offline models (in .om format) based on the Da Vinci architecture.

#### C

#### CPU twin debugging

During Ascend C operator development, CPU twin debugging is a function that simulates the running of operators on the CPU for debugging. It supports debugging items such as automatic accuracy comparison, printf printing, DumpTensor, assert, and GDB single-step debugging. This helps you quickly locate code logic and accuracy issues before operators are deployed on the NPU, improving the success rate of operator deployment on the NPU.

#### G

#### GE

Graph Engine (GE) is a neural network execution engine in graph mode. It is responsible for constructing computational graphs based on the model computation process and delivering the graphs to the Kirin hardware for execution. Compared with the eager mode, the graph mode can accelerate model execution and reduce model memory usage through GE technologies such as computational graph optimization, multi-stream parallelism, memory reuse, and model offload.

#### H

#### Host-side tiling

When the local memory cannot fully accommodate the input and output of an operator, data is tiled and computed in blocks on the host CPU. The tiling algorithm parameters are transferred to the kernel to guide the tiling of parallel data on the AI Core, allowing the AI Core, which is not good at scalar computation, to focus on computation tasks.

#### L

#### LLM engine

LLM Engine is a large language model inference solution based on CANN Kit. It provides accelerated encapsulation of compute links for foundation model services, including multi-step efficient serial connection, memory reuse, zero data copy, LoRA expansion, and multimodal expansion. It helps you complete model quantization, NPU affinity adaptation, and model conversion, achieving high-performance and low-power deployment of foundation models.

#### LoRA

Low-rank adaptation (LoRA) is a lightweight fine-tuning technology for foundation models. It attaches a floating-point LoRA branch to a pre-trained and quantized base model for scenario-specific training. This addresses the issue of accuracy degradation after model quantization. For specific scenarios (such as dialogue and translation), model fine-tuning is performed by training only a few LoRA parameters, while other base model parameters are frozen, significantly reducing training costs.

#### M

#### Maintenance testing debugging and optimization

CANN Kit provides the capabilities of collecting AI model performance statistics and obtaining performance data. You can analyze the performance data of a model and individual operators, and locate issues through layer-wise output accuracy comparison.

#### Z

#### Zero memory copy

Zero memory copy is a technology that directly encapsulates data stored in the ION memory (such as GPU texture data or model input data) into input and output tensors for inference, eliminating the need for data copying and saving memory and inference time.
