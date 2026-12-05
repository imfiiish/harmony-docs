---
title: "Quantization Effect Evaluation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-llm-quantization-effect-evaluation
fileName: cannkit-llm-quantization-effect-evaluation
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > LLM Interconnection > CANN LLM Model Quantization"
updated: "2026-12-02 11:46:43"
---
# Quantization Effect Evaluation

To evaluate the effect of the quantized model, you can insert quantization operators into the floating-point model for inference by using the plug-in method. Then, compare the output results of the quantized model with those of the original floating-point model to evaluate whether the precision of the quantized model meets the requirements. The model inference framework and input remain unchanged.

**Plug-in method:**

The following is an example of inserting quantization operators into the floating-point model during inference to convert floating-point model to the quantized model:

```
import sys
import torch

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

The parameters are defined as follows:

- **base_model**: your floating-point model (loaded using the **AutoModelForCausalLM** class in the **transformers** library).
- **dopt_config**: quantization configuration file.
- **quanted_ckpt**: quantized **.pth** file. For static quantization, use **trained.pth**. For dynamic quantization, use **trained_quant_weight.pth**.

**Complete inference example using the plug-in method:**

The following provides a complete example of Qwen2 quantization inference for your reference. In this example, the plug-in method is added to verify the quantization effect. The quantization toolkit and quantization file are used as the input for simulation inference. If the inference result is normal, the quantization is successful.

```
import os
import sys
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

sys.path.append('lightweighting tool chain directory')
os.environ["CUDA_VISIBLE_DEVICES"] = "0"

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

def generate(prompt = "Give me a short introduction to large language model."):
    messages = [
        {"role": "system", "content": "You are Qwen, created by Alibaba Cloud..."},
        {"role": "user", "content": prompt}
    ]
    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )
    model_inputs = tokenizer([text], return_tensors="pt").to(model.device)
    generated_ids = model.generate(
        **model_inputs,
        max_new_tokens=512,
    )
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
        torch_dtype=torch.float16,
        device_map="auto"
    )
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    # === 2. Load the quantized model. ===
    quant_res_root = 'you_output_path'  # Quantization result directory.
    dopt_config = f"./{quant_res_root}/dopt_config.json"  # Configuration file generated in stage 1.
    quanted_ckpt = f"./{quant_res_root}/train_output/trained.pth" # Static quantization
    quanted_ckpt = f"./{quant_res_root}/train_output/trained_quant_weight.pth" # Dynamic quantization
    model = get_quanted_model(
        model,
        dopt_config,
        quanted_ckpt
    )
    # === 3. Perform the inference test. ===
    prompt = "who are you?"
    response = generate(prompt)
    print ("Inference result of the quantized model:", response)
```
