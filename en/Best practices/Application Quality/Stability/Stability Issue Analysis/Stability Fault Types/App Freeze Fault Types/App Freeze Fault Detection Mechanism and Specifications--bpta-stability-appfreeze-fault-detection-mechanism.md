---
title: "App Freeze Fault Detection Mechanism and Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-appfreeze-fault-detection-mechanism
fileName: bpta-stability-appfreeze-fault-detection-mechanism
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > App Freeze Fault Types"
updated: "2026-11-23 13:53:41"
---
# App Freeze Fault Detection Mechanism and Specifications

#### Overview

App freeze means that an app does not respond to user operations (for example, clicking) for a specified period of time. In this case, the system detects AppFreeze faults and generates AppFreeze logs for fault analysis.

#### Fault Detection Mechanism

App freeze detection is performed based on the main thread task queue, user input event, and UIAbility lifecycle. Timeouts are determined based on the preset time threshold for each dimension. Once a timeout is triggered, the system enters the app freeze troubleshooting process, which includes information collection, event generation and reporting, and distribution of the app freeze event to the registered subscribers in the app process. In addition, to ensure that the app can be restored, the system forcibly terminates the app process.

App freeze detection events and descriptions:

| Event Type | Description | Fault Type |
| --- | --- | --- |
| THREAD_BLOCK_3S | App freeze alarm event, which is triggered when the main thread of the app executes a task for more than 3 seconds. **Note**: This type is supported since API version 26.0.0. | [THREAD_BLOCK_6S App Main Thread Freeze Timeout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#thread_block_6s-app-main-thread-freeze-timeout) |
| THREAD_BLOCK_6S | App freeze event, which is triggered when the main thread of the app executes a task for more than 6 seconds. | [THREAD_BLOCK_6S App Main Thread Freeze Timeout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#thread_block_6s-app-main-thread-freeze-timeout) |
| APP_INPUT_BLOCK | App freeze event, which is triggered when the user input response times out. | [APP_INPUT_BLOCK User Input Response Timeout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#app_input_block-user-input-response-timeout) |
| LIFECYCLE_HALF_TIMEOUT | App freeze alarm event, which is triggered when app freeze exceeds half of the lifecycle threshold during UIAbility lifecycle switching. **Note**: This type is supported since API version 26.0.0. | [LIFECYCLE_TIMEOUT Lifecycle Switch Timeout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#lifecycle_timeout-lifecycle-switch-timeout) |
| LIFECYCLE_TIMEOUT | App freeze event, which is triggered when UIAbility lifecycle switching times out. **Note**: This type is supported since API version 26.0.0. | [LIFECYCLE_TIMEOUT Lifecycle Switch Timeout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#lifecycle_timeout-lifecycle-switch-timeout) |

Based on the causes of app freeze, the system classifies app freeze into four types of level-2 root causes and 17 types of level-3 root causes, as described in the following table.

| Level-1 Root Cause | Level-2 Root Cause | Level-3 Root Cause |
| --- | --- | --- |
| App freeze | Main thread blocking | [Lock Waiting](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-block#section138261239153915) |
| [Synchronous Binder API Call Blocking](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-block#section715018255107) |  |  |
| [Full Binder Thread on the Peer End](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-block#section46121838121717) |  |  |
| [Synchronous Time-Consuming I/O Operations](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-block#section128357941815) |  |  |
| [Long-Time GCs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-block#section192572721819) |  |  |
| [Long-Time Memory Snapshot Capturing](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-block#section763875871819) |  |  |
| [Time-Consuming Operations](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-block#section1137920772012) |  |  |
| Main thread busy | [Frequent Lock Waiting](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-busy#section15741142111511) |  |
| [Frequent Binder API Calls](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-busy#section1249193810202) |  |  |
| [Frequent I/O Operations](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-busy#section711018112112) |  |  |
| [Frequent UI Operations](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-busy#section6164181919215) |  |  |
| [Frequent Execution of Specific Services](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-busy#section5769184718215) |  |  |
| [Time-Consuming Operations](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-busy#section9745134227) |  |  |
| ArkWeb GPU process suspension | [I/O Blocking](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkweb-gpu-freeze#section119813221081) |  |
| [Lock Waiting](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkweb-gpu-freeze#section156717367109) |  |  |
| ArkWeb Render process suspension | [Thread Execution Busy](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkweb-render-freeze#section5119151212336) |  |
| [Time-Consuming JS Execution](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkweb-render-freeze#section7907171716331) |  |  |

#### Log Specifications

After app freeze occurs in HarmonyOS, the collected freeze information is used to generate an app freeze log. The log contains structured fields such as basic process information, stack information, peer information, CPU information, and memory information. For details, see [Log Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#log-specifications).

Mastering log specifications is the prerequisite for locating faults. You need to be familiar with the semantics of each field so that you can quickly locate faults from key log segments.

#### How to Obtain Logs

HarmonyOS provides multiple methods for obtaining app freeze logs, including those in the development and O&M states. You can select a method based on the current development phase. For details, see [Obtaining Logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cppcrash-guidelines#obtaining-logs).

#### Subscribing to App Freeze Events

For details, see [Application Freeze Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-freeze-events).

#### Clustering Rules

For details, see [AppFreeze Clustering](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines#appfreeze-clustering).
