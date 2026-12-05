---
title: "Model Inference"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-inference
fileName: cannkit-model-inference
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > On-device Deployment"
updated: "2026-12-02 11:46:39"
---
# Model Inference

#### Basic Concepts

This scenario serves as the basic model use case, primarily encompassing model compilation and inference, while other scenarios are extensions and functional enhancements of the basic case.

#### Service Process

The following figure shows the model inference process:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/ngIro1VVST2WJjvRcly9Bg/en-us_image_0000002828550585.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F4ADF4257E4ADF46553000BED217D95959C3B37794DF8471BC3C73A30BF98BD)

#### API Description

The following APIs are the main process APIs. For more compilation, loading, and execution configurations, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h).

**Table 1** APIs in CANN Kit for model inference

| API | Description |
| --- | --- |
| OH_NNCompilation* OH_NNCompilation_ConstructWithOfflineModelBuffer(const void *modelBuffer, size_t modelSize); | Creates a model compilation instance based on the model buffer. |
| OH_NN_ReturnCode OH_NNCompilation_SetDevice(OH_NNCompilation *compilation, size_t deviceID); | Sets the target device for model compilation and execution. |
| OH_NN_ReturnCode OH_NNCompilation_Build(OH_NNCompilation *compilation); | Compiles the model. The generated model is saved in **compilation**. |
| OH_NNExecutor* OH_NNExecutor_Construct(OH_NNCompilation *compilation); | Creates an executor for model inference based on the compiled model. |
| NN_Tensor* OH_NNTensor_Create(size_t deviceID, NN_TensorDesc* tensorDesc); | Construct the input and output tensors. |
| OH_NN_ReturnCode OH_NNExecutor_RunSync(OH_NNExecutor *executor, NN_Tensor *inputTensor[], size_t inputCount, NN_Tensor *outputTensor[], size_t outputCount); | Performs synchronous model inference. |
| void OH_NNCompilation_Destroy(OH_NNCompilation **compilation); | Destroys the model compilation instance. |
| OH_NN_ReturnCode OH_NNTensor_Destroy(NN_Tensor** tensor); | Destroys the input and output tensors. |
| void OH_NNExecutor_Destroy(OH_NNExecutor **executor); | Destroys the executor of model inference. |

#### Development Procedure

The following describes the main development procedure for model inference. For details, see [SampleCode](https://gitcode.com/HarmonyOS_Samples/cannkit-samplecode-clientdemo-cpp).

1. Prepare the model and development environment.
  - Prepare the offline model (OM model), which can be generated using the ATC tool in the CANN package or obtained from Model Zoo.
  - Download and configure the DevEco Studio environment for developing and debugging a HarmonyOS app.
2. [Create a DevEco Studio project](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-creating-a-project).
3. Create a model compilation instance.
  Call [OH_NNCompilation_ConstructWithOfflineModelBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_constructwithofflinemodelbuffer) to read the model buffer and create a model compilation instance. Alternatively, call [OH_NNCompilation_ConstructWithOfflineModelFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_constructwithofflinemodelfile) to directly read the model file and create a model compilation instance.
4. Select the target device.
  Call [OH_NNDevice_GetAllDevicesID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nndevice_getalldevicesid) to obtain all device IDs, search for the device ID whose **name** is **HIAI_F**, record the ID, and set it to the compilation instance created in step 3 using [OH_NNCompilation_SetDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_setdevice).
5. Compile the model.
  Call [OH_NNCompilation_Build](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_build) and pass the model compilation instance created in step 3 to compile the model. The compiled model data is still stored in the model compilation instance.
6. Create a model executor.
  Call [OH_NNExecutor_Construct](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nnexecutor_construct) to create an executor instance for the compiled model. After the executor is created, call [OH_NNCompilation_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_destroy) to destroy the model compilation instance.
7. Construct the input and output tensors.
  Call [OH_NNExecutor_GetInputCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nnexecutor_getinputcount) to query the number of inputs, obtain the **TensorDesc** of the corresponding index by using [OH_NNExecutor_CreateInputTensorDesc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nnexecutor_createinputtensordesc), and create a tensor by using [OH_NNTensor_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nntensor_create) based on the TensorDesc. Then, you can write actual data to the tensor. Repeat these steps to construct output tensors.
8. Perform model inference.
  Call [OH_NNExecutor_RunSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nnexecutor_runsync) to perform synchronous inference of the model. The output data of the model is stored in outputTensors. Process the output data as required to obtain the expected result.
9. Destroy the instance.
  - Call OH_NNExecutor_Destroy to destroy the created model executor instance.
  - Call OH_NNTensor_Destroy to destroy the created input and output tensors.
