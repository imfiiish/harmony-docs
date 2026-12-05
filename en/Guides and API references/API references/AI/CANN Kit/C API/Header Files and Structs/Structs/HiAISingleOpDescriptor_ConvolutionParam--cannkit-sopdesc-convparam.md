---
title: "HiAISingleOpDescriptor_ConvolutionParam"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit-sopdesc-convparam
fileName: cannkit-sopdesc-convparam
lang: en
section: "Guides and API references > API references > AI > CANN Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:37"
---
# HiAISingleOpDescriptor_ConvolutionParam

```
typedef struct HiAISingleOpDescriptor_ConvolutionParam {...} HiAISingleOpDescriptor_ConvolutionParam
```

#### Overview

[HMS_HiAISingleOpDescriptor_CreateConvolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaisingleopdescriptor_createconvolution) input parameters.

**Since:** 5.0.0(12)

**Related module:** [CANN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit)

**Header file:** [hiai_single_op.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit-hiai-single-op-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [HiAI_SingleOpConvMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleopconvmode) [convMode](#convmode) | Convolution mode. |
| int64_t [strides](#strides) [2] | Stride of the convolution kernel in terms of height and width, represented as a 2-element int array [strideHeight, strideWidth]. |
| int64_t [dilations](#dilations) [2] | Dilation rate of the convolution kernel in terms of height and width, represented as a 2-element int array [dilationHeight, dilationWidth]. |
| int64_t [pads](#pads) [4] | Padding length at the beginning and end of each axis, represented as a 4-element int array [h_begin, h_end, w_begin, w_end]. This value takes effect only when **padMode** is set to **HIAI_SINGLEOP_PAD_MODE_SPECIFIC**. |
| int64_t [groups](#groups) | Number of groups into which the input channel is divided. If **convMode** is set to **HIAI_SINGLEOP_CONV_MODE_DEPTHWISE**, **groups** does not take effect. |
| [HiAI_SingleOpPadMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_singleoppadmode) [padMode](#padmode) | Input padding mode. For **HIAI_SINGLEOP_CONV_MODE_COMMON** and **HIAI_SINGLEOP_CONV_MODE_DEPTHWISE**, **0** (SPECIFIC), **1** (SAME), **2** (SAME_UPPER), **3** (SAME_LOWER), and **4** (VALID) are supported. For **HIAI_SINGLEOP_CONV_MODE_TRANSPOSED**, **0** (SPECIFIC), **1** (SAME) and **4** (VALID) are supported. |

#### Struct Member Variable Description

#### convMode

```
HiAI_SingleOpConvMode HiAISingleOpDescriptor_ConvolutionParam::convMode
```

**Description**

Convolution mode.

#### dilations

```
int64_t HiAISingleOpDescriptor_ConvolutionParam::dilations[2]
```

**Description**

Dilation rate of the convolution kernel in terms of height and width, represented as a 2-element int array [dilationHeight, dilationWidth].

#### groups

```
int64_t HiAISingleOpDescriptor_ConvolutionParam::groups
```

**Description**

Number of groups into which the input channel is divided. If **convMode** is set to **HIAI_SINGLEOP_CONV_MODE_DEPTHWISE**, **groups** does not take effect.

#### padMode

```
HiAI_SingleOpPadMode HiAISingleOpDescriptor_ConvolutionParam::padMode
```

**Description**

Input padding mode. For **HIAI_SINGLEOP_CONV_MODE_COMMON** and **HIAI_SINGLEOP_CONV_MODE_DEPTHWISE**, **0** (SPECIFIC), **1** (SAME), **2** (SAME_UPPER), **3** (SAME_LOWER), and **4** (VALID) are supported. For **HIAI_SINGLEOP_CONV_MODE_TRANSPOSED**, **0** (SPECIFIC), **1** (SAME) and **4** (VALID) are supported.

#### pads

```
int64_t HiAISingleOpDescriptor_ConvolutionParam::pads[4]
```

**Description**

Padding length at the beginning and end of each axis, represented as a 4-element int array [h_begin, h_end, w_begin, w_end]. This value takes effect only when **padMode** is set to **HIAI_SINGLEOP_PAD_MODE_SPECIFIC**.

#### strides

```
int64_t HiAISingleOpDescriptor_ConvolutionParam::strides[2]
```

**Description**

Stride of the convolution kernel in terms of height and width, represented as a 2-element int array [strideHeight, strideWidth].
