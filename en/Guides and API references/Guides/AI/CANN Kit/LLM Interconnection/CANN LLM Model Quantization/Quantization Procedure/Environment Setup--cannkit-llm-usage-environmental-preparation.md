---
title: "Environment Setup"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-llm-usage-environmental-preparation
fileName: cannkit-llm-usage-environmental-preparation
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > LLM Interconnection > CANN LLM Model Quantization > Quantization Procedure"
updated: "2026-12-02 11:46:44"
---
# Environment Setup

When deploying a large model on a PC with limited resources, you usually need to quantize the model. CANN LLM model quantization provides a quantization toolchain.

- LLM quantization tool: Provides 16-4 group linear quantization capabilities, covering the embedding, decoder, and LM head layers.
- Input: The original PyTorch model and the dataset involved in quantization.
- Output: Quantized model and quantization configuration file.
- Supported platform: Kirin X90 (all the following models are supported).

Download the required source model file from the model community website:

[Qwen2.5-1.5B download link](https://link.gitcode.com/?target=https://huggingface.co/Qwen/Qwen2.5-1.5B&from=https://gitcode.com/HarmonyOS_Samples/cannkit_samplecode_lm_engine_cpp/blob/master/CANN_LLM/CANN_LLM_Engine_Guide/CANN%2520LLM%2520%25E5%25A4%25A7%25E8%25AF%25AD%25E8%25A8%2580%25E6%25A8%25A1%25E5%259E%258B%25E8%25A7%25A3%25E5%2586%25B3%25E6%2596%25B9%25E6%25A1%2588.md&lang=zh&theme=white)

[DeepSeek-R1-Distill-Qwen-1.5B download link](https://link.gitcode.com/?target=https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B&from=https://gitcode.com/HarmonyOS_Samples/cannkit_samplecode_lm_engine_cpp/blob/master/CANN_LLM/CANN_LLM_Engine_Guide/CANN%2520LLM%2520%25E5%25A4%25A7%25E8%25AF%25AD%25E8%25A8%2580%25E6%25A8%25A1%25E5%259E%258B%25E8%25A7%25A3%25E5%2586%25B3%25E6%2596%25B9%25E6%25A1%2588.md&lang=zh&theme=white)

[Glm-1.5B download link](https://link.gitcode.com/?target=https://huggingface.co/zai-org/glm-edge-1.5b-chat&from=https://gitcode.com/HarmonyOS_Samples/cannkit_samplecode_lm_engine_cpp/blob/master/CANN_LLM/CANN_LLM_Engine_Guide/CANN%2520LLM%2520%25E5%25A4%25A7%25E8%25AF%25AD%25E8%25A8%2580%25E6%25A8%25A1%25E5%259E%258B%25E8%25A7%25A3%25E5%2586%25B3%25E6%2596%25B9%25E6%25A1%2588.md&lang=zh&theme=white)

[Qwen2.5-7B-Instruct download link](https://link.gitcode.com/?target=https://huggingface.co/Qwen/Qwen2.5-7B-Instruct&from=https://gitcode.com/HarmonyOS_Samples/cannkit_samplecode_lm_engine_cpp/blob/master/CANN_LLM/CANN_LLM_Engine_Guide/CANN%2520LLM%2520%25E5%25A4%25A7%25E8%25AF%25AD%25E8%25A8%2580%25E6%25A8%25A1%25E5%259E%258B%25E8%25A7%25A3%25E5%2586%25B3%25E6%2596%25B9%25E6%25A1%2588.md&lang=zh&theme=white)

[Qwen3-8B download link](https://link.gitcode.com/?target=https://huggingface.co/Qwen/Qwen3-8B&from=https://gitcode.com/HarmonyOS_Samples/cannkit_samplecode_lm_engine_cpp/blob/master/CANN_LLM/CANN_LLM_Engine_Guide/CANN%2520LLM%2520%25E5%25A4%25A7%25E8%25AF%25AD%25E8%25A8%2580%25E6%25A8%25A1%25E5%259E%258B%25E8%25A7%25A3%25E5%2586%25B3%25E6%2596%25B9%25E6%25A1%2588.md&lang=zh&theme=white)

#### Software Dependencies

1. Environment configuration: Download [Quantization Project](https://gitcode.com/HarmonyOS_Samples/cannkit_samplecode_lm_engine_cpp/tree/master/CANN_LLM/CANN_LLM_Engine_Model) and configure the environment by referring to **cannkit_samplecode_lm_engine_cpp/requirements.txt**.
2. CANN package:
  - Download CANN Tool Package and Platform Plug-in Package.
  - Note: Ensure that the plug-in package matches the CANN Kit version. For details about the mapping, see Getting Started.

#### Plug-in Package Installation

Download the CANN package and the plug-in package of the corresponding platform. For details about how to install the plug-in package, see [Development Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-preparations#installing-the-cann-tool-package).

#### Dataset Preparation

The quantization tool needs to calibrate data. Configure the dataset in a JSON file (for example, **dataset.json**) in the following JSON format and use the **text** field as the prompt keyword.

Example of the data sample format:

```
{
    "text": " prompt1 , ..."
},
{
    "text": " prompt2 , ..."
},
...
```

- Note: When using your own scenario data, you need to standardize the data text format to the preceding format and create the dataset based on the preceding JSON format and question style.

#### Modifying Settings

Create the **config.yaml** and **run.sh** files in the root directory **CANN_LLM_Engine_Model/** of the quantization project.

#### config.yaml

Note: When copying the content, delete the comments to avoid errors.

```
kd:
  enable: False                 # Enable distillation and quantization. If the value is False, the PTQ optimization policy is used.
  mode: blockwise               # Distillation mode: blockwise (block-wise quantization distillation) or modelwise (network-wide quantization distillation). The distilled mode is mandatory when enable is set to True.
  loss: mse                     # Distillation loss function
  micro_batch_size: 2           # Number of batches per card
  gradient_accumulation_steps: 4 # Number of gradient accumulation steps
  weight_decay: 0.0             # Weight decay coefficient
  warmup_steps: 10              # Number of warm-up steps
  num_epochs: 3                 # Number of training iterations
  learning_rate: !!float 1e-4   # Learning rate
  eval_step: 1                  # Number of validation steps
  logging_step: 50              # Number of log printing steps
  lr_scheduler_type: cosine     # Learning rate adjustment policy
  trainable_keys:                # Configure trainable parameters. The options are [quant_alpha, norm].
    - quant_alpha
    - norm
  no_split_module_classes:      # Granularity of multi-GPU sharding.
    - Qwen3DecoderLayer
    - Qwen2DecoderLayer
    - GlmDecoderLayer
    - LlamaDecoderLayer
    - HunYuanDecoderLayer

dataset:
  train_files:                  # Training/calibration data file, which must be in list format. The element format is "data file path:sampling ratio".
    - "/abs/path/dataset.json:1.0"
  ptq_samples: 1024             # Number of optimization samples in blockwise and PTQ modes. By default, all samples in the dataset are used.

extra_training_config:          # Training dtype
  fp16: True

cutoff_len: 128                 # Sample sequence length
num_samples: 256                # Number of calibration samples for activation quantization
quant_param_2: False            # Default value for Kirin X90: False
embedding_separate: True        # True: Save the embedding as a separate .bin file. False: Export the quantization parameters of the embedding to a quantization file.
lm_head_size:                   # Specify the length of the LM head.
```

The **train_files** must use YAML list format (one entry per line, prefixed with a hyphen), where each item consists of "absolute path to the data file:sampling ratio". The sampling ratio indicates the proportion of data sampled from that file, ranging from 0 to 1. Combined sampling from multiple files is supported. For example, to sample half from each of two datasets, you can configure it as follows:

```
dataset:
  train_files:
    - "/abs/path/corpus_a.jsonl:0.5"
    - "/abs/path/corpus_b.jsonl:0.5"
```

Do not set **train_files** to a scalar string (for example, **train_files: dataset.json**). Otherwise, the error "FileNotFoundError: Unable to find '/'" will be reported when the tool parses the dataset.

#### **run.sh**

Modify the four key points in the script based on the actual environment.

```
# !/bin/bash
# script description: run_develop script
# Copyright Huawei Technologies Co,Ltd.2010-2025.All rights reserved

# Modification 1: Enter the actual path of **harmony_tools/tools_dopt/dopt_pytorch_py3** in the **CANN** tool package.
qlibs='path/to/dopt_pytorch_py3'
export WANDB_DISABLED=true
export HF_DATASETS_OFFLINE=0
export PYTHONPATH=${qlibs}:$PYTHONPATH

# Modification 2: Set the mode to **CUDA** or **NPU**.
# In CUDA mode, if there are multiple devices, **CUDA_VISIBLE_DEVICES** can be set to **0**, **1**, **2**, **3**, ...
export DEVICE=cuda
export CUDA_VISIBLE_DEVICES=0
# NPU mode
# export DEVICE=npu
# export ASCEND_RT_VISIBLE_DEVICES=0

# Modification 3: Select the path for creating the project and create a folder with the same name as the test case to store the generated quantization file.
ROOT=.
testcase='output_dir'
RUN_FILE=${qlibs}/dopt/dopt_lm/opt_main.py
output_dir=${ROOT}/${testcase}/train_output
mkdir -p ${output_dir}
cp ${ROOT}/config.yaml $output_dir

# Modification 4: Path of the huggingface source model
model_path='path/to/model'
dopt_config=./${testcase}/dopt_config.json
quant_stage=$1

python -u \
    ${RUN_FILE} --model-path $model_path \
    --dopt-config $dopt_config \
    --optimize-config ${ROOT}/config.yaml \
    --quant-stage $quant_stage \
    --output-dir ${output_dir} 2>&1 | tee ${output_dir}/logs.log
```
