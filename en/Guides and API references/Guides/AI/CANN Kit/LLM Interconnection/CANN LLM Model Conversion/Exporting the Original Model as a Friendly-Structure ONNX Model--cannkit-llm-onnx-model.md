---
title: "Exporting the Original Model as a Friendly-Structure ONNX Model"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-llm-onnx-model
fileName: cannkit-llm-onnx-model
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > LLM Interconnection > CANN LLM Model Conversion"
updated: "2026-12-02 11:46:42"
---
# Exporting the Original Model as a Friendly-Structure ONNX Model

After model quantization and NPU affinity design are complete, you can convert the original model into a friendly-structure ONNX model to improve the subsequent CANN model conversion efficiency.

1. Go to the **/CANN_LLM_Engine_Model/npu_tuned_export** directory and edit the **model_info_target.yaml** file. In this file, enter the export file (**model_arch**) and the model file path.
  ```
  model_arch: qwen2 # Options: qwen2, qwen3, and zhipu.
  # Path of the original model file
  hf_model_path: you hf_model absolute path
  ```
  Set the **info_path** parameter in the **export_model_single** script to the path of the configured **model_info_target.yaml** file.
  ```
  # Enter the actual path of the **model_info_target.yaml** file in **info_path**.
      info_path = "model_info_target.yaml"
      if len(sys.argv) > 1: info_path = sys.argv[1]
      import yaml
      with open(info_path, "r") as f:
          config = yaml.load(f, Loader=yaml.FullLoader)
      print(config)
      if config.get("qlibs", None) is not None: import sys; sys.path.insert(0, config["qlibs"])
      for seq_len in config["seq_len"]:
          export_llama(
              export_config = config
          )
  ```
2. Run the **export_model_single** script (for example, **export_model_single_qwen2.py** for Qwen2).
  ```
  python export_model_single_qwen2.py
  ```
  After the execution is successful, the ONNX model file and PB weight file are generated in the **output_dir** path configured in the **model_info_target.yaml** file.
3. Combine the ONNX model with the [quantization parameter](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-llm-usage-environmental-preparation), and convert the model into one that can be deployed on a device.
