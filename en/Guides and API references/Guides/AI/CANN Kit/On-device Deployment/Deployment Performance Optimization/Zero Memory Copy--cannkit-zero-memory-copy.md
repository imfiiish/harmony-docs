---
title: "Zero Memory Copy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-zero-memory-copy
fileName: cannkit-zero-memory-copy
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > On-device Deployment > Deployment Performance Optimization"
updated: "2026-12-02 11:46:43"
---
# Zero Memory Copy

#### Overview

Zero memory copy is applicable when GPU texture data or model input data already exists in the ION memory. It allows the ION memory where data is stored to be encapsulated into input and output tensors for direct inference, without data copy from the input and output tensors. This helps save the memory and make inference more efficient.

#### Usage Description

In zero copy scenarios, after the model is loaded, use [OH_NNTensor_CreateWithFd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nntensor_createwithfd) to encapsulate the ION memory into input_tensor and output_tensor for inference.

If size is the model output size, you are advised to allocate the ION memory of ((size + 255)/4096 +1) x 4096 for the output tensor.
