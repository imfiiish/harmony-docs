---
title: "Introduction to High CPU Load Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-cpu-usage-high-event
fileName: hiappevent-watcher-cpu-usage-high-event
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > High CPU Load Event"
updated: "2026-12-02 11:53:34"
---
# Introduction to High CPU Load Events

#### Overview

High CPU load events occur when the CPU usage of the application-related processes exceeds the system threshold, resulting in overheating.

High CPU load events are classified into the following types:

1. High foreground CPU load: The average application load is greater than 30% within 5 minutes.
2. High background CPU load: The average application load is greater than 10% within 5 minutes.
3. High thread CPU usage: The average CPU usage of a single thread is greater than 70% in 1 minute.

For details about how to use the HiAppEvent APIs to subscribe to high CPU load events, see the following topic. Currently, only the ArkTS APIs are provided.

- Subscribing to the CPU High Load Event (ArkTS)

HiAppEvent cannot be used to subscribe to CPU high-load events in the [application twin scenario](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone) or meta service scenario. Since API version 22, HiAppEvent can be used to subscribe to CPU high-load events in the [input method application scenario](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inputmethod-application-guide).

#### Detection Principles

For details about the principles of high CPU load event detection, see section Power Consumption Detection.

#### Custom Parameters

**configEventPolicy** API description

| Name | Description |
| --- | --- |
| configEventPolicy(policy: EventPolicy): Promise<void> | Custom configuration parameter policy of an event. Note: This API is supported since API version 22. |

**configEventPolicy** parameter settings

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| policy | [EventPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#eventpolicy22) | Yes | System event configuration policy. |

**EventPolicy** parameter settings

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| CpuUsageHighPolicy | [CpuUsageHighPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#cpuusagehighpolicy22) | No | Yes | Configuration policy for the high CPU usage event. |

#### Event Fields

params

| Name | Type | Description |
| --- | --- | --- |
| time | number | Event timestamp, in milliseconds. |
| bundle_version | string | Application version. |
| bundle_name | string | App name. |
| foreground | boolean | Whether the application is in the foreground. The value **true** indicates that the application is in the foreground, and **false** indicates the opposite. |
| usage | number | Average single-core CPU usage. Value range: [0,100]. Unit:%. |
| begin_time | number | Collection start time, in milliseconds. |
| end_time | number | Collection end time, in milliseconds. |
| fault_type | number | Fault type (supported since API version 20). **- 1**: The foreground CPU is overloaded. **- 2**: The background CPU is overloaded. **- 3**: The thread CPU is overloaded. |
| external_log | string[] | Fault log file path. The log file name is in the format of **CPU_USAGE_HIGH_Time_Digit.log**. **To write new log files into the directory successfully, delete the log files after they are processed to prevent the directory space usage from exceeding the threshold.** |
| log_over_limit | boolean | Whether the size of generated fault log files and existing log files exceeds the upper limit (5 MB). The value **true** indicates that the upper limit is exceeded and logs fail to be written. The value **false** indicates that the upper limit is not exceeded. |
| threads | object[] | Thread information. The value depends on the fault type. - High foreground CPU usage: top 5 threads - High background CPU usage: top 5 threads - High CPU load of threads: faulty threads |

#### threads Field Description

| Name | Type | Description |
| --- | --- | --- |
| name | string | Thread name. |
| tid | number | Thread ID. |
| usage | number | Average load. The value range is [0,100], in percentage (%). The value depends on the fault type. The meaning of the average load varies depending on the fault type. - High CPU load in the foreground: average load of multiple cores. To calculate the load of a single core, multiply the load by the number of cores. - High CPU load in the background: average load of multiple cores. To calculate the load of a single core, multiply the load by the number of cores. - High CPU load of threads: average load of a single core. |
