---
title: "NeuralNetworkRuntime"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime
fileName: capi-neuralnetworkruntime
lang: en
section: "Guides and API references > API references > AI > Neural Network Runtime Kit > C APIs > Modules"
updated: "2026-12-02 11:53:37"
---
# NeuralNetworkRuntime

#### Overview

Provides APIs for accelerating the Neural Network Runtime (NNRt) model inference.

**Since**: 9

#### Files

| Name | Description |
| --- | --- |
| [neural_network_core.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h) | Defines APIs for the Neural Network Core module. The AI inference framework uses the native interfaces provided by Neural Network Core to build models and perform inference and computing on acceleration hardware. Some API definitions have been moved from **neural_network_runtime.h** to this file for unified presentation. These APIs are supported since API version 11 and can be used in all later versions. Currently, the APIs of Neural Network Core do not support multi-thread calling. |
| [neural_network_runtime.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-h) | Defines APIs for Neural Network Runtime. The AI inference framework uses the native APIs provided by the Neural Network Runtime to construct and build models. Currently, the APIs of Neural Network Runtime do not support multi-thread calling. |
| [neural_network_runtime_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-type-h) | Defines the structs and enums for NNRt. |
