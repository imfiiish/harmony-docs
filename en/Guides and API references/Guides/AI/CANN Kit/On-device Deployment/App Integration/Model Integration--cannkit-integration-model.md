---
title: "Model Integration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-integration-model
fileName: cannkit-integration-model
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > On-device Deployment > App Integration"
updated: "2026-12-02 11:46:44"
---
# Model Integration

Implement model loading, compilation, and inference at the native layer, and use the application layer for data transfer and display.

Pre-process the input data into the desired model input before model inference, and process the model output into the desired results. In addition, the SDK provides APIs for setting model compilation and running for you to use as needed.

The following describes the procedure for the utilization of a single model in synchronous mode at the application layer and native layer. For details about the API, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit). For details about the example, see [SampleCode](https://gitcode.com/HarmonyOS_Samples/cannkit-samplecode-clientdemo-cpp). In this example, an offline model can be loaded to classify objects in images. The following figure shows the app running effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/rI_ZlTsfQA6MsvjVVmeBXA/en-us_image_0000002828670519.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=F51489FE642BC627E10831CA00C49D80222CD6BCA98EA5B396C509EA155424AC)

#### Presetting the Model

In order for the app to read the model file and process the inference result, you need to preset the offline model and the inference result label file in the **entry/src/main/resources/rawfile** directory of the project.

For details about how to convert and generate an offline model used in this example, see [Caffe Model Conversion](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-conversion-example#caffe-model-conversion).

#### Loading the Offline Model

Load the model and read the inference result label file when creating the app.

1. Call the **LoadModel** function at the NAPI layer to read the model buffer.
2. (Optional) Call the [HMS_HiAIOptions_SetOmOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setomoptions) API as required to enable maintenance and debugging (such as profiling).
3. Pass the model buffer to the **HIAIModelManager::LoadModelFromBuffer** API of the **HIAIModelManager** class. This API calls [OH_NNCompilation_ConstructWithOfflineModelBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_constructwithofflinemodelbuffer) to create a model compilation instance.
4. Set **deviceID** of the model.
  ```
      size_t deviceID = 0;
      const size_t *allDevicesID = nullptr;
      uint32_t deviceCount = 0;
      OH_NN_ReturnCode ret = OH_NNDevice_GetAllDevicesID(&allDevicesID, &deviceCount);
      if (ret != OH_NN_SUCCESS || allDevicesID == nullptr) {
          OH_LOG_ERROR(LOG_APP, "OH_NNDevice_GetAllDevicesID failed");
          return deviceID;
      }
  
      for (uint32_t i = 0; i < deviceCount; i++) {
          const char *name = nullptr;
          ret = OH_NNDevice_GetName(allDevicesID[i], &name);
          if (ret != OH_NN_SUCCESS || name == nullptr) {
              OH_LOG_ERROR(LOG_APP, "OH_NNDevice_GetName failed");
              return deviceID;
          }
          if (std::string(name) == "HIAI_F") {
              deviceID = allDevicesID[i];
              break;
          }
      }
      // ...
  // Create a compilation based on the model buffer.
  compilation_ = OH_NNCompilation_ConstructWithOfflineModelBuffer(modelData, modelSize);
  if (compilation_ == nullptr) {
      OH_LOG_ERROR(LOG_APP, "OH_NNCompilation_ConstructWithOfflineModelBuffer failed");
      return OH_NN_FAILED;
  }
  
  OH_NN_ReturnCode ret = SetDevices();
  if (ret != OH_NN_SUCCESS) {
      OH_LOG_ERROR(LOG_APP, "SetDevices failed");
  }
  ```
5. Call [OH_NNCompilation_Build](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_build) to compile the model.
6. Call [OH_NNExecutor_Construct](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nnexecutor_construct) to create a model executor.
7. Call [OH_NNCompilation_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_destroy) to release the model compilation instance.

For details about the preceding process, see the **LoadModel** function in the **entry/src/main/cpp/Classification.cpp** file and the **HIAIModelManager::LoadModelFromBuffer** function in **entry/src/main/cpp/HIAIModelManager.cpp** file of [SampleCode](https://gitcode.com/HarmonyOS_Samples/cannkit-samplecode-clientdemo-cpp).

#### Preparing Input and Output Data

1. Process the model input. For example, as the model input in the demo is 1 x 3 x 227 x 227 float data, the input image needs to be converted into this format before being passed to the NAPI layer.
2. Create the input and output tensors of the model, and fill the input tensors with data passed by the application layer.
  ```
  OH_NN_ReturnCode SetInputTensorData(std::vector<NN_Tensor *> inputTensors,
                                      std::vector<std::pair<float *, size_t>> inputData)
  {
      for (size_t i = 0; i < inputTensors.size(); ++i) {
          // Obtain the address of the input memory and write the input data.
          void *data = OH_NNTensor_GetDataBuffer(inputTensors[i]);
          size_t dataSize = 0;
          OH_NNTensor_GetSize(inputTensors[i], &dataSize);
          if (data == nullptr || dataSize != inputData[i].second * sizeof(float)) {
              OH_LOG_ERROR(LOG_APP, "invalid data or dataSize");
              return OH_NN_FAILED;
          }
          memcpy(data, inputData[i].first, dataSize);
      }
      return OH_NN_SUCCESS;
  }
  // ...
  size_t inputCount = 0;
  OH_NN_ReturnCode ret = OH_NNExecutor_GetInputCount(executor_, &inputCount);
  if (ret != OH_NN_SUCCESS || inputCount != inputData.size()) {
      OH_LOG_ERROR(LOG_APP, "OH_NNExecutor_GetInputCount failed, size mismatch");
      return OH_NN_FAILED;
  }
  for (size_t i = 0; i < inputCount; ++i) {
      NN_TensorDesc *tensorDesc = OH_NNExecutor_CreateInputTensorDesc(executor_, i);
      NN_Tensor *tensor = OH_NNTensor_Create(deviceID_, tensorDesc);
      if (tensor != nullptr) {
          inputTensors_.push_back(tensor);
      }
      OH_NNTensorDesc_Destroy(&tensorDesc);
  }
  if (inputTensors_.size() != inputCount) {
      OH_LOG_ERROR(LOG_APP, "input size mismatch.");
      DestroyTensors(inputTensors_);
      return OH_NN_FAILED;
  }
      
  // Write input data
  ret = SetInputTensorData(inputTensors_, inputData);
  if (ret != OH_NN_SUCCESS) {
      OH_LOG_ERROR(LOG_APP, "SetInputTensorData failed");
      DestroyTensors(inputTensors_);
      return OH_NN_FAILED;
  }
  // ...
  // Preparing to Output Tensor
  size_t outputCount = 0;
  OH_NN_ReturnCode ret = OH_NNExecutor_GetOutputCount(executor_, &outputCount);
  if (ret != OH_NN_SUCCESS) {
      OH_LOG_ERROR(LOG_APP, "OH_NNExecutor_GetOutputCount failed");
      DestroyTensors(inputTensors_);
      return OH_NN_FAILED;
  }
  for (size_t i = 0; i < outputCount; i++) {
      NN_TensorDesc *tensorDesc = OH_NNExecutor_CreateOutputTensorDesc(executor_, i);
      NN_Tensor *tensor = OH_NNTensor_Create(deviceID_, tensorDesc);
      if (tensor != nullptr) {
          outputTensors_.push_back(tensor);
      }
      OH_NNTensorDesc_Destroy(&tensorDesc);
  }
  if (outputTensors_.size() != outputCount) {
      DestroyTensors(inputTensors_);
      DestroyTensors(outputTensors_);
      OH_LOG_ERROR(LOG_APP, "output size mismatch.");
      return OH_NN_FAILED;
  }
  ```

For details about the preceding process, see the **InitIOTensors** function in the **entry/src/main/cpp/Classification.cpp** file and the **HIAIModelManager::InitIOTensors** function in the **entry/src/main/cpp/HIAIModelManager.cpp** file in [SampleCode](https://gitcode.com/HarmonyOS_Samples/cannkit-samplecode-clientdemo-cpp).

#### Synchronous Offline Model Inference

If the model is not changed, inference can be performed for multiple times after the model is compiled and loaded for the first time.

Call [OH_NNExecutor_RunSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nnexecutor_runsync) to complete synchronous inference of the model.

For details, see the **RunModel** function in the **entry/src/main/cpp/Classification.cpp** file and the **HIAIModelManager::RunModel** function in the **entry/src/main/cpp/HIAIModelManager.cpp** file in [SampleCode](https://gitcode.com/HarmonyOS_Samples/cannkit-samplecode-clientdemo-cpp).

#### Post-processing of Model Output

1. Obtain the output tensor by calling [OH_NNTensor_GetDataBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nntensor_getdatabuffer). The output tensor contains the model's output data.
2. Process the output data to get the expected result.
  For example, in the demo, the model outputs the probabilities of 1000 labels, and the output data is processed to get the labels with the three largest probabilities.
3. Destroy the tensors and executor instance.

For details about the preceding process, see the **GetResult** and **UnloadModel** functions in the **entry/src/main/cpp/Classification.cpp** file and the **HIAIModelManager::GetResult** and **HIAIModelManager::UnloadModel** functions in the **entry/src/main/cpp/HIAIModelManager.cpp** file in [SampleCode](https://gitcode.com/HarmonyOS_Samples/cannkit-samplecode-clientdemo-cpp).

You can set the model inference priority as required. The [OH_NNCompilation_SetPriority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_setpriority) API is used. The default value is **OH_NN_PRIORITY_NONE**. This API must be called before model inference.
