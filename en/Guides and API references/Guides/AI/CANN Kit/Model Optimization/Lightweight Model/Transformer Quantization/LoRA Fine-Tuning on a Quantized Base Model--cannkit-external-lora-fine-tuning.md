---
title: "LoRA Fine-Tuning on a Quantized Base Model"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-external-lora-fine-tuning
fileName: cannkit-external-lora-fine-tuning
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Optimization > Lightweight Model > Transformer Quantization"
updated: "2026-12-02 11:46:47"
---
# LoRA Fine-Tuning on a Quantized Base Model

#### Overview

After a Transformer base model is quantized, a LoRA branch can be attached to the quantized base model for scenario-specific training. This quantized base model + floating-point LoRA structure enables quantization loss recovery and continued training for downstream tasks.

Fine-tuning consists of two stages:

- Training stage: Converts the quantized base model weights into fake-quantized weights (fakequant.pth) and replace the floating-point base model weights. Then, inject the Parameter Efficient Fine Tuning (PEFT) floating-point LoRA adapter to complete the training. In this case, the model structure is a common floating-point network, which is the same as that of regular LoRA fine-tuning. The training framework does not need to be aware of the quantization structure.
- Adaptation phase: Adapt the LoRA adapter weights generated during training back to the quantized base model structure. Perform min-max quantization on the lora_A weights, and retain the floating-point format for lora_B. Generate the quantized weight file **lora_calibrated.pth**, which will be used for exporting quantization parameters and the ONNX model. For details, see [Exporting a Quantized Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-quant-model-export).

Fine-tuning preparations:

1. Floating-point model: loaded using the Hugging Face open-source framework.
2. Quantization strategy file: **dopt_config.json** for base model quantization. The LoRA configuration block is automatically generated during the adaptation phase.
3. Quantized base model weight: **trained_quant_weight.pth** (dynamic quantization) or **trained.pth** (static quantization) saved during base model quantization.
4. Fine-tuning framework: Transformers Trainer + PEFT library, or user-defined training architecture.

Fine-tuning steps:

1. Exporting fake-quantized weights: Convert the quantized base model weights into fake-quantized weights **fakequant.pth**.
2. Fine-tuning the model: Load the fake-quantized weights, inject the PEFT LoRA adapter for training, and save the adapter weights and configuration.
3. Generating the LoRA quantization strategy file: Generate the **dopt_config_lora.json** file that contains the LoRA configuration block based on the quantization strategy file of the base model and the adapter configuration.
4. Adapting the LoRA weights: Adapt the adapter weights back to the quantized base model structure to generate **lora_calibrated.pth**.
5. Exporting quantization parameters and the ONNX model: Export based on **dopt_config_lora.json** and **lora_calibrated.pth**. For details, see [Exporting a Quantized Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-quant-model-export).

#### Exporting the Fake Quantization Weight

The fake quantization weight (**fakequant.pth**) is a product of directly writing the quantization result of the quantization base model into the floating-point weight. After loading the floating-point base model, implanting the quantization structure, and loading the quantization base model weight, the fake quantization output of each layer's weight quantizer (**weight_quantizer**) is written back to the **weight.data** file of the module. Then, all quant_op-related keys in **state_dict** are removed and the result is saved. The **fakequant.pth** file has the same **state_dict** key as the floating-point base model. During training, the floating-point weights of the base model can be directly replaced, and the model retains the common floating-point network structure.

Example:

