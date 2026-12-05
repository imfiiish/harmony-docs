---
title: "hiai_options.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit-hiai-options-8h
fileName: cannkit-hiai-options-8h
lang: en
section: "Guides and API references > API references > AI > CANN Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:37"
---
# hiai_options.h

#### Overview

This file defines the APIs for compilation options.

The APIs allow you to update model shapes, and set dynamic shapes, data layout formats, operator fusion strategies, quantization configurations, operator-level tuning, model-level tuning, auxiliary tuning, and bandwidth modes.

**File to include:** <CANNKit/hiai_options.h>

**Library:** libhiai_foundation.so

**System capability:** SystemCapability.AI.HiAIFoundation

**Since:** 4.1.0(11)

**Related module:** [CANN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit)

#### Summary

#### Enums

| Name | Description |
| --- | --- |
| [HiAI_FormatMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_formatmode) { HIAI_FORMAT_MODE_NCHW = 0, HIAI_FORMAT_MODE_ORIGIN = 1 } | Enumerates the data layout formats during model compilation. |
| [HiAI_DynamicShapeStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_dynamicshapestatus) { HIAI_DYNAMIC_SHAPE_DISABLED = 0, HIAI_DYNAMIC_SHAPE_ENABLED = 1 } | Enumerates the options for enabling pre-compilation dynamic shapes. |
| [HiAI_DynamicShapeCacheMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_dynamicshapecachemode) { HIAI_DYNAMIC_SHAPE_CACHE_BUILT_MODEL = 0, HIAI_DYNAMIC_SHAPE_CACHE_LOADED_MODEL = 1 } | Enumerates the supported modes for pre-compilation dynamic shapes. |
| [HiAI_ExecuteDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_executedevice) { HIAI_EXECUTE_DEVICE_NPU = 0, HIAI_EXECUTE_DEVICE_CPU = 1, HIAI_EXECUTE_DEVICE_GPU = 2 } | Enumerates the supported device types during model runtime. |
| [HiAI_FallbackMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_fallbackmode) { HIAI_FALLBACK_ENABLED = 0, HIAI_FALLBACK_DISABLED = 1 } | Enumerates the options for allowing CANN Kit to select alternative hardware devices (for example, CPU) when the designated hardware cannot compile the model. |
| [HiAI_DeviceMemoryReusePlan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_devicememoryreuseplan) { HIAI_DEVICE_MEMORY_REUSE_PLAN_UNSET = 0, HIAI_DEVICE_MEMORY_REUSE_PLAN_LOW = 1, HIAI_DEVICE_MEMORY_REUSE_PLAN_HIGH = 2 } | Enumerates the configuration options for device memory reuse. |
| [HiAI_TuningStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_tuningstrategy) { HIAI_TUNING_STRATEGY_OFF = 0, HIAI_TUNING_STRATEGY_ON_DEVICE_TUNING = 1, HIAI_TUNING_STRATEGY_ON_DEVICE_PREPROCESS_TUNING = 2, HIAI_TUNING_STRATEGY_ON_CLOUD_TUNING = 3 } | Enumerates the configuration options for model tuning strategies. |
| [HiAI_TuningMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_tuningmode) { HIAI_TUNING_MODE_UNSET = 0, HIAI_TUNING_MODE_AUTO = 1, HIAI_TUNING_MODE_HETER = 2 } | Enumerates the auxiliary tuning modes. |
| [HiAI_BandMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_bandmode) { HIAI_BANDMODE_UNSET = 0, HIAI_BANDMODE_LOW = 1, HIAI_BANDMODE_NORMAL = 2, HIAI_BANDMODE_HIGH = 3 } | Enumerates the bandwidth modes between hardware devices. |
| [HiAI_OmType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_omtype) { HIAI_OM_TYPE_OFF = 0, HIAI_OM_TYPE_PROFILING = 1, HIAI_OM_TYPE_DUMP = 2 } | Enumerates the diagnostic types. |

#### Functions

