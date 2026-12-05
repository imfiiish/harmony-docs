---
title: "Transformer Plugin-based Quantization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-plug-in-quantification
fileName: cannkit-plug-in-quantification
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Optimization > Lightweight Model > Transformer Quantization"
updated: "2026-12-02 11:46:46"
---
# Transformer Plugin-based Quantization

#### Overview

Theoretically, plugin-based quantization does not distinguish model types. However, it is recommended for vision transformers. LLM models can also be used, but only the Quant_INT8-4_ECO policy is supported.

#### Overall Process

There are two quantization parameter optimization strategies: post-training quantization (PTQ) and quantization aware training (QAT). PTQ completes quantization calibration using the inference project, while QAT requires integration with the training project.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4/v3/l8ejcDpQTZSJ4jLp8WHWKw/en-us_image_0000002828550581.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=59AE9F15A04A979E08DD3C11C45988C7A064236A7C84F80F74D071D4BE53CAB4)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/bf2DZOQmTnqbvpO9b5snuw/en-us_image_0000002828670513.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF7AFB8042CA22373C680765B4147984BA07ECA2B4348096A24574DA83BDD29A)

#### API Usage Description

```
import os
import sys
sys.path.append('path/to/dopt_pytorch_py3')
####  Import from API.
from dopt_lm.do_opt import (
    generate_config_file,   ## Generate a quantization configuration file.
    optimize_model,         ## Convert the floating-point nn.module into the nn.module with quantization operators inserted using the configured quantization configuration file.
    set_quant_state,        ## Enable quantization inference separately for activations and weights.
    set_calibrate_state,    ## Set the updatable states of quantization parameters.
    generate_quant_params,  ## Export quantization parameters.
)
#### Insert quantization operators. A quantization configuration file is generated when this API is called for the first time. Once the file is configured, execute PTQ or QAT.
def get_quant_model(model, dopt_config):
    ## **model**: nn.module instance object, which is of the floating-point type.
    ## **dopt_config**: quantization configuration file path. The value is **path/to/config.json**.
    if not os.path.exists(dopt_config):
        generate_config_file(model, dopt_config)
        exit()
    model = optimize_model(model, dopt_config)
    return model
```

**Quantization configuration file example:**

**group_size** can be configured only when **weight_algo** contains "group". Otherwise, do not configure it. The value of **group_size** must be exactly divisible by the number of input channels of the layer. Otherwise, an error is reported during quantization structure construction.

```
{
    "layer_strategy": {
        "node_name": {
            "type": "<class 'torch.nn.modules.linear.Linear'>",
            "quant_strategy": "need to set",
            "weight": {
                "bit": 4,
                "group_size": 128,
                "weight_algo": "group_min_max"
            },
            "input": {
                "bit": 8,
                "input_algo": "min_max",
                "unsigned_quant": true
            }
        }
    }
}
```

**Configuration description:**

Each strategy (specified by **quant_strategy**) has its own default settings. Configure the strategies one by one. Table 1 describes the parameters.

**Table 1** Configuration parameter description

| Parameter | Configuration Description | Option | Option Description |
| --- | --- | --- | --- |
| quant_strategy | N/A | Quant_aigc_ptq Quant_aigc_qat Quant_INT8-4_ECO | PTQ policy, U8S8. The quantizer is a **minmax**. QAT policy, U8S8. The quantizer is **omni_minmax**. QAT policy, dynamic 8-4, with the quantizer being **grouplinear**. |
| weight | bit | 4, 8 | Weight quantization bit width. |
| weight | group_size | 128 , 256 | With a weight bit of 4, the model is considered low-bit quantization. In this case, set this key-value pair only when grouplinear quantization is used. The value of **group_size** must be exactly divisible by the number of input channels at the layer. If the number of input channels at the layer is less than the value of **group_size**, select a smaller value that is exactly divisible. |
| weight | weight_algo | min_max group_min_max omni_min_max omni_group_min_max | Per-channel quantization using the PTQ quantizer. Per-group quantization using the PTQ quantizer. Per-channel quantization using the QAT quantizer. Per-group quantization using the QAT quantizer. |
| input | bit | 8, 16 | Activation quantization bit width. |
| input | input_algo | ema_min_max omni_min_max dyn_s8 | Per-tensor PTQ quantization. Per-tensor QAT quantization. Dynamic activation quantization (recommended policy) |
| input | unsigned_quant | True False | Asymmetric quantization. Symmetric quantization: |

When **weight_algo** is set to **group_min_max** or **omni_group_min_max**, the weight quantizer supports only the Linear layer. For 4D weight operators such as **Conv2d**, set **weight_algo** to **min_max** or **omni_min_max**, or set **quant_strategy** of the layer to **float**. Otherwise, an error will be reported during quantization structure construction or forward inference.

#### PTQ for Quantization Parameter Optimization

In the generated **quant_config**, the float strategy is used for each layer. Change the strategy to **Quant_aigc_ptq**. See the preceding table for advanced parameter settings.

Use the inference project and select a proper amount of data to perform forward inference on the model returned by the **get_quant_model** API. This process optimizes the model's quantization. The sample code is provided below:

```
## A configuration file is generated upon the first call. You need to manually configure the quantization strategy in the file.
model = get_quant_model(model, quant_config)
model.eval()
## Enable the quantizer.
set_quant_state(model, weight_state=True, input_state=True)
## Enable the quantization parameter calibration status.
set_calibrate_state(model, True)
## Use real inference data to perform quantization calibration.
for data in datasets:
    model(data)
set_calibrate_state(model, False)
torch.save(model.state_dict(), 'pth_save_path')
```

#### QAT for Quantization Parameter Optimization

In the generated **quant_config**, the float strategy is used for each layer. Change the strategy to **Quant_aigc_qat**. See the preceding table for advanced parameter settings.

Use the training project to train the model with quantization operators.

```
model = get_quant_model(model, quant_config)
model.train()
set_quant_state(model, weight_state=True, input_state=True)
set_calibrate_state(model, True)
"""
do training
"""
set_calibrate_state(model, False)
torch.save(model.state_dict(), 'pth_save_path')
```

#### Quantization Parameter Extraction and Export

After quantization calibration or quantization aware training is complete, extract quantization parameters and export the model to ONNX based on the quantization configuration file and the saved quantization weight .pth file. For details, see [Exporting a Quantized Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-quant-model-export).