```
import sys
import torch
from transformers import AutoModelForCausalLM
sys.path.append('lightweighting tool chain directory')
from dopt_lm.do_opt import (
    optimize_model,
    set_quant_state,
    set_calibrate_state,
)

MODEL_NAME = 'your model path'              ### Path of the floating-point base model
DOPT_CONFIG = 'dopt_config.json'           ### Base model quantization strategy file
QUANT_WEIGHT = 'trained_quant_weight.pth'  ### Base model quantization weight
OUTPUT_PTH = 'fakequant.pth'               ### Output path of the fake-quantized weight

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME, trust_remote_code=True, torch_dtype=torch.bfloat16, device_map='auto'
)
### Implant the quantization structure and load the quantization base model weight.
model = optimize_model(model, DOPT_CONFIG)
model.load_state_dict(torch.load(QUANT_WEIGHT, map_location='cpu'), strict=False)
set_quant_state(model, weight_state=True, input_state=True)
set_calibrate_state(model, False)
### Write the fake quantization result of **weight_quantizer** back to **weight.data**.
with torch.no_grad():
    for name, m in model.named_modules():
        quant_op = getattr(m, 'quant_op', None)
        if quant_op is None or quant_op.weight_quantizer is None:
            continue
        m.weight.data.copy_(quant_op.weight_quantizer(m.weight.data))
### Remove all quant_op-related keys from **state_dict** and save the result.
ckpt = model.state_dict()
for key in list(ckpt.keys()):
    if 'quant_op' in key:
        ckpt.pop(key)
torch.save(ckpt, OUTPUT_PTH)
```

#### Fine-Tuning the Model

After loading the fake-quantized weights in the training stage, inject the LoRA adapter according to the standard PEFT LoRA process. Only LoRA parameters can be learned, and all base model weights are frozen. You can also design the training architecture as required. The following example uses a JSONL text dataset (the text field is used as the training corpus):

```
import json
import torch
from dataclasses import dataclass
from typing import Dict, List
from datasets import Dataset
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    Trainer,
    TrainingArguments,
)
from peft import LoraConfig, get_peft_model, TaskType

MODEL_NAME = 'your model path'   ### Path of the floating-point base model
FAKEQUANT_PTH = 'fakequant.pth'  ### Fake-quantized weight
OUTPUT_DIR = './lora_finetuned'
MAX_SEQ_LENGTH = 2048

### 1. Load the word segmentation model and floating-point base model.
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, trust_remote_code=True)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME, trust_remote_code=True, torch_dtype=torch.bfloat16
)
### 2. Load the fake-quantized weight to replace the floating-point weight. (The structure of **fakequant.pth** is the same as that of **state_dict** of the floating-point base model.)
model.load_state_dict(torch.load(FAKEQUANT_PTH, map_location='cpu'), strict=True)
### 3. Inject the PEFT LoRA adapter.
lora_config = LoraConfig(
    task_type=TaskType.CAUSAL_LM,
    r=32,              ### LoRA rank, which affects the model's expression capability.
    lora_alpha=64,     ### LoRA scaling factor
    lora_dropout=0.0,  ### Dropout ratio of LoRA
    target_modules=['q_proj', 'k_proj', 'v_proj', 'o_proj', 'gate_proj', 'up_proj', 'down_proj'],  ### Mount the module of the LoRA branch.
    bias='none',
)
model = get_peft_model(model, lora_config)
model.print_trainable_parameters()
### 4. Prepare the dataset. (The number of training samples and the length of a single truncated sequence can be configured based on the task scenario.)
texts = []
with open('train_data.jsonl') as f:
    for line in f:
        line = line.strip()
        if line:
            texts.append(json.loads(line)['text'])

def tokenize_fn(examples):
    tokenized = tokenizer(examples['text'], truncation=True, max_length=MAX_SEQ_LENGTH)
    tokenized['labels'] = [list(ids) for ids in tokenized['input_ids']]
    return tokenized

train_dataset = Dataset.from_dict({'text': texts}).map(
    tokenize_fn, batched=True, remove_columns=['text']
)

@dataclass
class DataCollatorForCausalLM:
    ### Pad to the maximum length in the batch, and fill labels with -100 to ignore them in loss calculation.
    pad_token_id: int

    def __call__(self, features: List[Dict]):
        max_len = max(len(f['input_ids']) for f in features)
        input_ids, labels, attention_mask = [], [], []
        for f in features:
            pad_len = max_len - len(f['input_ids'])
            input_ids.append(f['input_ids'] + [self.pad_token_id] * pad_len)
            labels.append(f['labels'] + [-100] * pad_len)
            attention_mask.append([1] * len(f['input_ids']) + [0] * pad_len)
        return {
            'input_ids': torch.tensor(input_ids, dtype=torch.long),
            'labels': torch.tensor(labels, dtype=torch.long),
            'attention_mask': torch.tensor(attention_mask, dtype=torch.long),
        }

data_collator = DataCollatorForCausalLM(pad_token_id=tokenizer.pad_token_id)
### 5. Train parameters and the trainer.
training_args = TrainingArguments(
    output_dir=OUTPUT_DIR,
    per_device_train_batch_size=4,
    gradient_accumulation_steps=4,  ### Simulate a larger batch size (4 x 4 = 16).
    learning_rate=2e-4,             ### LoRA generally uses a higher learning rate.
    num_train_epochs=3,
    lr_scheduler_type='cosine',
    warmup_ratio=0.1,
    weight_decay=0.01,
    fp16=True,
    logging_steps=50,
    save_strategy='epoch',
    save_total_limit=2,
    seed=1234,
    remove_unused_columns=False,
    report_to=[],
)
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    data_collator=data_collator,
)
### 6. Start training and save the LoRA adapter and word segmentation model.
trainer.train()
model.save_pretrained(OUTPUT_DIR)
tokenizer.save_pretrained(OUTPUT_DIR)
```

