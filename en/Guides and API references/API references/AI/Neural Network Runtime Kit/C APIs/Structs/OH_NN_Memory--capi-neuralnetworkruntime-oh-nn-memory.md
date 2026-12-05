---
title: "OH_NN_Memory"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime-oh-nn-memory
fileName: capi-neuralnetworkruntime-oh-nn-memory
lang: en
section: "Guides and API references > API references > AI > Neural Network Runtime Kit > C APIs > Structs"
updated: "2026-12-02 11:53:37"
---
# OH_NN_Memory

```
typedef struct OH_NN_Memory {...} OH_NN_Memory
```

#### Overview

Defines the memory structure.

**Since**: 9

**Deprecated from**: 11

**Substitute**: [NN_Tensor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime-nn-tensor)

**Related module**: [NeuralNetworkRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime)

**Header file**: [neural_network_runtime_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| void * const data | Pointer to the shared memory. The shared memory is usually applied for by the underlying hardware driver. |
| const size_t length | Length of the shared memory, in bytes. |
