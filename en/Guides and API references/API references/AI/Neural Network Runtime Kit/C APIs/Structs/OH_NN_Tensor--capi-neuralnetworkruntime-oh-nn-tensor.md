---
title: "OH_NN_Tensor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime-oh-nn-tensor
fileName: capi-neuralnetworkruntime-oh-nn-tensor
lang: en
section: "Guides and API references > API references > AI > Neural Network Runtime Kit > C APIs > Structs"
updated: "2026-12-02 11:53:37"
---
# OH_NN_Tensor

```
typedef struct OH_NN_Tensor {...} OH_NN_Tensor
```

#### Overview

Defines the tensor structure.

It is usually used to construct data nodes and operator parameters in a model diagram. When constructing a tensor, you need to specify the data type, number of dimensions, dimension information, and quantization information.

**Since**: 9

**Deprecated from**: 11

**Substitute**: [NN_TensorDesc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime-nn-tensordesc)

**Related module**: [NeuralNetworkRuntime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime)

**Header file**: [neural_network_runtime_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_NN_DataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-type-h#oh_nn_datatype) dataType | Data type of the specified tensor. The value must be an enum of [OH_NN_DataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-type-h#oh_nn_datatype). |
| uint32_t dimensionCount | Number of dimensions of the specified tensor. |
| const int32_t *dimensions | Dimension information (shape) of the specified tensor. |
| const [OH_NN_QuantParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime-oh-nn-quantparam) *quantParam | Quantization information of the specified tensor. The value must be an enum of [OH_NN_QuantParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neuralnetworkruntime-oh-nn-quantparam). |
| [OH_NN_TensorType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-type-h#oh_nn_tensortype) type | Type of the specified tensor. The value is related to the tensor usage. If the tensor is used as the input or output of the model, set type to [OH_NN_TENSOR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-type-h#oh_nn_tensortype). If the tensor is used as an operator parameter, select an enum value other than [OH_NN_TENSOR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-type-h#oh_nn_tensortype) from [OH_NN_TensorType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-runtime-type-h#oh_nn_tensortype). |