| Name | Description |
| --- | --- |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetInputTensorShapes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setinputtensorshapes) (OH_NNCompilation *compilation, NN_TensorDesc *inputTensorDescs[], size_t shapeCount) | Updates the model input shapes during compilation. |
| size_t [HMS_HiAIOptions_GetInputTensorShapeSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getinputtensorshapesize) (const OH_NNCompilation *compilation) | Queries the number of shape descriptors in the option parameters. |
| NN_TensorDesc * [HMS_HiAIOptions_GetInputTensorShape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getinputtensorshape) (const OH_NNCompilation *compilation, size_t index) | Queries the shape descriptor at the specified index in the option parameters. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetFormatMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setformatmode) (OH_NNCompilation *compilation, [HiAI_FormatMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_formatmode) formatMode) | Sets the data layout format during model compilation. |
| [HiAI_FormatMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_formatmode) [HMS_HiAIOptions_GetFormatMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getformatmode) (const OH_NNCompilation *compilation) | Queries the data layout format in the model compilation parameters. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetDynamicShapeStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setdynamicshapestatus) (OH_NNCompilation *compilation, [HiAI_DynamicShapeStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_dynamicshapestatus) status) | Sets the **EnableMode** parameter in the pre-compilation dynamic shape configuration. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetDynamicShapeMaxCache](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setdynamicshapemaxcache) (OH_NNCompilation *compilation, size_t maxCacheCount) | Sets the maximum number of cached compiled models in the pre-compilation dynamic shape configuration. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetDynamicShapeCacheMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setdynamicshapecachemode) (OH_NNCompilation *compilation, [HiAI_DynamicShapeCacheMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_dynamicshapecachemode) mode) | Sets the cache mode parameter in the pre-compilation dynamic shape configuration. |
| [HiAI_DynamicShapeStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_dynamicshapestatus) [HMS_HiAIOptions_GetDynamicShapeStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getdynamicshapestatus) (const OH_NNCompilation *compilation) | Queries the status parameter in the pre-compilation dynamic shape configuration. |
| size_t [HMS_HiAIOptions_GetDynamicShapeMaxCache](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getdynamicshapemaxcache) (const OH_NNCompilation *compilation) | Queries the maximum cache count in the pre-compilation dynamic shape configuration. |
| [HiAI_DynamicShapeCacheMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_dynamicshapecachemode) [HMS_HiAIOptions_GetDynamicShapeCacheMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getdynamicshapecachemode) (const OH_NNCompilation *compilation) | Queries the **cacheMode** parameter in the pre-compilation dynamic shape configuration. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetOperatorDeviceOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setoperatordeviceorder) (OH_NNCompilation *compilation, const char *operatorName, [HiAI_ExecuteDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_executedevice) *executeDevices, size_t deviceCount) | Sets the operator execution device list in the operator-level tuning configuration. |
| size_t [HMS_HiAIOptions_GetOperatorDeviceCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getoperatordevicecount) (const OH_NNCompilation *compilation, const char *operatorName) | Queries the number of execution devices for the specified operator in the operator-level tuning configuration. |
| [HiAI_ExecuteDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_executedevice) * [HMS_HiAIOptions_GetOperatorDeviceOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getoperatordeviceorder) (const OH_NNCompilation *compilation, const char *operatorName) | Queries the execution device list for the specified operator in the operator-level tuning configuration. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetModelDeviceOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setmodeldeviceorder) (OH_NNCompilation *compilation, [HiAI_ExecuteDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_executedevice) *executeDevices, size_t deviceCount) | Sets the model execution device list in the model-level tuning configuration. |
| size_t [HMS_HiAIOptions_GetModelDeviceCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getmodeldevicecount) (const OH_NNCompilation *compilation) | Queries the number of model execution devices in the model-level tuning configuration. |
| [HiAI_ExecuteDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_executedevice) * [HMS_HiAIOptions_GetModelDeviceOrder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getmodeldeviceorder) (const OH_NNCompilation *compilation) | Queries the model execution device list in the model-level tuning configuration. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetFallbackMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setfallbackmode) (OH_NNCompilation *compilation, [HiAI_FallbackMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_fallbackmode) fallbackMode) | Sets the rollback mode in the tuning configuration. |
| [HiAI_FallbackMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_fallbackmode) [HMS_HiAIOptions_GetFallbackMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getfallbackmode) (const OH_NNCompilation *compilation) | Queries the rollback mode in the tuning configuration. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetDeviceMemoryReusePlan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setdevicememoryreuseplan) (OH_NNCompilation *compilation, [HiAI_DeviceMemoryReusePlan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_devicememoryreuseplan) deviceMemoryReusePlan) | Sets the device memory reuse parameters in the tuning configuration. |
| [HiAI_DeviceMemoryReusePlan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_devicememoryreuseplan) [HMS_HiAIOptions_GetDeviceMemoryReusePlan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getdevicememoryreuseplan) (const OH_NNCompilation *compilation) | Queries the device memory reuse parameters in the tuning configuration. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetTuningStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_settuningstrategy) (OH_NNCompilation *compilation, [HiAI_TuningStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_tuningstrategy) tuningStrategy) | Sets the model tuning strategy during model compilation. |
| [HiAI_TuningStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_tuningstrategy) [HMS_HiAIOptions_GetTuningStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_gettuningstrategy) (const OH_NNCompilation *compilation) | Queries the model tuning strategy. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetQuantConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setquantconfig) (OH_NNCompilation *compilation, void *data, size_t size) | Sets the quantization configuration during model compilation. |
| void * [HMS_HiAIOptions_GetQuantConfigData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getquantconfigdata) (const OH_NNCompilation *compilation) | Queries the data address of the quantization configuration. |
| size_t [HMS_HiAIOptions_GetQuantConfigSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getquantconfigsize) (const OH_NNCompilation *compilation) | Queries the data size of the quantization configuration. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetTuningMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_settuningmode) (OH_NNCompilation *compilation, [HiAI_TuningMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_tuningmode) tuningMode) | Selects the auxiliary tuning mode. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetTuningCacheDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_settuningcachedir) (OH_NNCompilation *compilation, const char *cacheDir) | Sets the cache directory for auxiliary tuning. |
| [HiAI_TuningMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_tuningmode) [HMS_HiAIOptions_GetTuningMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_gettuningmode) (const OH_NNCompilation *compilation) | Queries the auxiliary tuning mode. |
| const char * [HMS_HiAIOptions_GetTuningCacheDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_gettuningcachedir) (const OH_NNCompilation *compilation) | Queries the cache directory for auxiliary tuning. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetBandMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setbandmode) (OH_NNCompilation *compilation, [HiAI_BandMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_bandmode) bandMode) | Sets the bandwidth mode between the NPU and peripheral hardware I/O resources. |
| [HiAI_BandMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_bandmode) [HMS_HiAIOptions_GetBandMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_getbandmode) (const OH_NNCompilation *compilation) | Queries the bandwidth mode. |
| OH_NN_ReturnCode [HMS_HiAIOptions_SetOmOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_hiaioptions_setomoptions)(OH_NNCompilation *compilation, [HiAI_OmType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_omtype) type, const char *outputDir) | Sets the diagnostic option details during model loading. |