Training products and suggestions:

- After the training is complete, the **adapter_model.safetensors** (LoRA weight) and **adapter_config.json** (LoRA configuration, including **target_modules** and **rank**) files are generated in **OUTPUT_DIR**. Subsequent adaptation steps depend on these two files.
- For fine-tuning foundation models with 7B parameters or more, it is recommended to enable gradient_checkpointing and set **per_device_train_batch_size** to **2**. When encountering out-of-memory (OOM) errors, prioritize enabling gradient_checkpointing, reducing **per_device_train_batch_size** while proportionally increasing **gradient_accumulation_steps** to maintain the equivalent batch size, or switch to an idle GPU.

#### Generating a LoRA Quantization Strategy File

In the adaptation stage, you need to add a LoRA configuration block for the Linear layer entries that match the target LoRA module in the base model quantization strategy file. Generation rule: Traverse **layer_strategy** in **dopt_config.json**. Add or overwrite the lora block of a Linear entry if the module name suffix matches **target_modules** in **adapter_config.json**. Remove the lora block (if any) from any Linear entry that is not matched. Retain other entries such as Embedding. The rank in the lora block is the same as the value of **r** in **adapter_config.json**.

```
{
    "layer_strategy": {
        "model.layers.0.self_attn.q_proj": {
            "type": "<class 'torch.nn.modules.linear.Linear'>",
            "quant_strategy": "XXX",  ### Quantization strategy of the base model.
            ### Attach the LoRA branch by adding the following configuration.
            "lora": {
                "rank": 32,  ### LoRA rank size, which must be the same as the value of r in the adapter configuration.
                "quant_strategy": "Quant_INT16-8",  ### Quantization strategy of the LoRA branch.
                "float_b": true  ### lora_B remains in floating-point format.
            }
        }
    }
}
```

- rank: LoRA rank size, which must be the same as the value of **r** in the **adapter_config.json** file used during fine-tuning.
- quant_strategy: quantization strategy of the LoRA branch. You are advised to use Quant_INT16-8 (16-bit quantization for data and 8-bit quantization for weights).
- float_b: float-b switch of LoRA. If this parameter is set to **true**, quantization slots are created only for the lora_A weight, and quantization slots are not created for lora_B, which remains in floating-point format. Currently, this field supports only **true** and does not support **false**.

