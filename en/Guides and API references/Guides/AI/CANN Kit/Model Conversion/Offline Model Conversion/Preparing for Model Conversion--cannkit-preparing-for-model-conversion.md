---
title: "Preparing for Model Conversion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-preparing-for-model-conversion
fileName: cannkit-preparing-for-model-conversion
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Conversion > Offline Model Conversion"
updated: "2026-12-02 11:46:42"
---
# Preparing for Model Conversion

Currently, CANN Kit supports the conversion of Caffe, TensorFlow, ONNX, and MindSpore models into offline models. You need to convert models in other formats to those supported by CANN Kit.

1. Prepare a trained Caffe, TensorFlow, or ONNX model, for example, a [Caffe SqueezeNet V1.0](https://github.com/forresti/SqueezeNet) model.
2. Install the CANN toolkit by referring to [CANN Toolkit Installation Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-preparations#installing-the-cann-tool-package). Use the ATC tool in the CANN package to convert the TensorFlow or Caffe model into an IR model. For details, see [Model Conversion Example](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-conversion-example).

If the TensorFlow or Caffe model is too large, you can reduce the model size using the lightweighting tool (tools_dopt) before ATC conversion. For details, see [Model Size Reduction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-lightweight-tool-overview).
