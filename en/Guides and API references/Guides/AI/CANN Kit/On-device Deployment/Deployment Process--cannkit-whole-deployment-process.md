---
title: "Deployment Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-whole-deployment-process
fileName: cannkit-whole-deployment-process
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > On-device Deployment"
updated: "2026-12-02 11:46:39"
---
# Deployment Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/HtFdtOgCSbmGn2ewF410QA/en-us_image_0000002800110692.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EBBE5E0DAB9A791B9650BE89CCDAA43D322DBB4BAE7EA9FB7BB71E83981707C)

#### Offline Model Conversion

You can convert Caffe, TensorFlow, ONNX, or MindSpore models into model formats supported by CANN Kit, and quantize models or perform AIPP on the models.

- AIPP Operations
  Use AIPP to preprocess images on the hardware, including resizing, color gamut or image format conversion, and image pixel adjustment by subtracting the average value or multiplying a coefficient, so that the data formats can be converted into a format supported by the inference computing platform, without the model being retrained. You can complete adaptation simply by configuring AIPP parameters or calling AIPP APIs at the software layer. In addition, AIPP improves the inference performance as it is dedicated to hardware. For details, please refer to [Model Conversion with AIPP](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-conversion-example#model-conversion-with-aipp-using-the-caffe-model-as-an-example).
- Quantization
  Quantization is an operation that converts an FP32 model into a low-bit model to save network storage space, reduce transmission latency, and improve computation efficiency. For details about the quantization operation, see [Quantization Model Conversion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-conversion-example#model-conversion-with-quantization-using-the-caffe-model-as-an-example).

#### App Integration

The app integration process includes project creation, NAPI configuration, and model integration, among which model integration includes model loading, model compilation, model input pre-processing, model running, and model output post-processing.