Generation example (you can also manually edit the strategy file based on the preceding rules):

```
import json

INPUT_DOPT_CONFIG = 'dopt_config.json'   ### Base model quantization strategy file
ADAPTER_CONFIG = 'adapter_config.json'   ### Adapter configuration generated during fine-tuning training
OUTPUT_DOPT_CONFIG = 'dopt_config_lora.json'

with open(INPUT_DOPT_CONFIG) as f:
    layer_strategy = json.load(f).get('layer_strategy', {})
with open(ADAPTER_CONFIG) as f:
    adapter_cfg = json.load(f)
target_modules = set(adapter_cfg.get('target_modules', []))
lora_rank = adapter_cfg.get('r', 32)
### Add or overwrite the LoRA block for a Linear entry whose module name suffix matches target_modules. Remove the LoRA block for a entry that does not match target_modules. Keep other entries unchanged.
for name, entry in layer_strategy.items():
    if not isinstance(entry, dict) or 'Linear' not in entry.get('type', ''):
        continue
    if name.rsplit('.', 1)[-1] in target_modules:
        entry['lora'] = {
            'rank': lora_rank,
            'quant_strategy': 'Quant_INT16-8',
            'float_b': True,
        }
    elif 'lora' in entry:
        del entry['lora']
with open(OUTPUT_DOPT_CONFIG, 'w') as f:
    json.dump({'layer_strategy': layer_strategy}, f, indent=4)
```

#### Adapting the LoRA Weight

In the adaptation stage, the PEFT adapter weight is adapted back to the quantized base model structure. The procedure is as follows:

1. Load the floating-point base model and use the **optimize_model** API to implant the quantization structure (including the LoRA block) based on **dopt_config_lora.json**.
2. Load the quantized weights of the base model (strict=False, skipping LoRA-related keys).
3. Read the adapter weights and complete key mapping: Map **base_model.model.&lt;module&gt;.lora_A.weight** of the PEFT to **&lt;module&gt;.lora.lora_A.weight** of the dopt, and map **base_model.model.&lt;module&gt;.lora_B.weight** to **&lt;module&gt;.lora.lora_B.weight** of the dopt. The LoRA structure of the dopt does not have the alpha scaling factor. Lora_B needs to be multiplied by **lora_alpha/rank** to bake the scaling coefficient into the weight.
4. Lora weight float-b processing: The base model remains in the quantized state. The adapter weight is used to calibrate and collect **weight_quantizer** of lora_A (the scale is automatically calculated based on minmax, and data calibration is not required), and the fake-quantized result is written back to the lora_A weight. Quantization is disabled for Lora_B which remains in the floating point state.
5. After calling model.eval() to complete an inference validation, save **state_dict** as **lora_calibrated.pth**.

Example:

