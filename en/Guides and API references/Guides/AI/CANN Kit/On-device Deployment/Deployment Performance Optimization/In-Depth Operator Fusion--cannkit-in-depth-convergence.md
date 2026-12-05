---
title: "In-Depth Operator Fusion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-in-depth-convergence
fileName: cannkit-in-depth-convergence
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > On-device Deployment > Deployment Performance Optimization"
updated: "2026-12-02 11:46:44"
---
# In-Depth Operator Fusion

In-depth fusion powered by hardware helps reduce DDR access and improve the energy efficiency ratio (EER) during model inference. When the shape is variable before model compilation (the only scenario supported currently), call [HMS_HiAIOptions_SetTuningStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_settuningstrategy) to set the model tuning strategy to **HIAI_TUNING_STRATEGY_ON_DEVICE_TUNING**.
