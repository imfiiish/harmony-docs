---
title: "HiAI_SingleOpExecutorFusedConvolutionActivationParam"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit-sopexec-fusedconv-actparam
fileName: cannkit-sopexec-fusedconv-actparam
lang: en
section: "Guides and API references > API references > AI > CANN Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:37"
---
# HiAI_SingleOpExecutorFusedConvolutionActivationParam

```
typedef struct HiAI_SingleOpExecutorFusedConvolutionActivationParam {...} HiAI_SingleOpExecutorFusedConvolutionActivationParam
```

#### Overview

[HMS_HiAISingleOpExecutor_CreateFusedConvolutionActivation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaisingleopexecutor_createfusedconvolutionactivation) input parameters.

**Since:** 5.0.0(12)

**Related module:** [CANN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit)

**Header file:** [hiai_single_op.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit-hiai-single-op-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [HiAI_SingleOpOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleopoptions) * [options](#options) | Pointer to the [HiAI_SingleOpOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleopoptions) object. The value cannot be a null pointer. Otherwise, the API call fails. |
| [HiAI_SingleOpDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleopdescriptor) * [convOpDesc](#convopdesc) | Pointer to the [HiAI_SingleOpDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleopdescriptor) object corresponding to the convolution operator. The value cannot be a null pointer. Otherwise, the API call fails. |
| [HiAI_SingleOpDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleopdescriptor) * [actOpDesc](#actopdesc) | Pointer to the [HiAI_SingleOpDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleopdescriptor) object corresponding to the activation operator. The value cannot be a null pointer. Otherwise, the API call fails. |
| [HiAI_SingleOpTensorDesc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleoptensordesc) * [input](#input) | Pointer to the input tensor descriptor. The value cannot be a null pointer. Otherwise, the API call fails. |
| [HiAI_SingleOpTensorDesc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleoptensordesc) * [output](#output) | Pointer to the output tensor descriptor. The value cannot be a null pointer. Otherwise, the API call fails. |
| [HiAI_SingleOpTensor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleoptensor) * [filter](#filter) | Pointer to the convolution kernel tensor. The value cannot be a null pointer. Otherwise, the API call fails. |
| [HiAI_SingleOpTensor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleoptensor) * [bias](#bias) | Pointer to the bias tensor. If the convolution has no bias, the value can be a null pointer. |

#### Struct Member Variable Description

#### actOpDesc

```
HiAI_SingleOpDescriptor* HiAI_SingleOpExecutorFusedConvolutionActivationParam::actOpDesc
```

**Description**

Pointer to the [HiAI_SingleOpDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleopdescriptor) object corresponding to the activation operator. The value cannot be a null pointer. Otherwise, the API call fails.

#### bias

```
HiAI_SingleOpTensor* HiAI_SingleOpExecutorFusedConvolutionActivationParam::bias
```

**Description**

Pointer to the bias tensor. If the convolution has no bias, the value can be a null pointer.

#### convOpDesc

```
HiAI_SingleOpDescriptor* HiAI_SingleOpExecutorFusedConvolutionActivationParam::convOpDesc
```

**Description**

Pointer to the [HiAI_SingleOpDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleopdescriptor) object corresponding to the convolution operator. The value cannot be a null pointer. Otherwise, the API call fails.

#### filter

```
HiAI_SingleOpTensor* HiAI_SingleOpExecutorFusedConvolutionActivationParam::filter
```

**Description**

Pointer to the convolution kernel tensor. The value cannot be a null pointer. Otherwise, the API call fails.

#### input

```
HiAI_SingleOpTensorDesc* HiAI_SingleOpExecutorFusedConvolutionActivationParam::input
```

**Description**

Pointer to the input tensor descriptor. The value cannot be a null pointer. Otherwise, the API call fails.

#### options

```
HiAI_SingleOpOptions* HiAI_SingleOpExecutorFusedConvolutionActivationParam::options
```

**Description**

Pointer to the [HiAI_SingleOpOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleopoptions) object. The value cannot be a null pointer. Otherwise, the API call fails.

#### output

```
HiAI_SingleOpTensorDesc* HiAI_SingleOpExecutorFusedConvolutionActivationParam::output
```

**Description**

Pointer to the output tensor descriptor. The value cannot be a null pointer. Otherwise, the API call fails.
