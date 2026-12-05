---
title: "scheduling_optimization.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-scheduling-optimization-8h
fileName: fast-kit-scheduling-optimization-8h
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 12:02:43"
---
# scheduling_optimization.h

#### Overview

Apps are allowed to provide performance scenario information to the system. The system will then optimize app performance to the greatest extent within the API's effective scope, thereby enhancing user experience.

1. perfHint is merely a performance optimization hint sent from the app to the system. Upon receiving the hint, the system will evaluate factors such as the overall CPU load and system temperature to make a decision. **Performance enhancement is not guaranteed**.
2. **Performance hints take effect only when the app is running in the foreground** and will become invalid once the app switches to the background.
3. Reporting a thread ID to improve the QoS priority cannot be used together with the QoS API.

**File to include:** <FASTKit/scheduling_optimization.h>

**Library:** libscheduling_optimization.z.so

**System capability:** SystemCapability.FAST.SchedulingOptimization

**Since:** 26.0.0

**Related module:** [FAST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast)

#### Summary

#### Type Definitions

| Name | Description |
| --- | --- |
| typedef struct HMS_FAST_PerfHintConfigBuilder HMS_FAST_PerfHintConfigBuilder | Builder for system performance optimization configuration parameters. |
| typedef struct HMS_FAST_PerfHintConfig HMS_FAST_PerfHintConfig | Configuration parameters for system performance optimization. |

#### Enums

| Name | Description |
| --- | --- |
| [HMS_FAST_SchedulingOptimization_SceneType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_scenetype) { HMS_FAST_APP_LAUNCH = 1, HMS_FAST_PAGE_TRANSITION = 2, HMS_FAST_PAGE_LOAD = 3, HMS_FAST_NETWORK_FILE_PROCESSING = 4, HMS_FAST_LOCAL_FILE_PROCESSING = 5, HMS_FAST_PAGE_DRAWING = 6, HMS_FAST_ANIMATION = 7, HMS_FAST_MEDIA_PLAYBACK = 8, HMS_FAST_MEDIA_ENCODING_AND_DECODING = 9 } | Enumerates scenario types requiring system performance optimization. |
| [HMS_FAST_SchedulingOptimization_SceneState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_scenestate) { HMS_FAST_END = 0, HMS_FAST_BEGIN = 1 } | Enumerates scenario states for system performance optimization. |
| [HMS_FAST_SchedulingOptimization_DurationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_durationtype) { HMS_FAST_SHORT = 1, HMS_FAST_MEDIUM = 2, HMS_FAST_LONG = 3 } | Enumerates duration options for system performance optimization. |
| [HMS_FAST_SchedulingOptimization_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_errorcode) { HMS_FAST_ERR_SCHEDULING_OPTIMIZATION_SUCCESS = 0, HMS_FAST_ERR_SCHEDULING_OPTIMIZATION_HIGH_SYSTEM_LOAD = 1027700001, HMS_FAST_ERR_SCHEDULING_OPTIMIZATION_POWER_SAVING_MODE = 1027700002, HMS_FAST_ERR_SCHEDULING_OPTIMIZATION_LOW_POWER_MODE = 1027700003, HMS_FAST_ERR_SCHEDULING_OPTIMIZATION_NON_FRONTEND = 1027700004, HMS_FAST_ERR_SCHEDULING_OPTIMIZATION_INTERVAL = 1027700005, HMS_FAST_ERR_SCHEDULING_OPTIMIZATION_EXECUTE_ERROR = 1027700006, HMS_FAST_ERR_SCHEDULING_OPTIMIZATION_INVALID_PARAM = 1027700007, HMS_FAST_ERR_SCHEDULING_OPTIMIZATION_NO_MEMORY = 1027700008 } | Enumerates error codes for system performance optimization. |

#### Functions

| Name | Description |
| --- | --- |
| [HMS_FAST_SchedulingOptimization_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_errorcode) [HMS_FAST_PerfHintConfigBuilder_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_perfhintconfigbuilder_create) (HMS_FAST_PerfHintConfigBuilder** builder) | Creates a builder instance. |
| void [HMS_FAST_PerfHintConfigBuilder_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_perfhintconfigbuilder_destroy) (HMS_FAST_PerfHintConfigBuilder* builder) | Destroys a builder. |
| [HMS_FAST_SchedulingOptimization_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_errorcode) [HMS_FAST_PerfHintConfigBuilder_SetSceneType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_perfhintconfigbuilder_setscenetype) (HMS_FAST_PerfHintConfigBuilder* builder, HMS_FAST_SchedulingOptimization_SceneType sceneType) | Sets the scenario type requiring system performance optimization. |
| [HMS_FAST_SchedulingOptimization_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_errorcode) [HMS_FAST_PerfHintConfigBuilder_SetSceneState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_perfhintconfigbuilder_setscenestate) (HMS_FAST_PerfHintConfigBuilder* builder, HMS_FAST_SchedulingOptimization_SceneState sceneState) | Sets the scenario state for system performance optimization. |
| [HMS_FAST_SchedulingOptimization_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_errorcode) [HMS_FAST_PerfHintConfigBuilder_SetDurationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_perfhintconfigbuilder_setdurationtype) (HMS_FAST_PerfHintConfigBuilder* builder, HMS_FAST_SchedulingOptimization_DurationType durationType) | Sets the duration for system performance optimization. |
| [HMS_FAST_SchedulingOptimization_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_errorcode) [HMS_FAST_PerfHintConfigBuilder_SetTids](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_perfhintconfigbuilder_settids) (HMS_FAST_PerfHintConfigBuilder* builder, int* tids, uint32_t tidsSize) | Sets the IDs of the threads to be optimized. |
| [HMS_FAST_SchedulingOptimization_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_errorcode) [HMS_FAST_PerfHintConfigBuilder_Build](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_perfhintconfigbuilder_build) (HMS_FAST_PerfHintConfigBuilder* builder, HMS_FAST_PerfHintConfig** config) | Creates configuration parameters for system performance optimization. |
| void [HMS_FAST_PerfHintConfig_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_perfhintconfig_destroy) (HMS_FAST_PerfHintConfig* config) | Destroys configuration parameters for system performance optimization. |
| [HMS_FAST_SchedulingOptimization_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_errorcode) [HMS_FAST_SchedulingOptimization_PerfHint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast#hms_fast_schedulingoptimization_perfhint) (const HMS_FAST_PerfHintConfig* config) | System performance optimization API. |
