---
title: "hiai_tensor.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit-hiai-tensor-8h
fileName: cannkit-hiai-tensor-8h
lang: en
section: "Guides and API references > API references > AI > CANN Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:37"
---
# hiai_tensor.h

#### Overview

This file declares auxiliary APIs related to the input and output memory used during model inference.

You can call these APIs to associate **AippParam** with a tensor or calculate the tensor memory size required for a specific image format.

**File to include:** <CANNKit/hiai_tensor.h>

**Library:** libhiai_foundation.so

**System capability:** SystemCapability.AI.HiAIFoundation

**Since:** 4.1.0(11)

**Related module:** [CANN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| size_t [HMS_HiAITensor_GetSizeWithImageFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaitensor_getsizewithimageformat) (NN_TensorDesc *desc, [HiAI_ImageFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_imageformat) format) | Calculates the tensor size to be allocated based on **NN_TensorDesc** and **HiAI_ImageFormat**. |
| OH_NN_ReturnCode [HMS_HiAITensor_SetAippParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaitensor_setaippparams) (NN_Tensor *tensor, [HiAI_AippParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_aippparam) *aippParams[], size_t aippNum) | Sets **AippParams** for **NN_Tensor**. |