```
import sys
import json
import torch
from transformers import AutoModelForCausalLM
from safetensors.torch import safe_open
sys.path.append('lightweighting tool chain directory')
from dopt_lm.do_opt import (
    optimize_model,
    set_quant_state,
    set_calibrate_state,
)

MODEL_NAME = 'your model path'
DOPT_CONFIG_LORA = 'dopt_config_lora.json'     ### Quantization strategy file containing the LoRA block
QUANT_WEIGHT = 'trained_quant_weight.pth'       ### Base model quantization weight
ADAPTER_WEIGHTS = 'adapter_model.safetensors'   ### LoRA weight
ADAPTER_CONFIG = 'adapter_config.json'          ### LoRA configuration
OUTPUT_PTH = 'lora_calibrated.pth'

### 1. Load the floating-point base model and implant the quantization structure (including the LoRA block, with the LoRA weight randomly initialized).
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME, trust_remote_code=True, torch_dtype=torch.bfloat16
)
model = optimize_model(model, DOPT_CONFIG_LORA)
### 2. Load the quantized weights of the base model and skip LoRA-related keys.
quant_sd = torch.load(QUANT_WEIGHT, map_location='cpu')
quant_sd = {k: v for k, v in quant_sd.items() if 'lora.lora' not in k}
model.load_state_dict(quant_sd, strict=False)
### 3. Read the adapter weights and complete key mapping. Perform alpha/rank scaling for Lora_B fusion.
with open(ADAPTER_CONFIG) as f:
    adapter_cfg = json.load(f)
lora_rank = adapter_cfg.get('r', 32)
lora_alpha = adapter_cfg.get('lora_alpha', lora_rank * 2)
scaling = lora_alpha / lora_rank
model_state = model.state_dict()
with safe_open(ADAPTER_WEIGHTS, framework='pt') as f:
    for key in f.keys():
        tensor = f.get_tensor(key)
        if key.startswith('base_model.model.'):
            key = key[len('base_model.model.'):]
        if key.endswith('.lora_A.weight'):
            dopt_key = key.replace('.lora_A.weight', '.lora.lora_A.weight')
        elif key.endswith('.lora_B.weight'):
            dopt_key = key.replace('.lora_B.weight', '.lora.lora_B.weight')
            tensor = tensor * scaling  ### The LoRA structure of dopt does not have alpha. The scaling coefficient is baked into Lora_B.
        else:
            continue
        if dopt_key not in model_state:
            continue
        with torch.no_grad():
            model_state[dopt_key].copy_(tensor.to(model_state[dopt_key].dtype))
### 4. Float-b processing of the LoRA weight: The base model remains in the quantized state, the LoRA_A weight is quantized using min-max, and the LoRA_B weight remains in the floating-point format.
set_quant_state(model, weight_state=True, input_state=True)
set_calibrate_state(model, False)
for name, m in model.named_modules():
    if not (hasattr(m, 'lora_A') and hasattr(m, 'lora_B')):
        continue
    wq = getattr(getattr(m.lora_A, 'quant_op', None), 'weight_quantizer', None)
    if wq is None:
        continue
    with torch.no_grad():
        ### Use the adapter weight for calibration collection. The minmax automatically calculates the scale, and data calibration is not required.
        wq.set_calibrate_state(True)
        w_fake = wq(m.lora_A.weight.data)
        wq.set_calibrate_state(False)
        ### Write the fake-quantization result back to the Lora_A weight to ensure that Lora_A is the quantized weight during export.
        m.lora_A.weight.data.copy_(w_fake)
    ### Disable quantization for Lora_B and retain the floating-point format.
    q_b = getattr(m.lora_B, 'quant_op', None)
    if q_b is not None:
        q_b.set_quant_state(False, False)
### 5. Save the quantized weights after inference verification.
model.eval()
torch.save(model.state_dict(), OUTPUT_PTH)
```

After the lora structure is injected into **optimize_model**, the scale of the Lora_A quantization slot is a placeholder value. In this case, float-b calibration must be performed to collect data. Otherwise, Lora_A quantization is equivalent to zeroing out the lora path.

The activation quantization of Lora_A is dynamic, and no parameter needs to be collected.

**lora_calibrated.pth** is a complete quantization weight snapshot, including the base model quantization weight, Lora_A/Lora_B weight (Lora_B has been fused with scaling), and Lora_A quantization parameters. It can be directly used for [Exporting a Quantized Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-quant-model-export).

#### Model Export

After the adaptation is complete, **lora_calibrated.pth** and **dopt_config_lora.json** are the exported files. For details about the complete process of extracting quantization parameter files and exporting the model to ONNX, see [Exporting a Quantized Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-quant-model-export).

- Both the quantization base model and the external LoRA weight can be exported to ONNX. The process of exporting the ONNX model in the LoRA scenario is the same as that of exporting the quantization base model. For details, see [Exporting a Quantized Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-quant-model-export).
- The quantization parameter file is extracted based on **lora_calibrated.pth** and **dopt_config_lora.json** and is used for offline model compilation.
