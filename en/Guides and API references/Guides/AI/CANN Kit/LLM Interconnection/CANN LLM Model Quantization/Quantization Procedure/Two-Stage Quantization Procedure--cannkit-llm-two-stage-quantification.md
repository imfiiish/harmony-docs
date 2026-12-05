---
title: "Two-Stage Quantization Procedure"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-llm-two-stage-quantification
fileName: cannkit-llm-two-stage-quantification
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > LLM Interconnection > CANN LLM Model Quantization > Quantization Procedure"
updated: "2026-12-02 11:46:45"
---
# Two-Stage Quantization Procedure

The quantization tool uses the standard two-stage process: weight quantization and activation quantization. Activation tensors support static quantization with s16 and dynamic quantization with s8. Dynamic quantization can be performed after weight quantization, and is recommended. Static quantization requires both stages. Both stages must be run in a GPU (CUDA) or NPU environment. Single-device single-card deployment is supported.

Before running the quantization tool, set up the quantization project (configuring **config.yaml** and **run.sh**) by referring to [Environment Setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-llm-usage-environmental-preparation).

#### **Stage 1: Weight Quantization**

1. Run the **sh run.sh stage1** command to generate the **dopt_config.json** configuration file.
  - If you run the command for the first time, the message "generate plugin quang config please set quant strategy firstly" is displayed, indicating that the execution is successful. In this case, the project traverses all linear operators of the model, and the dopt_config.json file is generated in the quantization project.
2. Modify the value of **quant_strategy** in the **dopt_config.json** file based on the model layer type to configure the quantization strategy.
  - Strategy for the decoder layer: Quant_INT8-4_ECO
  - Strategy for the lm_head layer: Quant_INT8-4_ECO
  - Strategy for the embedding layer: Quant_Embed_MinMax
  **Recommended configuration example: (dopt_config.json)**.
  ```
  {
      "layer_strategy":{
          "model.embed_tokens": {
              "type": "<class 'torch.nn.modules.sparse.Embedding'>",
              "quant_strategy": "Quant_Embed_MinMax"
          },
          "model.layers.0.self_attn.q_proj": {
              "type": "<class 'torch.nn.modules.linear.Linear'>",
              "quant_strategy": "Quant_INT8-4_ECO"
          },
          "lm_head": {
              "type": "<class 'torch.nn.modules.linear.Linear'>",
              "quant_strategy": "Quant_INT8-4_ECO"
          }
      }
  }
  ```
3. Run the **sh run.sh stage1** command again to perform weight quantization.

- If the "weight quant done!!!" log is displayed, the **trained_quant_weight.pth** file is generated in the quantization project. This output indicates that dynamic quantization is complete.
- To change the activation mode to static quantization and adjust advanced configurations such as the weight quantization bit width (**bit**) and group size (**group_size**), add the corresponding fields layer by layer in the **dopt_config.json** file. For details about the configuration, see [Quantization Configuration File dopt_config.json](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-large-language-one-stop#quantization-configuration-file-dopt_configjson). It is recommended that the activation bit be set to 16 for static quantization.

#### **Stage 2: Activation Quantization**

This stage is required only for static quantization and is not required for dynamic quantization.

Run the **sh run.sh stage2** command. If the log contains "quant done!!!", the quantization file **trained.pth** is successfully generated.

- The dynamic quantization weight is stored in the trained_quant_weight.pth file, and the static quantization weight is stored in the trained.pth file. Both can be used for quantization simulation inference. For details about the quantization simulation method, see One-Stop Quantization of LLMs.

#### **Quantization Parameter Extraction and ONNX Model Export**

After the quantization is complete, you can extract quantization parameters and export the ONNX model (quantized IR) through the quantized model export process for OMC/OMG offline model compilation. For details, see [Exporting a Quantized Model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-quant-model-export).
