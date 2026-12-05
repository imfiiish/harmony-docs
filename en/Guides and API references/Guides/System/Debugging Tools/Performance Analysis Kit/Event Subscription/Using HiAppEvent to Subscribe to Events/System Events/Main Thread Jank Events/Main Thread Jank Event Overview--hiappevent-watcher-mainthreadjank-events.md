---
title: "Main Thread Jank Event Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-mainthreadjank-events
fileName: hiappevent-watcher-mainthreadjank-events
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Main Thread Jank Events"
updated: "2026-12-02 11:53:33"
---
# Main Thread Jank Event Overview

#### Introduction

When the main thread of an application executes a time-consuming task, you may perceive jank. However, if the jank duration does not reach the threshold specified for [application freeze detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines), no fault log is generated. To better locate and analyze issues, you can refer to the [main thread jank event detection principles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/apptask-timeout-guidelines#detection-principles) and analyze the execution status of main-thread tasks based on the generated [main thread jank event log specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/apptask-timeout-guidelines#log-specifications).

This document introduces the detection principles for main thread jank and the meaning and specifications of related fields. To learn how to subscribe to main thread jank events through HiAppEvent, see the following documents. Both ArkTS and C/C++ APIs are available. Choose the one that fits your scenario.

- [Subscribing to Main Thread Jank Events (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-mainthreadjank-events-arkts)
- [Subscribing to Main Thread Jank Events (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-mainthreadjank-events-ndk)

Main thread jank events can be subscribed to through HiAppEvent in [application clones](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone) and atomic services. Since API version 22, this capability is also supported in [input method applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inputmethod-application-guide).

#### Detection Principles

For details, see [main thread jank event detection principles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/apptask-timeout-guidelines#main-thread-timeout-detection).

When you install and start an application by clicking **Debug** in DevEco Studio, timeout detection for the current project is automatically disabled to prevent timeout detection from affecting the debugging process.

#### Custom Parameters

The **setEventConfig** API does not provide the capability to automatically stop stack sampling when a main thread jank event ends. Since API version 22, the **configEventPolicy** API is provided for this purpose.

#### setEventConfig

| API | Description |
| --- | --- |
| [setEventConfig(name: string, config: Record<string, ParamType>): Promise<void>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventseteventconfig15) | Sets parameters for main thread stack sampling. |

#### Parameters of setEventConfig

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| name | string | Yes | Name of the main thread jank event. Use the constant **hiappevent.event.MAIN_THREAD_JANK**. |
| config | Record<string, ParamType> | Yes | Configuration parameters for main thread jank stack sampling. |

The main thread jank stack sampling configuration parameters are defined as follows.

**log_type** is mandatory.

If **log_type** is **0** or **2**, do not set other parameters.

If **log_type** is **1**, all parameters must be set.

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| log_type | string | Yes | Type of **MAIN_THREAD_JANK** event logs to collect. **log_type=0**: Default value. When the main thread times out twice in a row within 150 ms to 450 ms, call stacks are collected. When the main thread timeout reaches 450 ms, traces are collected. **log_type=1**: Collect only call stacks. **log_type=2**: Collect only traces. |
| sample_interval | string | No | Main thread jank detection interval and sampling interval, in ms. Default value: **150**. Value range: [50, 500]. The system performs timeout detection based on the configured **sample_interval** and uses it as the interval for periodic task detection. |
| ignore_startup_time | string | No | Time during startup for which main thread jank detection is ignored, in seconds. Minimum value: **3**. Default value: **10**. No timeout detection is performed for a period after the thread starts. Some processes take a long time to start, and collecting complete timeout sampling stacks during that period is of limited value. Therefore, detection is skipped within the custom startup interval. |
| sample_count | string | No | Number of samplings for main thread jank. When the system detects that the task execution duration of the current main thread reaches the sampling threshold, it periodically collects stacks, once at each interval, for a total of **sample_count** times. Default value: **10**. Minimum value: **1**. The maximum value must be dynamically calculated together with the custom **sample_interval**. Formula: **sample_count <= (2500 / sample_interval - 4)**. |
| report_times_per_app | string | No | Number of reports for main thread jank stack sampling within the lifecycle of a PID for the same application. It can be configured only once within one lifecycle. Default value: **1**, unit: times. When **Developer options** is enabled, the range is [1, 3] per hour. When **Developer options** is disabled, the range is [1, 3] per day. |

1. **sample_count**:
  1. **2500** means that, according to the system rule, the time from detection to reporting of a main thread jank event cannot exceed 2.5 seconds (2500 ms). Therefore, the configured **sample_count** cannot exceed the maximum value calculated using the formula.
  2. **4** represents four sampling intervals reserved by the system: one interval from the timeout to the first detection, two intervals for the waiting and checks between the two fault-tolerance detections, and one interval for stack collection and reporting.
  3. Configure this parameter according to your scenario.
2. Parameter examples
  Import the modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hiAppEvent, hilog } from '@kit.PerformanceAnalysisKit';
  ```
  The following examples show **log_type** values **0**, **1**, and **2** for the **setEventConfig** API.
  1. **log_type=0**, used to sample stacks or traces.
    ```
    let params: Record<string, hiAppEvent.ParamType> = {
      'log_type': '0'
    };
    hiAppEvent.setEventConfig(hiAppEvent.event.MAIN_THREAD_JANK, params).then(() => {
      hilog.info(0x0000, 'hiAppEvent', `Setting default value successfully.`);
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'hiAppEvent', `Failed to set default value. Code: ${err.code}, message: ${err.message}`);
    });
    ```
  2. **log_type=1**, used to collect only call stacks.
    ```
    let params: Record<string, hiAppEvent.ParamType> = {
      'log_type': '1',
      'sample_interval': '100',
      'ignore_startup_time': '11',
      'sample_count': '21',
      'report_times_per_app': '3'
    };
    hiAppEvent.setEventConfig(hiAppEvent.event.MAIN_THREAD_JANK, params).then(() => {
      hilog.info(0x0000, 'hiAppEvent', `Successfully set sampling stack parameters.`);
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'hiAppEvent', `Failed to set sample stack value. Code: ${err.code}, message: ${err.message}`);
    });
    ```
  3. **log_type=2**, used to collect only traces.
    ```
    let params: Record<string, hiAppEvent.ParamType> = {
      'log_type': '2'
    };
    hiAppEvent.setEventConfig(hiAppEvent.event.MAIN_THREAD_JANK, params).then(() => {
      hilog.info(0x0000, 'hiAppEvent', `Set to only collect trace successfully.`);
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'hiAppEvent', `Failed to set only collect trace. Code: ${err.code}, message: ${err.message}`);
    });
    ```

#### configEventPolicy

| API | Description |
| --- | --- |
| [configEventPolicy(policy: EventPolicy): Promise<void>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventconfigeventpolicy22) | Sets parameters for main thread stack sampling and supports automatically stopping sampling when jank ends. |

#### Parameters of configEventPolicy

You can use the HiAppEvent APIs described above to configure stack sampling parameters in [EventPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#eventpolicy22).

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mainThreadJankPolicy | [MainThreadJankPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#mainthreadjankpolicy22) | No | Yes | Configuration policy for main thread jank events. |

**Examples**

Import the modules.

```
import { BusinessError } from '@kit.BasicServicesKit';
import { hiAppEvent, hilog } from '@kit.PerformanceAnalysisKit';
```

The following examples show **logType** values **0**, **1**, and **2** for the **configEventPolicy** API.

1. **logType=0**, used to sample stacks or traces. Only **autoStopSampling** needs to be configured. Default values are used for other parameters.
  ```
  let policy: hiAppEvent.EventPolicy = {
    'mainThreadJankPolicy' : {
      'logType': 0, // Type of logs to collect.
      'autoStopSampling': true // Stop sampling when jank ends.
    }
  };
  hiAppEvent.configEventPolicy(policy).then(() => {
    hilog.info(0x0000, 'hiAppEvent', `Setting default value successfully.`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'hiAppEvent', `Failed to set default value. Code: ${err.code}, message: ${err.message}`);
  });
  ```
2. **logType=1**, used to collect only call stacks. The threshold for triggering detection is user-defined.
  ```
  let policy: hiAppEvent.EventPolicy = {
    'mainThreadJankPolicy' : {
      'logType': 1, // Type of logs to collect.
      'sampleInterval': 70, // Detection threshold and stack sampling interval.
      'ignoreStartupTime': 11, // Time during startup for which main thread jank detection is ignored.
      'sampleCount': 20, // Number of main thread jank samplings.
      'reportTimesPerApp': 3, // Number of main thread jank sampling reports.
      'autoStopSampling': true // Stop sampling when jank ends.
    }
  };
  hiAppEvent.configEventPolicy(policy).then(() => {
    hilog.info(0x0000, 'hiAppEvent', `Successfully set sampling stack parameters.`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'hiAppEvent', `Failed to set sample stack value. Code: ${err.code}, message: ${err.message}`);
  });
  ```
3. **logType=2**, used to collect only traces. Other parameters do not take effect and do not need to be set.
  ```
  let policy: hiAppEvent.EventPolicy = {
    'mainThreadJankPolicy' : {
      'logType': 2 // Type of logs to collect.
    }
  };
  hiAppEvent.configEventPolicy(policy).then(() => {
    hilog.info(0x0000, 'hiAppEvent', `Set to only collect trace successfully.`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'hiAppEvent', `Failed to set only collect trace. Code: ${err.code}, message: ${err.message}`);
  });
  ```

#### OH_HiAppEvent_SetEventConfig

| API | Description |
| --- | --- |
| [int OH_HiAppEvent_SetEventConfig(const char* name, HiAppEvent_Config* config)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h#oh_hiappevent_seteventconfig) | Sets parameters for main thread stack sampling. |

#### Parameters of OH_HiAppEvent_SetEventConfig

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| name | const char* | Yes | Name of the main thread jank event. The predefined macro can be **EVENT_MAIN_THREAD_JANK** or **EVENT_MAIN_THREAD_JANK_V2**. |
| config | HiAppEvent_Config* | Yes | Configuration parameters for main thread jank stack sampling. You can use [OH_HiAppEvent_SetConfigItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hiappevent-h#oh_hiappevent_setconfigitem) to set items in **config**. |

**name** = **EVENT_MAIN_THREAD_JANK**

This API does not provide the capability to automatically stop stack sampling when a main thread jank event ends. Configure **config** as follows.

**MAIN_THREAD_JANK_PARAM_LOG_TYPE** is mandatory.

When **MAIN_THREAD_JANK_PARAM_LOG_TYPE** is **"0"** or **"2"**, no other configuration items are required.

When **MAIN_THREAD_JANK_PARAM_LOG_TYPE** is **"1"**, all configuration items must be set.

All configuration item values are string literals or character pointers that can be converted to integers.

For API version 21 and earlier, only related strings can be used as configuration item names.

For API version 22 and later, configuration item names can use predefined macros and related strings. Using macros is recommended to avoid unexpected results caused by manually written strings.

The following value ranges are described based on the converted variable types.

| Item | Type | Mandatory | Description |
| --- | --- | --- | --- |
| Macro: **MAIN_THREAD_JANK_PARAM_LOG_TYPE** String: **log_type** | const char* | Yes | Type of logs to collect. **"0"**: Default value. When the main thread times out twice in a row within 150 ms to 450 ms, call stacks are collected. When the main thread timeout reaches 450 ms, traces are collected. **"1"**: Collect only call stacks. **"2"**: Collect only traces. |
| Macro: **MAIN_THREAD_JANK_PARAM_SAMPLE_INTERVAL** String: **sample_interval** | const char* | No | Main thread jank detection interval and sampling interval, in ms. Default value: **150**. Value range: [50, 500]. The system performs timeout detection based on the configured **MAIN_THREAD_JANK_PARAM_SAMPLE_INTERVAL** and uses that value as the interval for periodic task detection. |
| Macro: **MAIN_THREAD_JANK_PARAM_IGNORE_STARTUP_TIME** String: **ignore_startup_time** | const char* | No | Time during startup for which main thread jank detection is ignored, in seconds. Minimum value: **3**. Default value: **10**. No timeout detection is performed for a period after the thread starts. Some processes take a long time to start, and collecting complete timeout sampling stacks during that period is of limited value. Therefore, detection is skipped within the custom startup interval. |
| Macro: **MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT** String: **sample_count** | const char* | No | Number of samplings for main thread jank. When the system detects that the task execution duration of the current main thread reaches the sampling threshold, it periodically collects stacks, once at each interval, for a total of **MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT** times. Default value: **10**. Minimum value: **1**. The maximum value must be dynamically calculated together with the custom **MAIN_THREAD_JANK_PARAM_SAMPLE_INTERVAL**. Formula: **MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT <= (2500 / MAIN_THREAD_JANK_PARAM_SAMPLE_INTERVAL - 4)**. |
| Macro: **MAIN_THREAD_JANK_PARAM_REPORT_TIMES_PER_APP** String: **report_times_per_app** | const char* | No | Number of reports for main thread jank stack sampling within the lifecycle of a PID for the same application. It can be configured only once within one lifecycle. Default value: **1**, unit: times. When **Developer options** is enabled, the range is [1, 3] per hour. When **Developer options** is disabled, the range is [1, 3] per day. |

1. **MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT**:
  1. **2500** means that, according to the system rule, the time from detection to reporting of a main thread jank event cannot exceed 2.5 seconds (2500 ms). Therefore, the configured value of **MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT** cannot exceed the maximum value calculated using the formula.
  2. **4** represents four sampling intervals reserved by the system: one interval from the timeout to the first detection, two intervals for the waiting and checks between the two fault-tolerance detections, and one interval for stack collection and reporting.
  3. Configure this parameter according to your scenario.
2. Parameter examples
  Include the header files.
  ```
  #include "napi/native_api.h"
  // ...
  #include "hiappevent/hiappevent.h"
  // ...
  #include "hilog/log.h"
  
  #undef LOG_TAG
  #define LOG_TAG "testTag"
  ```
  The following examples show **MAIN_THREAD_JANK_PARAM_LOG_TYPE** values **"0"**, **"1"**, and **"2"** in **config** for the **OH_HiAppEvent_SetEventConfig** API.
  1. **MAIN_THREAD_JANK_PARAM_LOG_TYPE="0"**, used to sample stacks or traces.
    ```
    HiAppEvent_Config* config = OH_HiAppEvent_CreateConfig();
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_LOG_TYPE, "0");
    int ret = OH_HiAppEvent_SetEventConfig(EVENT_MAIN_THREAD_JANK, config);
    if (ret == HIAPPEVENT_SUCCESS) {
        OH_LOG_INFO(LogType::LOG_APP, "Setting default value successfully.");
    }
    if (config != nullptr) {
        OH_HiAppEvent_DestroyConfig(config);
    }
    ```
  2. **MAIN_THREAD_JANK_PARAM_LOG_TYPE="1"**, used to collect only call stacks.
    ```
    HiAppEvent_Config* config = OH_HiAppEvent_CreateConfig();
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_LOG_TYPE, "1");
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_SAMPLE_INTERVAL, "100");
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_IGNORE_STARTUP_TIME, "11");
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT, "21");
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_REPORT_TIMES_PER_APP, "3");
    
    int ret = OH_HiAppEvent_SetEventConfig(EVENT_MAIN_THREAD_JANK, config);
    if (ret == HIAPPEVENT_SUCCESS) {
        OH_LOG_INFO(LogType::LOG_APP, "Successfully set sampling stack parameters.");
    }
    if (config != nullptr) {
        OH_HiAppEvent_DestroyConfig(config);
    }
    ```
  3. **MAIN_THREAD_JANK_PARAM_LOG_TYPE="2"**, used to collect only traces.
    ```
    HiAppEvent_Config* config = OH_HiAppEvent_CreateConfig();
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_LOG_TYPE, "2");
    
    int ret = OH_HiAppEvent_SetEventConfig(EVENT_MAIN_THREAD_JANK, config);
    if (ret == HIAPPEVENT_SUCCESS) {
        OH_LOG_INFO(LogType::LOG_APP, "Set to only collect trace successfully");
    }
    if (config != nullptr) {
        OH_HiAppEvent_DestroyConfig(config);
    }
    ```

**name** = **EVENT_MAIN_THREAD_JANK_V2**

Since API version 22, **name** can be **EVENT_MAIN_THREAD_JANK_V2**. In this case, the API supports automatically stopping stack sampling when a main thread jank event ends. Configure **config** as follows.

Configuration item names are related predefined macros.

All configuration items in **config** are optional. If they are not configured or are empty, default values are used.

When **MAIN_THREAD_JANK_PARAM_LOG_TYPE** is **"0"**, only **MAIN_THREAD_JANK_PARAM_AUTO_STOP_SAMPLING** needs to be set. Default values are used for other configuration items.

When **MAIN_THREAD_JANK_PARAM_LOG_TYPE** is **"2"**, other configuration items do not take effect and do not need to be set.

If **MAIN_THREAD_JANK_PARAM_AUTO_STOP_SAMPLING** is **"true"** or **"false"**, it is converted to the Boolean type. Values of other configuration items are string literals or character pointers that can be converted to integers.

The following value ranges are described based on the converted variable types.

| Item | Type | Mandatory | Description |
| --- | --- | --- | --- |
| MAIN_THREAD_JANK_PARAM_LOG_TYPE | const char* | No | Type of logs to collect. **"0"**: Default value. When the main thread times out twice in a row within 150 ms to 450 ms, call stacks are collected. When the main thread timeout reaches 450 ms, traces are collected. **"1"**: Collect only call stacks. **"2"**: Collect only traces. |
| MAIN_THREAD_JANK_PARAM_SAMPLE_INTERVAL | const char* | No | Main thread jank detection interval and sampling interval, in ms. Default value: **150**. Value range: [50, 500]. The system performs timeout detection based on the configured **MAIN_THREAD_JANK_PARAM_SAMPLE_INTERVAL** and uses that value as the interval for periodic task detection. |
| MAIN_THREAD_JANK_PARAM_IGNORE_STARTUP_TIME | const char* | No | Time during startup for which main thread jank detection is ignored, in seconds. Minimum value: **3**. Default value: **10**. No timeout detection is performed for a period after the thread starts. Some processes take a long time to start, and collecting complete timeout sampling stacks during that period is of limited value. Therefore, detection is skipped within the custom startup interval. |
| MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT | const char* | No | Number of samplings for main thread jank. When the system detects that the task execution duration of the current main thread reaches the sampling threshold and exceeds the sampling limit, it starts periodically collecting stacks, once at each interval, for a total of **MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT** times. Default value: **10**. Minimum value: **1**. The maximum value must be dynamically calculated together with the custom **MAIN_THREAD_JANK_PARAM_SAMPLE_INTERVAL**. Formula: **MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT <= (2500 / MAIN_THREAD_JANK_PARAM_SAMPLE_INTERVAL - 4)**. |
| MAIN_THREAD_JANK_PARAM_REPORT_TIMES_PER_APP | const char* | No | Number of reports for main thread jank stack sampling within the lifecycle of a PID for the same application. It can be configured only once within one lifecycle. Default value: **1**, unit: times. When **Developer options** is enabled, the range is [1, 3] per hour. When **Developer options** is disabled, the range is [1, 3] per day. |
| MAIN_THREAD_JANK_PARAM_AUTO_STOP_SAMPLING | const char* | No | Whether to automatically stop main thread stack sampling when a main thread jank event ends. **true**: Sampling stops when jank ends or when the configured sampling count is reached. **false**: Sampling stops only when the configured sampling count is reached. Default value: **false**. |

1. **MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT**:
  1. **2500** means that, according to the system rule, the time from detection to reporting of a main thread jank event cannot exceed 2.5 seconds (2500 ms). Therefore, the configured value of **MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT** cannot exceed the maximum value calculated using the formula.
  2. **4** represents four sampling intervals reserved by the system: one interval from the timeout to the first detection, two intervals for the waiting and checks between the two fault-tolerance detections, and one interval for stack collection and reporting.
  3. Configure this parameter according to your scenario.
2. Parameter examples
  Include the header files.
  ```
  #include "napi/native_api.h"
  // ...
  #include "hiappevent/hiappevent.h"
  // ...
  #include "hilog/log.h"
  
  #undef LOG_TAG
  #define LOG_TAG "testTag"
  ```
  The following examples show **MAIN_THREAD_JANK_PARAM_LOG_TYPE** values **"0"**, **"1"**, and **"2"** in **config** for the **OH_HiAppEvent_SetEventConfig** API.
  1. **MAIN_THREAD_JANK_PARAM_LOG_TYPE="0"**, used to sample stacks or traces.
    ```
    HiAppEvent_Config* config = OH_HiAppEvent_CreateConfig();
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_LOG_TYPE, "0");
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_AUTO_STOP_SAMPLING, "true");
    int ret = OH_HiAppEvent_SetEventConfig(EVENT_MAIN_THREAD_JANK_V2, config);
    if (ret == HIAPPEVENT_SUCCESS) {
        OH_LOG_INFO(LogType::LOG_APP, "Setting default value successfully.");
    }
    if (config != nullptr) {
        OH_HiAppEvent_DestroyConfig(config);
    }
    ```
  2. **MAIN_THREAD_JANK_PARAM_LOG_TYPE="1"**, used to collect only call stacks.
    ```
    HiAppEvent_Config* config = OH_HiAppEvent_CreateConfig();
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_LOG_TYPE, "1");
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_SAMPLE_INTERVAL, "100");
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_IGNORE_STARTUP_TIME, "11");
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_SAMPLE_COUNT, "21");
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_REPORT_TIMES_PER_APP, "3");
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_AUTO_STOP_SAMPLING, "true");
    
    int ret = OH_HiAppEvent_SetEventConfig(EVENT_MAIN_THREAD_JANK_V2, config);
    if (ret == HIAPPEVENT_SUCCESS) {
        OH_LOG_INFO(LogType::LOG_APP, "Successfully set sampling stack parameters.");
    }
    if (config != nullptr) {
        OH_HiAppEvent_DestroyConfig(config);
    }
    ```
  3. **MAIN_THREAD_JANK_PARAM_LOG_TYPE="2"**, used to collect only traces.
    ```
    HiAppEvent_Config* config = OH_HiAppEvent_CreateConfig();
    OH_HiAppEvent_SetConfigItem(config, MAIN_THREAD_JANK_PARAM_LOG_TYPE, "2");
    
    int ret = OH_HiAppEvent_SetEventConfig(EVENT_MAIN_THREAD_JANK_V2, config);
    if (ret == HIAPPEVENT_SUCCESS) {
        OH_LOG_INFO(LogType::LOG_APP, "Set to only collect trace successfully");
    }
    if (config != nullptr) {
        OH_HiAppEvent_DestroyConfig(config);
    }
    ```

#### Event Fields

| Name | Type | Description |
| --- | --- | --- |
| time | number | Time when the event is triggered, in ms. |
| bundle_version | string | Application version. |
| bundle_name | string | Application name. |
| pid | number | Process ID of the application. |
| uid | number | User ID of the application. |
| begin_time | number | Start time of the main thread task. |
| end_time | number | End time of the main thread task. |
| external_log | string[] | Path of the main thread jank log file. **To prevent new log files from failing to be written because the directory storage exceeds the limit (see log_over_limit), delete the log files promptly after they are processed.** |
| log_over_limit | boolean | Whether the total size of generated main thread jank log files and existing log files exceeds the upper limit of 10 MB. The value **true** indicates that the limit is exceeded and log writing fails. The value **false** indicates that the limit is not exceeded. |
| app_start_jiffies_time | number | When developers obtain a main thread jank event, this field indicates the task start time. **If stack sampling is triggered, the start time information is printed.** |
| heaviest_stack | string | Call stack information printed multiple times in the generated main thread jank log file. **If stack sampling is triggered, repeatedly printed call stack information is included.** |
