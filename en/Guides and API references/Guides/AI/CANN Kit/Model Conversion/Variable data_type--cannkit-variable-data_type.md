---
title: "Variable data_type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-variable-data_type
fileName: cannkit-variable-data_type
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Conversion"
updated: "2026-12-02 11:46:41"
---
# Variable data_type

#### Overview

Variable **data_type** is a function supported by the ATC tool. With this function, you do not need to modify a trained model for different input and output data types. When performing [model conversion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overall-parameter) using the ATC tool, specify the input and output data type so that the model can be applicable to different scenarios.

#### Usage Description

Set **input_type** and **output_type** of [ATC parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overall-parameter) to specify the input and output data types during model conversion.

Example:

```
atc --model=./model.pb --framework=3 --output=./model --input_shape="inputs:1,512,512,1" --out_nodes="outputs:0" --input_type="inputs:FP16" --output_type="outputs:UINT8"
```
