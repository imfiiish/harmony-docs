---
title: "hicollie.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h
fileName: capi-hicollie-h
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > C API > Header Files"
updated: "2026-12-02 12:02:28"
---
# hicollie.h

#### Overview

The HiCollie module provides the capability to detect stuck and jank of service threads, and report stuck events.

**File to include**: <hicollie/hicollie.h>

**Library**: libohhicollie.so

**System capability**: SystemCapability.HiviewDFX.HiCollie

**Since**: 12

**Related module**: [HiCollie](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [HiCollie_DetectionParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-hicollie-detectionparam) | HiCollie_DetectionParam | Defines the parameters related to detecting service thread jank, which can be used in scenarios such as application thread jank detection and analysis. Note that this is supported from API version 12 onward. |
| [HiCollie_SetTimerParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-hicollie-settimerparam) | HiCollie_SetTimerParam | Defines the input parameters of the **OH_HiCollie_SetTimer** function, which are used to set the name of the timer monitoring task, the task timeout threshold, the timeout callback function, and the execution action flag. Use case: applicable to scenarios where task execution time needs to be monitored, helping developers monitor and handle task timeout issues. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [HiCollie_ErrorCode](#hicollie_errorcode) | HiCollie_ErrorCode | Enumerates the error codes used in the HiCollie module. |
| [HiCollie_Flag](#hicollie_flag) | HiCollie_Flag | Enumerates the actions to be performed when a function times out. |
| [OH_HiCollie_Freeze_Type](#oh_hicollie_freeze_type) | OH_HiCollie_Freeze_Type | Enumerates the freeze types returned by **FreezeCallback**. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_HiCollie_Task)(void)](#oh_hicollie_task) | OH_HiCollie_Task | Checks whether a service thread is stuck. This function is called by HiCollie every 3 seconds in a service thread. For example, this function can be used to send a message to a service thread and set a flag after the service thread receives the message. Then the flag is checked to determine whether the service thread is stuck. |
| [typedef void (*OH_HiCollie_BeginFunc)(const char* eventName)](#oh_hicollie_beginfunc) | OH_HiCollie_BeginFunc | Records the start time when a service thread begins event handling in the jank event detection. HiCollie checks the execution time of the event. If the time exceeds the preset threshold, a jank event is reported. This function is inserted before each event is handled and is used together with [OH_HiCollie_EndFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_endfunc). |
| [typedef void (*OH_HiCollie_EndFunc)(const char* eventName)](#oh_hicollie_endfunc) | OH_HiCollie_EndFunc | Records the end time when a service thread finishes event handling and checks whether the service thread is janky in handling the event. HiCollie checks the execution time of the event. If the time exceeds the preset threshold, a jank event is reported. This function is inserted after each event is handled and is used together with [OH_HiCollie_BeginFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_beginfunc). |
| [HiCollie_ErrorCode OH_HiCollie_Init_StuckDetection(OH_HiCollie_Task task)](#oh_hicollie_init_stuckdetection) | - | Registers a periodic detection task for the stuck event of a registered application's service thread. HiCollie periodically invokes the user-implemented callback function in the service thread to check whether the service thread can respond normally, thereby determining whether the thread is stuck. The user implements the callback function to periodically detect the stuck event of the service thread. **Note:** - Default detection time: a **BUSSINESS_THREAD_BLOCK_3S** alarm event is reported at 3s, and a **BUSSINESS_THREAD_BLOCK_6S** stuck event is reported at 6s. - This API uses the default detection times of 3s and 6s. To customize the detection time, use the **OH_HiCollie_Init_StuckDetectionWithTimeout** API. - This API can be called only in a non-main thread. |
| [HiCollie_ErrorCode OH_HiCollie_Init_StuckDetectionWithTimeout(OH_HiCollie_Task task, uint32_t stuckTimeout)](#oh_hicollie_init_stuckdetectionwithtimeout) | - | Registers a periodic detection task for the stuck event of a registered application's service thread. The user implements the callback function to periodically detect the stuck event of the service thread. Developers can set the stuck event detection time. The configurable range is [3, 15], in seconds. **Note:** - If the default detection times of 3s and 6s do not meet actual business requirements, use this API to customize the stuck event detection time; otherwise, use the **OH_HiCollie_Init_StuckDetection** API. - This API can be called only in a non-main thread. |
| [HiCollie_ErrorCode OH_HiCollie_Init_JankDetection(OH_HiCollie_BeginFunc* beginFunc, OH_HiCollie_EndFunc* endFunc, HiCollie_DetectionParam param)](#oh_hicollie_init_jankdetection) | - | Registers the callback functions for jank event detection of a registered application's service thread. The thread jank monitoring feature requires developers to implement two jank detection callback functions, which are placed before and after the service thread handles an event. As instrumentation functions, they monitor the execution of event handling by the service thread. **Note:** This API can be called only in a non-main thread. |
| [HiCollie_ErrorCode OH_HiCollie_Report(bool* isSixSecond)](#oh_hicollie_report) | - | Reports a stuck event of the application's service thread, generates a stuck fault log, and assists in locating application stuck issues. First call OH_HiCollie_Init_StuckDetection or **OH_HiCollie_Init_StuckDetectionWithTimeout** to initialize the detection task. If the task times out, call OH_HiCollie_Report to report the stuck event based on the business logic. **Note:** - This API can be called only in a non-main thread. - This API takes effect only for [release version applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-release-version). - This API does not take effect for [debug version applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-debug-version). |
| [HiCollie_ErrorCode OH_HiCollie_ReportInputBlock()](#oh_hicollie_reportinputblock) | - | Reports an input unresponsiveness event of the application, generates a stuck fault log, and assists in locating application stuck issues. On PCs or tablets, a dialog box is also displayed to prompt the user to continue waiting or close the application. On other devices, no dialog box is displayed. The following two methods are recommended for using this API. Method 1 (recommended): Use this API together with **OH_HiCollie_Report**, **OH_HiCollie_Init_StuckDetection**, or **OH_HiCollie_Init_StuckDetectionWithTimeout**. The service thread periodically detects its own stuck events through the preceding APIs. Call **OH_HiCollie_ReportInputBlock** only when the service thread is stuck and an input event (such as a screen tap, mouse click, or keyboard input) occurs. Method 2: The service thread can also detect its own stuck events without using **OH_HiCollie_Report**, **OH_HiCollie_Init_StuckDetection**, or **OH_HiCollie_Init_StuckDetectionWithTimeout**. In this case, the application calls **OH_HiCollie_ReportInputBlock** based on the stuck status of the service thread and the input event. **Note:** - This API can be used in the main thread. For example, an input event must first pass through the main thread before being encapsulated and passed to the service thread for processing. When the service thread is stuck, a status flag is maintained, and the main thread calls this API based on the stuck status flag of the service thread and the input event. - This API takes effect only for [release version applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-release-version). - This API does not take effect for [debug version applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-debug-version). |
| [typedef void (*OH_HiCollie_Callback)(void*)](#oh_hicollie_callback) | OH_HiCollie_Callback | Triggered when [OH_HiCollie_CancelTimer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_canceltimer) is not called within the custom task timeout period after [OH_HiCollie_SetTimer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_settimer) is called. |
| [HiCollie_ErrorCode OH_HiCollie_SetTimer(HiCollie_SetTimerParam param, int *id)](#oh_hicollie_settimer) | - | Registers a timer to detect whether the execution of a function or code block exceeds a custom duration. This API creates a timer. If **OH_HiCollie_CancelTimer** is not called to cancel the timer within the specified timeout duration, the callback function is triggered to execute the preset action. Use this API together with **OH_HiCollie_CancelTimer**, and call it before invoking a time-consuming function. |
| [void OH_HiCollie_CancelTimer(int id)](#oh_hicollie_canceltimer) | - | Cancels a timer based on the ID. This API is used together with the **OH_HiCollie_SetTimer** API. It must be used after the function or code block is executed. If a timer is not canceled within the custom time, a callback function is executed to generate fault logs for the specified timeout event. |
| [typedef size_t (*OH_HiCollie_FreezeCallback)(OH_HiCollie_Freeze_Type type, void* buffer, size_t size)](#oh_hicollie_freezecallback) | OH_HiCollie_FreezeCallback | Triggered for freeze events [OH_HiCollie_SetFreezeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_setfreezecallback). |
| [void* OH_HiCollie_SetFreezeCallback(OH_HiCollie_FreezeCallback callback)](#oh_hicollie_setfreezecallback) | - | Sets the freeze event callback in the system. The system calls this function when a freeze event occurs. |
| [HiCollie_ErrorCode OH_HiCollie_AssociateProcessReport(bool isFreezeEvent)](#oh_hicollie_associateprocessreport) | - | Reports a freeze event of a process. In this case, a **HiAppEvent** event of the **APP_HICOLLIE** type is generated. |

#### Enum Description

#### HiCollie_ErrorCode

```
enum HiCollie_ErrorCode
```

**Description**

Enumerates the error codes used in the HiCollie module.

**Since**: 12

| Enum Item | Description |
| --- | --- |
| HICOLLIE_SUCCESS = 0 | The operation is successful. |
| HICOLLIE_INVALID_ARGUMENT = 401 | The parameter is invalid. |
| HICOLLIE_WRONG_THREAD_CONTEXT = 29800001 | The API is called in the wrong thread. |
| HICOLLIE_REMOTE_FAILED = 29800002 | The remote call fails. |
| HICOLLIE_INVALID_TIMER_NAME = 29800003 | The timer name is invalid. **Since**: 18 |
| HICOLLIE_INVALID_TIMEOUT_VALUE = 29800004 | The function execution timeout value is invalid. **Since**: 18 |
| HICOLLIE_WRONG_PROCESS_CONTEXT = 29800005 | The process to be accessed is incorrect. **Since**: 18 |
| HICOLLIE_WRONG_TIMER_ID_OUTPUT_PARAM = 29800006 | The pointer used to save the returned timer ID is null. **Since**: 18 |
| OH_HICOLLIE_REACH_REPORT_LIMIT = 29800007 | The reporting frequency exceeds the limit. **Since**: 24 |

#### HiCollie_Flag

```
enum HiCollie_Flag
```

**Description**

Enumerates the actions to be performed when a function times out.

**Since**: 18

| Enum Item | Description |
| --- | --- |
| HICOLLIE_FLAG_DEFAULT = (~0) | Generates logs and recovers the function. This is the default action. |
| HICOLLIE_FLAG_NOOP = (0) | Executes only the callback. |
| HICOLLIE_FLAG_LOG = (1 << 0) | Generates logs. |
| HICOLLIE_FLAG_RECOVERY = (1 << 1) | Recovers the function. |

#### OH_HiCollie_Freeze_Type

```
enum OH_HiCollie_Freeze_Type
```

**Description**

Enumerates the freeze event types returned by **FreezeCallback**.

**Since**: 24

| Enum Item | Description |
| --- | --- |
| OH_THREAD_BLOCK_3S | The main thread times out for one cycle. |
| OH_THREAD_BLOCK_6S | The main thread times out for two cycles. |
| OH_LIFECYCLE_HALF_TIMEOUT | The Ability lifecycle times out for one cycle. |
| OH_LIFECYCLE_TIMEOUT | The Ability lifecycle times out for two cycles. |
| OH_APP_INPUT_BLOCK | The input event times out. |
| OH_BUSINESS_THREAD_BLOCK_3S | A 3S freeze event is reported through [OH_HiCollie_Report](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_report). |
| OH_BUSINESS_THREAD_BLOCK_6S | A 6S freeze event is reported through [OH_HiCollie_Report](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_report). |
| OH_BUSINESS_INPUT_BLOCK | A freeze event is reported through [OH_HiCollie_ReportInputBlock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_reportinputblock). |

#### Function Description

#### OH_HiCollie_Task()

```
typedef void (*OH_HiCollie_Task)(void)
```

**Description**

Checks whether a service thread is stuck.

This function is called by HiCollie every 3 seconds in a service thread.

For example, this function can be used to send a message to a service thread and set a flag after the service thread receives the message. Then the flag is checked to determine whether the service thread is stuck.

**Since**: 12

#### OH_HiCollie_BeginFunc()

```
typedef void (*OH_HiCollie_BeginFunc)(const char* eventName)
```

**Description**

In jank event detection, this function records the start time when a service thread begins event handling.

HiCollie checks the execution time of the event. If the time exceeds the preset threshold, a jank event is reported.

This function is inserted before each event is handled and is used together with [OH_HiCollie_EndFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_endfunc).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const char* eventName | Name of the event handled by the service thread, in string type. It is used to identify the unique name of the event and should be consistent with the name in [OH_HiCollie_EndFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_endfunc). |

#### OH_HiCollie_EndFunc()

```
typedef void (*OH_HiCollie_EndFunc)(const char* eventName)
```

**Description**

In jank event detection, this function records the end time when a service thread finishes event handling and checks whether the service thread is janky in handling the event.

HiCollie checks the execution time of the event. If the time exceeds the preset threshold, a jank event is reported.

This function is inserted after each event is handled and is used together with [OH_HiCollie_BeginFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_beginfunc).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const char* eventName | Name of the event handled by the service thread, in string type. It is used to identify the unique name of the event and should be consistent with the name in [OH_HiCollie_BeginFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_beginfunc). |

#### OH_HiCollie_Init_StuckDetection()

```
HiCollie_ErrorCode OH_HiCollie_Init_StuckDetection(OH_HiCollie_Task task)
```

**Description**

Registers a periodic detection task for the thread stuck event of a registered application. HiCollie periodically invokes the user-implemented callback function in the service thread to check whether the service thread can respond normally, thereby determining whether the thread is stuck.

The user implements the callback function to periodically detect the thread stuck event of the service thread.

- Default detection time: The **BUSSINESS_THREAD_BLOCK_3S** alarm event is reported at 3s, and the **BUSSINESS_THREAD_BLOCK_6S** stuck event is reported at 6s.
- This API uses the default detection time of 3s and 6s. To customize the detection time, use the **OH_HiCollie_Init_StuckDetectionWithTimeout** API.
- Use this API in non-main threads only.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_HiCollie_Task](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_task) task | A periodic detection task that is executed every 3 seconds to check whether a service thread is stuck. |

**Returns**

| Type | Description |
| --- | --- |
| [HiCollie_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) | HICOLLIE_SUCCESS 0 - Success. HICOLLIE_WRONG_THREAD_CONTEXT 29800001 - Wrong calling thread. This function can only be called in a non-main thread. |

#### OH_HiCollie_Init_StuckDetectionWithTimeout()

```
HiCollie_ErrorCode OH_HiCollie_Init_StuckDetectionWithTimeout(OH_HiCollie_Task task, uint32_t stuckTimeout)
```

**Description**

Registers a periodic detection task for the thread stuck event of a registered application. The user implements the callback function to periodically detect the thread stuck event of the service thread.

You can set the stuck event detection time. The settable range is [3, 15], in seconds.

- If the default detection time of 3s and 6s does not meet your actual service requirements, use this API to customize the stuck event detection time. Otherwise, use the **OH_HiCollie_Init_StuckDetection** API.
- Use this API in non-main threads only.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_HiCollie_Task](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_task) task | Periodic detection task that is executed every **stuckTimeout** time to check whether a service thread is stuck. |
| uint32_t stuckTimeout | Detection time for service thread stuck event. If a task runs longer than stuckTimeout, a stuck alarm event is reported; if a task runs longer than stuckTimeout * 2, a stuck event is reported. Unit: s. Specification: maximum 15s, minimum 3s. If the value exceeds the range, the API call fails. |

**Returns**

| Type | Description |
| --- | --- |
| [HiCollie_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) | HICOLLIE_SUCCESS 0 - Success. HICOLLIE_INVALID_ARGUMENT 401 - The stuck event detection time is set incorrectly. HICOLLIE_WRONG_THREAD_CONTEXT 29800001 - The calling thread is incorrect. This function can be called only in a non-main thread. |

#### OH_HiCollie_Init_JankDetection()

```
HiCollie_ErrorCode OH_HiCollie_Init_JankDetection(OH_HiCollie_BeginFunc* beginFunc, OH_HiCollie_EndFunc* endFunc, HiCollie_DetectionParam param)
```

**Description**

Registers the callback function for jank event detection of a registered application's service thread.

To monitor service thread jank, the developer needs to implement two jank detection callback functions, which are placed before and after the service thread handles an event. As instrumentation functions, they monitor the execution of the service thread's event handling.

Use this API in non-main threads only.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_HiCollie_BeginFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_beginfunc)* beginFunc | Callback function invoked before the service thread executes a task. Function pointer type. It must be called before the service thread handles each event to record the start time of event handling. |
| [OH_HiCollie_EndFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_endfunc)* endFunc | Callback function invoked after the service thread executes a task. Function pointer type. It must be called after the service thread handles each event to record the end time of event handling and check whether the service thread is janky when handling the event. |
| [HiCollie_DetectionParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-hicollie-detectionparam) param | Extended parameter for future use. |

**Returns**

| Type | Description |
| --- | --- |
| [HiCollie_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) | **HICOLLIE_SUCCESS** 0 - Success. **HICOLLIE_INVALID_ARGUMENT** 401 - Both the start function and the end function must have values or be empty; otherwise, this error value is returned. **HICOLLIE_WRONG_THREAD_CONTEXT** 29800001 - Calling thread error. This function can be called only in a non-main thread. |

#### OH_HiCollie_Report()

```
HiCollie_ErrorCode OH_HiCollie_Report(bool* isSixSecond)
```

**Description**

Reports the thread stuck event of a reporting application's service thread, generates a stuck fault log, and assists in locating application stuck issues.

First call **OH_HiCollie_Init_StuckDetection** or **OH_HiCollie_Init_StuckDetectionWithTimeout** to initialize the detection task.

If the task times out, call **OH_HiCollie_Report** based on the business logic to report the stuck event.

- This API can be called only in a non-main thread.
- This API takes effect only for [release version application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-release-version).
- This API does not take effect for [debug version application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-debug-version).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| bool* isSixSecond | Boolean pointer. The Boolean value it points to indicates the thread stuck duration. The value is **true** if the thread is stuck for 6 seconds, and **false** if it is stuck for 3 seconds. |

**Returns**

| Type | Description |
| --- | --- |
| [HiCollie_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) | HICOLLIE_SUCCESS 0 - Success. HICOLLIE_INVALID_ARGUMENT 401 - Both the start function and the end function must have values or be null; otherwise, this error value is returned. HICOLLIE_WRONG_THREAD_CONTEXT 29800001 - Wrong calling thread. This function can be called only in a non-main thread. HICOLLIE_REMOTE_FAILED 29800002 - Remote call error. Failed to request the IPC remote service. |

#### OH_HiCollie_ReportInputBlock()

```
HiCollie_ErrorCode OH_HiCollie_ReportInputBlock()
```

**Description**

Reports an application input unresponsive event and generates a stuck fault log to help locate application stuck issues.

On a PC or tablet, a dialog box is displayed, prompting the user to continue waiting or close the application; on other devices, no dialog box is displayed. The following two methods are recommended for using this API.

Method 1 (recommended):

Use this API together with **OH_HiCollie_Report**, **OH_HiCollie_Init_StuckDetection**, or **OH_HiCollie_Init_StuckDetectionWithTimeout**. The service thread periodically detects its own stuck events status through the preceding APIs.

Call **OH_HiCollie_ReportInputBlock** only when the service thread is stuck and an input event (such as a screen tap, mouse click, or keyboard input) occurs.

Method 2: The service thread can detect its own stuck events status without using **OH_HiCollie_Report**, **OH_HiCollie_Init_StuckDetection**, or **OH_HiCollie_Init_StuckDetectionWithTimeout**. In this case, the application calls **OH_HiCollie_ReportInputBlock** based on the service thread stuck status and the input event.

- This API can be used in the main thread. For example, an input event needs to be processed by the main thread before being encapsulated and passed to the service thread for processing. When the service thread is stuck, a status flag is maintained, and the main thread calls this API based on the service thread freeze status flag and the input event.
- This API takes effect only for [release version application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-release-version).
- This API does not take effect for [debug version application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#applications-of-the-debug-version).

**Since**: 24

**Returns**

| Type | Description |
| --- | --- |
| [HiCollie_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) | HICOLLIE_SUCCESS 0 - Success. HICOLLIE_REMOTE_FAILED 29800002 - Remote call error. Failed to request the IPC remote service. |

#### OH_HiCollie_Callback()

```
typedef void (*OH_HiCollie_Callback)(void*)
```

**Description**

Triggered when [OH_HiCollie_CancelTimer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_canceltimer) is not called within the custom task timeout period after [OH_HiCollie_SetTimer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_settimer) is called.

**Since**: 18

#### OH_HiCollie_SetTimer()

```
HiCollie_ErrorCode OH_HiCollie_SetTimer(HiCollie_SetTimerParam param, int *id)
```

**Description**

Registers a timer to detect whether the execution of a function or code block exceeds a custom duration.

This API creates a timer. If **OH_HiCollie_CancelTimer** is not called to cancel the timer within the specified timeout duration, the callback function is triggered to execute the preset action.

Use this API together with **OH_HiCollie_CancelTimer**, and call it before invoking a time-consuming function.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [HiCollie_SetTimerParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-hicollie-settimerparam) param | Timer configuration parameter, of the structure type. This API is used to define configuration information such as the timer name, timeout duration, and callback function. For details about the API, see [HiCollie_SetTimerParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-hicollie-settimerparam). |
| int *id | Pointer to the returned timer ID, which should not be NULL. |

**Returns**

| Type | Description |
| --- | --- |
| [HiCollie_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) | [HICOLLIE_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) 0 - Success. [HICOLLIE_INVALID_TIMER_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) 29800003 - Invalid timer name. It must not be NULL or an empty string. [HICOLLIE_INVALID_TIMEOUT_VALUE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) 29800004 - Invalid timeout value. [HICOLLIE_WRONG_PROCESS_CONTEXT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) 29800005 - Invalid process context for detection access. This API cannot be called in the appspawn or nativespawn process. [HICOLLIE_WRONG_TIMER_ID_OUTPUT_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) 29800006 - Pointer used to save the returned timer ID. It must not be NULL. |

#### OH_HiCollie_CancelTimer()

```
void OH_HiCollie_CancelTimer(int id)
```

**Description**

Cancels a timer based on the ID.

This API is used together with the **OH_HiCollie_SetTimer** API. It must be used after the function or code block is executed.

If a timer is not canceled within the custom time, a callback function is executed to generate fault logs for the specified timeout event.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| int id | Timer ID updated after the [OH_HiCollie_SetTimer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_settimer) function is executed. |

#### OH_HiCollie_FreezeCallback()

```
typedef size_t (*OH_HiCollie_FreezeCallback)(OH_HiCollie_Freeze_Type type, void* buffer, size_t size)
```

**Description**

Triggered for freeze events. This callback is set by [OH_HiCollie_SetFreezeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_setfreezecallback).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| OH_HiCollie_Freeze_Type type | Freeze event type. For details, see [OH_HiCollie_Freeze_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_freeze_type). |
| void* buffer | System-provided log buffer, a byte array pointer. Used to write custom log information in the freeze callback. The written content is migrated to the APP_FREEZE or APP_HICOLLIE event. Data must be written in byte array format. |
| size_t size | Available buffer size, with a maximum of 64 KB. Exceeding the limit may cause the application to crash. |

**Returns**

| Type | Description |
| --- | --- |
| size_t | Size of the used buffer, in bytes. |

If the return value exceeds 64 KB, the log content may be empty.

#### OH_HiCollie_SetFreezeCallback()

```
void* OH_HiCollie_SetFreezeCallback(OH_HiCollie_FreezeCallback callback)
```

**Description**

Sets the freeze event callback in the system. The system calls this function when a freeze event occurs.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [OH_HiCollie_FreezeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#oh_hicollie_freezecallback) callback | Callback function. |

**Returns**

| Type | Description |
| --- | --- |
| void* | Callback function previously set for this process. Returns NULL if this is the first call. |

#### OH_HiCollie_AssociateProcessReport()

```
HiCollie_ErrorCode OH_HiCollie_AssociateProcessReport(bool isFreezeEvent)
```

**Description**

Reports a freeze event of a process. In this case, a **HiAppEvent** event of the **APP_HICOLLIE** type is generated.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| bool isFreezeEvent | Type of the reported event. **true**: A 6s freeze event. **false**: A 3s freeze event. |

**BUSINESS_THREAD_BLOCK_3S** and **BUSINESS_THREAD_BLOCK_6S** are equivalent to **BUSSINESS_THREAD_BLOCK_3S** and **BUSSINESS_THREAD_BLOCK_6S**, respectively.

**Returns**

| Type | Description |
| --- | --- |
| [HiCollie_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hicollie-h#hicollie_errorcode) | HICOLLIE_SUCCESS 0 - Success. OH_HICOLLIE_REACH_REPORT_LIMIT: 29800007 - Reporting frequency is too high. |

The event can be reported only once within 1 minute.
