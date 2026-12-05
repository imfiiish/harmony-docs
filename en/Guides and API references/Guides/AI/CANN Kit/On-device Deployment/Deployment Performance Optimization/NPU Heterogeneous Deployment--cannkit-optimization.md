---
title: "NPU Heterogeneous Deployment"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-optimization
fileName: cannkit-optimization
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > On-device Deployment > Deployment Performance Optimization"
updated: "2026-12-02 11:46:42"
---
# NPU Heterogeneous Deployment

#### Overview

Heterogeneity is a heterogeneous computing capability provided by CANN Kit, enabling your app to take full advantage of the computing acceleration capability of Huawei's hardware platform. It is also compatible with non-Huawei hardware platforms in terms of model computing and computing acceleration. That means, you do not need to develop different models or computing frameworks for different hardware platforms.

As shown in the following diagram, OP1, OP2, and OP5 to OPn are specified for inference on the CPU, and OP3 and OP4 are specified for inference on the NPU.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/vEU07glTThi4FJjzGSjBCQ/en-us_image_0000002800270630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=A55DC51FFE8F231B3DC77C603AEE522E882D9878E44253E79328CF38CC3F50E8)

Heterogeneity allows for online tuning. The following lists the APIs for online tuning. Click [Online Tuning Development Procedure](#online-tuning-development-procedure) to learn how to use them. For more setting and query APIs, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit).

**Table 1** Online tuning APIs and their functions

| API | Description |
| --- | --- |
| OH_NN_ReturnCode HMS_HiAIOptions_SetTuningMode(OH_NNCompilation* compilation, HiAI_TuningMode tuningMode); | Sets the chip tuning mode. |
| OH_NN_ReturnCode HMS_HiAIOptions_SetTuningCacheDir(OH_NNCompilation* compilation, const char* cacheDir); | Sets the cache directory for chip tuning. |

#### Online Tuning Development Procedure

1. Set the chip tuning mode.
  - Call OH_NNCompilation_ConstructWithOfflineModelFile to read the model through the model file path and create a model compilation instance.
  - Call HMS_HiAIOptions_SetTuningMode to set the chip tuning mode in the model compilation instance.
2. Call [HMS_HiAIOptions_SetTuningCacheDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_settuningcachedir) to set the chip tuning cache directory in the model compilation instance.
3. Compile the model.
  After required tuning options are set, call [OH_NNCompilation_Build](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-neural-network-core-h#oh_nncompilation_build) and pass the model compilation instance you have created to perform model compilation. A pointer to the compiled model is returned after model compilation is successful. The subsequent process is the same as that described in [Model Inference](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-model-inference).

#### Online Tuning Example

In the following sample code, you will see how to set tuning parameters by calling **SetTuningMode** and **SetTuningCacheDir**, and then perform online tuning.

```
// Select the assisted tuning mode.
OH_NN_ReturnCode ret = HMS_HiAIOptions_SetTuningMode(compilation, HIAI_TUNING_MODE_HETER);
if (ret != OH_NN_SUCCESS) {
    OH_LOG_ERROR(LOG_APP, "HMS_HiAIOptions_SetTuningMode failed");
    return ret;
}
// Set the cache directory for assisted tuning.
const char* cacheDir = "/data/storage/el2/base/files";
ret = HMS_HiAIOptions_SetTuningCacheDir(compilation, cacheDir);
if (ret != OH_NN_SUCCESS) {
    OH_LOG_ERROR(LOG_APP, "HMS_HiAIOptions_SetTuningCacheDir failed");
    return ret;
}
return OH_NN_SUCCESS;
```
