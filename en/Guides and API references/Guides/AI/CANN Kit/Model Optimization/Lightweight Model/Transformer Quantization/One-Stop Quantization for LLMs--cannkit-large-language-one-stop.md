---
title: "One-Stop Quantization for LLMs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-large-language-one-stop
fileName: cannkit-large-language-one-stop
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Optimization > Lightweight Model > Transformer Quantization"
updated: "2026-12-02 11:46:45"
---
# One-Stop Quantization for LLMs

#### Overview

This tool provides the 4-bit quantization capability for large language models (LLMs). It supports static s16 quantization and dynamic s8 quantization for activation tensors. For static quantization, the standard two-stage quantization process is used: weight quantization and activation quantization. Dynamic quantization requires only the weight quantization in the first stage. Dynamic quantization is recommended.

**Table 1** Input and output description of the two stages

| Stage | Input | Output |
| --- | --- | --- |
| Stage 1 (weight quantization) | - Provided by you - JSON dataset (**text** field as the prompt) - HuggingFace model path (your floating-point model) - Quantization configuration and execution files - config.yaml - run.sh | - **dopt_config.json**: After the quantization strategy of this file is configured, perform this stage again. - **trained_quant_weight.pth**: weight quantization parameters. **Note**: You need to manually configure the quantization strategy in the **dopt_config.json** file generated in this stage and then perform this stage again. |
| Stage 2 (activation quantization) | - Provided by you - JSON dataset (**text** field as the prompt) - HuggingFace model path (your floating-point model) - Quantization configuration and execution files - config.yaml - run.sh | trained.pth: used for quantization simulation verification. |

Dynamic quantization does not require stage 2.

#### Preparations for Quantization

