---
title: "NPU Maintenance, Debugging, and Tuning"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-debugging-and-optimization
fileName: cannkit-debugging-and-optimization
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > On-device Deployment > Deployment Performance Optimization"
updated: "2026-12-02 11:46:43"
---
# NPU Maintenance, Debugging, and Tuning

#### Overview

CANN Kit provides the capabilities of collecting AI model performance statistics and obtaining performance data. Currently, the [HiAI_OmType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_omtype) API allows you to quickly obtain profiling or dump data using an AI model and randomly constructed input files. You can analyze the performance data of models and single operators, and locate problems by comparing the output accuracy of model layers.

#### Introduction

**Profiling mode:**

- Supports obtaining the profiling performance data of both the entire network model and individual operators, facilitating their execution time analysis.
- Supports profiling performance data visualization.

**Dump mode:**

- Supports obtaining the layer-wise output of the model.

#### Usage Description

You can obtain the performance data by referring to [CANN Kit Codelab](https://developer.huawei.com/consumer/en/codelabsPortal/carddetails/tutorials_CANNKit-NPUProfiling). Currently, this feature is supported only on Huawei phones running HarmonyOS 6.0.0(20) or later. The corresponding developer suite which includes DevEco Studio and the SDK can be found in the [Release Notes](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-allversion).
