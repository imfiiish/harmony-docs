---
title: "Model Conversion Example"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-conversion-example
fileName: cannkit-model-conversion-example
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Model Conversion > Offline Model Conversion"
updated: "2026-12-02 11:46:43"
---
# Model Conversion Example

Before using the CANN Kit tools, you can use the ATC tool in the CANN package to convert Caffe, TensorFlow, ONNX, and MindSpore models into offline models (OMs), so that the mobile AI app can directly read the OM for inference. The ATC tool is included in the CANN package and can run on 64-bit Linux platforms. For details about how to install the CANN package, see [CANN Package Installation Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-preparations#installing-the-cann-tool-package).

#### Caffe Model Conversion

[Caffe](https://gitee.com/mirrors/caffe) 1.0 is currently supported.

See [ATC Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overall-parameter) for details about the parameters in the command. The conversion command is as follows:

```
atc --model=xxx.prototxt --weight=yyy.caffemodel --framework=0 --output=./modelname
```

Conversion example:

```
atc --model=deploy.prototxt --weight=squeezenet_v1.1.caffemodel --framework=0 --output=./squeezenet
```

If the log message "generate offline model success" is printed, the model is successfully converted. A **squeezenet.om** file is generated in the current directory.

#### TensorFlow Model Conversion

Currently, [TensorFlow](https://www.tensorflow.org/?hl=zh-cn) 2.x is supported.

See [ATC Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overall-parameter) for details about the parameters in the command. The conversion command is as follows:

```
atc --model=xxx.pb --framework=3 --output=./modelname --input_shape="xxx:n,h,w,c" --out_nodes="node_name1:0"
```

Conversion example:

```
atc --model=mobilenet_v2_1.0_224_frozen.pb --framework=3 --output=./mobilenet_v2 --input_shape="input:1,224,224,3" --out_nodes="MobilenetV2/Predictions/Reshape_1:0"
```

If the log message "generate offline model success" is printed, the model is successfully converted. A **mobilenet_v2.om** file is generated in the current directory.

#### ONNX Model Conversion

Currently, [ONNX](https://github.com/onnx/onnx) opset versions 7 to 18 are supported (the latest supported version is V1.13.1).

See [ATC Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overall-parameter) for details about the parameters in the command. The conversion command is as follows:

```
atc --model=xxx.onnx --framework=5 --output=./modelname
```

Conversion example:

```
atc --model=resnet18.onnx --framework=5 --output=./resnet18
```

If the log message "generate offline model success" is printed, the model is successfully converted. A **resnet18.om** file is generated in the current directory.

#### Model Conversion with Quantization (Using the Caffe Model as an Example)

Most models use the 16-bit float type for computation on the NPU. Quantizing models can reduce the model size and thereby accelerate model inference.

Model conversion with quantization depends on the size reduction tool to generate the model and size reduction configuration. The **compress_conf** parameter is passed to the ATC to generate a quantized model. For details, please refer to [Model Size Reduction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-lightweight-tool-overview).

See [ATC Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overall-parameter) for details about the parameters in the command. The conversion command is as follows:

```
atc --model=xxx.prototxt --weight=xxx.caffemodel --framework=0 --output=./modelname --compress_conf=param
```

Conversion example:

```
atc --model=deploy.prototxt --weight=squeezenet_v1.1.caffemodel --framework=0 --output=./squeezenet --compress_conf=param
```

If the message "generate offline model success" is printed, the model is successfully quantized. A quantized model **squeezenet.om** is generated in the current directory.

#### Model Conversion with Variable Shapes Before Inference (Using the ONNX Model as an Example)

If a model needs to be loaded at a time, and different batches or image sizes may appear in different inference processes, you can use the variable shape before the inference.

To do so, before performing model conversion, specify all of the shape types that may appear during model inference through **dynamic_dims** and **input_shape**, to generate a standard IR model that carries multiple input shapes.

See [ATC Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overall-parameter) for details about the parameters in the command.

Conversion example:

```
atc --model=./1batch.onnx --input_shape="inputName:-1,3,128,128" --dynamic_dims="1;2;5" --framework=5 --output=./FlexibleShapeModelName
```

Different input shapes correspond to different output shapes. You can search for the shape information by the keyword "Graph:" in the model conversion log, and describe the output during model inference.

#### MindSpore Model Conversion

MindSpore supports a limited number of operators. You are advised to use [TensorFlow model conversion](#tensorflow-model-conversion) or [ONNX model conversion](#onnx-model-conversion).

#### Model Conversion with AIPP (Using the Caffe Model as an Example)

The AIPP module is introduced for input pre-processing including image cropping and resizing, color space conversion (CSC), mean subtraction and factor multiplication, and much more. Operators are added to the converted model to replace these operations, improving the efficiency.

See [ATC Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overall-parameter) for details about the parameters in the command. The conversion command is as follows:

```
atc --model=xxx.prototxt --weight=xxx.caffemodel --framework=0 --insert_op_conf=aipp_conf_static.cfg --output=./modelname
```

Conversion example:

```
atc --model=deploy.prototxt --weight=squeezenet_v1.1.caffemodel --framework=0 --insert_op_conf=aipp_conf_static.cfg --output=./squeezenet
```

If the log message "generate offline model success" is printed, the model is successfully converted. An AIPP model **squeezenet.om** is generated in the current directory.

The **aipp_conf_static.cfg** file is the AIPP configuration file, which is stored in atc/data/sample folder under the CANN package installation directory. For details, see [AIPP Configuration File Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-aipp-configuration-file).

#### Model Conversion with OMC (Using the ONNX Model as an Example)

OMC model: Da Vinci model that is closely related to hardware can be deployed only on the platform specified by **--soc_version**.

Application scenario: This method is applicable to models that require long compilation time and consume a large number of resources. The compilation can be completed offline, eliminating the time-consuming online compilation.

To compile an OMC model, you need to configure the environment by referring to [Environment Setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-environment-preparation) and then run the conversion command.

See [ATC Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-overall-parameter) for details about the parameters in the command. The conversion command is as follows:

```
atc --model=xxx.onnx --soc_version=KirinXXXX --target=omc --framework=5 --output=./modelname
```

Set **soc_version** to the corresponding chip platform, including **Kirin 9030**, **Kirin 9020**, **Kirin 9050**, and **Kirin X90**.

Conversion example:

```
atc --model=resnet18.onnx --soc_version=Kirin9030 --target=omc --framework=5 --output=./resnet18
```

If the message "generate offline model success" is printed, the model is successfully converted. The **resnet18.omc** file is generated in the current directory and can be executed on the corresponding Kirin 9030 platform.