- Hugging Face floating-point model
- JSON dataset (**text** field used as the prompt)
- Quantization configuration file [config.yaml](#configyaml-example)
- [run.sh](#runsh-example) execution script

- LLMs are loaded using **AutoModelForCausalLM** and **AutoTokenizer**. Therefore, your Hugging Face floating-point model must meet the requirements of this loading mode.
- The environment where the **run.sh** script is executed must be the same as your training or inference environment. Otherwise, model loading or inference may fail.

#### config.yaml Example

**config.yaml** is used for model quantization configuration. Configure it as required. The following example is for reference only. For details about the parameters, see [config.yaml Parameter Description](#configyaml-parameter-description).

```
kd:
  enable: False
  mode: blockwise
  loss: mse
  micro_batch_size: 2
  gradient_accumulation_steps: 4
  weight_decay: 0.0
  warmup_steps: 10
  num_epochs: 3
  learning_rate: !!float 1e-4
  weight_lr: !!float 1e-5
  norm_lr: !!float 1e-4
  eval_step: 1
  logging_step: 50
  lr_scheduler_type: cosine
  trainable_keys:
    - quant_alpha
    - norm
  no_split_module_classes:
    - Qwen2DecoderLayer
    - GlmDecoderLayer
    - LlamaDecoderLayer
    - HunYuanDecoderLayer
dataset:
  train_files:
    - dataset.json
  ptq_samples: 1024
extra_training_config:
  fp16: True
cutoff_len: 1024
num_samples: 256
```

#### config.yaml Parameter Description

The following table describes the key parameters in the **config.yaml** file.

| Category | Category | Default Value | Description |
| --- | --- | --- | --- |
| kd (for quantization distillation configuration) | enable | False | - **True:** The distillation quantization strategy is used. - **False**: The non-training quantization strategy is used, delivering high efficiency and stable performance. |
| kd (for quantization distillation configuration) | mode | blockwise | - **modelwise**: Network-wide quantization distillation is used. - **blockwise**: Block-wise quantization distillation is used. |
| kd (for quantization distillation configuration) | loss | mse | Quantization distillation loss function. Only MSE is supported. |
| kd (for quantization distillation configuration) | micro_batch_size | 2 | Single-GPU batch. |
| kd (for quantization distillation configuration) | gradient_accumulation_steps | 4 | Number of gradient accumulation steps |
| kd (for quantization distillation configuration) | weight_decay | 0.0 | Weight decay coefficient. |
| kd (for quantization distillation configuration) | warmup_steps | 10 | Warmup steps |
| kd (for quantization distillation configuration) | num_epochs | 3 | Number of training iterations. |
| kd (for quantization distillation configuration) | learning_rate | 1e-4 | Learning rate. |
| kd (for quantization distillation configuration) | weight_lr | 1e-5 | Weight learning rate, which takes effect in blockwise mode. |
| kd (for quantization distillation configuration) | norm_lr | 1e-5 | Weight learning rate, which takes effect in blockwise mode. |
| kd (for quantization distillation configuration) | eval_step | 1 | One evaluation per training step. |
| kd (for quantization distillation configuration) | logging_step | 50 | Logging steps. |
| kd (for quantization distillation configuration) | lr_scheduler_type | cosine | Learning rate adjustment strategy. |
| kd (for quantization distillation configuration) | trainable_keys | - | Trainable parameters. - **quant_alpha**: trainable parameters of the quantization layer. - **norm**: trainable parameters of the **layer_norm** layer. |
| kd (for quantization distillation configuration) | no_split_module_classes | - | Granularity of multi-GPU sharding. - Qwen2DecoderLayer - GlmDecoderLayer - LlamaDecoderLayer - HunYuanDecoderLayer |
| dataset | train_files | - | Training or calibration data file, which must be in list format. Each item is in the format of JSON data file path:sampling ratio, for example, "/abs/path/dataset.json:1.0". |
| dataset | ptq_samples | 1024 | Number of optimization samples in blockwise and PTQ modes. By default, all samples in the dataset are used. |
| dataset | extra_training_config | fp16 | Training data type. Only the FP16 type is supported. |
| dataset | cutoff_len | 128 | Activation quantization sample sequence length. |
| dataset | num_samples | 256 | Number of activation quantization calibration samples. |

#### Example of the data sample format:

```
{
    "text": " prompt1 , ..."
},
{
    "text": " prompt2 , ..."
},
...
```

#### Performing Staged Quantization

Perform the following steps to execute three-stage quantization. This process involves the execution of the **run.sh** file (**stagex** is an input parameter). For details, please refer to [run.sh Example](#runsh-example).

1. Perform weight quantization.
  1. Generate a quantization configuration file.
    ```
    bash run.sh stage1
    ```
    Output: [dopt_config.json](#quantization-configuration-file-dopt_configjson). Modify the quantization configuration as follows:
    ```
    Quant_INT8-4_ECO       Policy at the decode layer
    Quant_INT8-4_ECO       Policy at the lm_head layer
    Quant_Embed_MinMax     Strategy for the embedding layer.
    ```
  2. Manually modify the quantization strategy configuration in the **dopt_config.json** file, and then execute this command again to perform weight quantization.
    ```
    bash run.sh stage1
    ```
    Output: trained_quant_weight.pth, which is obtained through dynamic quantization and can be used for quantization inference and quantization export.
2. Perform activation quantization.
  This is required only for static quantization.
  ```
  bash run.sh stage2
  ```
  Output: trained.pth file, which can be used for quantization simulation inference and quantization IR export.

#### run.sh Example

```
#!/bin/bash
set -e
qlibs='path/to/dopt_pytorch_py3'
export WANDB_DISABLED=true
export HF_DATASETS_OFFLINE=0
export PYTHONPATH=${qlibs}:$PYTHONPATH
# Set the mode to CUDA or NPU.
# CUDA mode.
export DEVICE=cuda
export CUDA_VISIBLE_DEVICES=0
# NPU mode
# export DEVICE=npu
# export ASCEND_RT_VISIBLE_DEVICES=0
ROOT=.
testcase='output_dir'
RUN_FILE=${qlibs}/dopt/dopt_lm/opt_main.py
output_dir=${ROOT}/${testcase}/train_output
mkdir -p ${output_dir}
cp ${ROOT}/config.yaml $output_dir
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

#### Quantization Configuration File dopt_config.json

You can define the following plugin-based LLM quantization specifications:

- Bit width (bit) and group size (group_size) of layer-wise weight quantization.
- Select static activation quantization layer by layer.
- Quantization policy: Use **Quant_INT8-4_ECO** for the decoder and lm_head layers, and **Quant_Embed_MinMax** for the embedding layer.

Example 1: dynamic 8-4 quantization

```
{
    "layer_strategy": {
        "model.layers.0.self_attn.q_proj": {
            "type": "<class 'torch.nn.modules.linear.Linear'>",
            "quant_strategy": "Quant_INT8-4_ECO"
        }
    }
}
```

Example 2: Change activation to static quantization. The recommended bit width for static quantization is 16.

```
{
    "layer_strategy": {
        "model.layers.0.self_attn.q_proj": {
            "type": "<class 'torch.nn.modules.linear.Linear'>",
            "quant_strategy": "Quant_INT8-4_ECO",
            "input": {
                "bit": 16,
                "input_algo": "ema_min_max"
            }
        }
    }
}
```

Example 3: Adjust the weight bit width and group size. The lower the bit width, the greater the challenge. Preferentially deploy the default 4-bit mode.

```
{
    "layer_strategy": {
        "model.layers.0.self_attn.q_proj": {
            "type": "<class 'torch.nn.modules.linear.Linear'>",
            "quant_strategy": "Quant_INT8-4_ECO",
            "weight": {
                "bit": 4,
                "group_size": 128
            }
        }
    }
}
```

#### Quantization Simulation

After quantization is complete, you can perform quantization simulation inference to compare the output results of the quantized model with those of the original floating-point model to evaluate whether the accuracy of the quantized model meets the requirements. For details about the quantization simulation inference project, see [Qwen2 Model Quantization Simulation Inference Demo](#qwen2-model-quantization-simulation-inference-demo).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/GcjjZymjSTamlxHgg_xEjg/en-us_image_0000002800110688.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FC60EABB92082C10CE7571523EAE793C54FB90F876C6392B0EB46A89C65720A)

#### Plugin Method

After the floating-point model is loaded and initialized, use the following API to quantize the floating-point model. The model inference logic remains unchanged. For details, see [Qwen2 Model Quantization Simulation Inference Demo](#qwen2-model-quantization-simulation-inference-demo).

```
import sys
sys.path.append("lightweighting tool chain directory")
def get_quanted_model(base_model, dopt_config, quanted_ckpt):
    from dopt_lm.do_opt import(
        optimize_model,
        set_quant_state,
        set_calibrate_state,
    )
    model = optimize_model(base_model, dopt_config)
    model.load_state_dict(torch.load(quanted_ckpt, map_location=torch.device('cpu')), strict=True)
    set_quant_state(model, weight_state=True, input_state=True)
    set_calibrate_state(model, False)
    model.eval()
    return model
```

- **base_model**: your floating-point model (loaded using the **AutoModelForCausalLM** class in the **transformers** library).
- **dopt_config**: quantization configuration file.
- **quanted_ckpt**: quantized **.pth** file. For static quantization, use **trained.pth**. For dynamic quantization, use **trained_quant_weight.pth**.

#### Qwen2 Model Quantization Simulation Inference Demo

```
import os
import sys
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
sys.path.append('lightweighting tool chain directory')
os.environ["CUDA_VISIBLE_DEVICES"] = "0"
def get_quanted_model(base_model, dopt_config, quanted_ckpt):
    """
    Core functions for loading quantized models
    :param base_model: original HF model object
    :param dopt_config: path of the quantization configuration file (dopt_config.json)
    :param quanted_ckpt: quantization weight path
    :return: quantized model
    """
    from dopt_lm.do_opt import(
        optimize_model,
        set_quant_state,
        set_calibrate_state,
    )
    # Optimize model quantization (by applying the 4-bit quantization strategy based on the configuration file).
    model = optimize_model(base_model, dopt_config)
    # Load the quantization weight (force the CPU to load the quantization weight to avoid GPU memory conflicts).
    model.load_state_dict(torch.load(quanted_ckpt, map_location=torch.device('cpu')), strict=True)
    # Set the quantization status.
    set_quant_state(model, weight_state=True, input_state=True)  # Enable weight and activation quantization.
    set_calibrate_state(model, False)  #: Disable the calibration mode.
    model.eval()
    return model

def generate(prompt = "Give me a short introduction to large language model."):
    """
    Inference function of the quantized model
    :param prompt: input text (**prompt** used as an example)
    :return: response generated by the model
    """
    # Create a dedicated Qwen2 dialog template.
    messages = [
        {"role": "system", "content": "You are Qwen, created by Alibaba Cloud..."},
        {"role": "user", "content": prompt}
    ]
    # Apply the template and tokenize it.
    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )
    model_inputs = tokenizer([text], return_tensors="pt").to(model.device)
    # Execute the generation.
    generated_ids = model.generate(
        **model_inputs,
        max_new_tokens=512, # Set the maximum generation length.
    )
    # Post-processing: Remove the input part.
    generated_ids = [
        output_ids[len(input_ids):]
        for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
    ]
    return tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]
if __name__ == '__main__':
    # === 1. Load the original model. ===
    model_name = "path/to/model"  # Replace it with the actual model path.
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        torch_dtype=torch.float16,  # Half-precision loading.
        device_map="auto"           # Automatically allocate GPUs.
    )
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    # === 2. Load the quantized model. ===
    quant_res_root = 'dsr1_qwen7b_ptq'  # Quantization result directory.
    dopt_config = f"./{quant_res_root}/dopt_config.json"    # Configuration file generated in stage 1.
    quanted_ckpt = f"./{quant_res_root}/train_output/trained.pth" # Static quantization
    quanted_ckpt = f"./{quant_res_root}/train_output/trained_quant_weight.pth" # Dynamic quantization
    model = get_quanted_model(
        model,
        dopt_config,  # Ensure that quantization parameters have been correctly configured.
        quanted_ckpt   # Must match the current model architecture.
    )
    # === 3. Perform the inference test. ===
    prompt = "who are you?"
    response = generate(prompt)
    print ("Inference result of the quantized model:", response)
    """
    Example of the expected output:
    "Hi, I am Qwen, ..."
    """
```

#### Quantized IR export

After the quantization simulation verification, you can export the quantized model as an ONNX model (quantized IR) and extract the quantization parameter file. For details, see [Exporting a Quantized Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-quant-model-export).

Input products in the base model export scenario:

- Quantization strategy file: dopt_config.json (product of stage 1, with the quantization strategy configured)
- Quantization weight: **trained_quant_weight.pth** for dynamic quantization and **trained.pth** for static quantization.
