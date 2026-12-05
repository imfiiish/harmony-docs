---
title: "Overview of Handle Leak Fault Modes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode-overreview
fileName: bpta-stability-fdleak-fault-mode-overreview
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Handle Leak Fault Modes"
updated: "2026-11-23 13:53:42"
---
# Overview of Handle Leak Fault Modes

The system monitors the number of process handles. When the number of handles held by a process exceeds the threshold, the system captures maintenance and debugging information and manages and controls abnormal apps. This document describes the handle leak detection mechanism and provides guidance on how to analyze problems in the development and O&M states. In addition, this document provides a series of articles on handle leak problem analysis and locating. The purpose is to systematically sort out common root causes and problem analysis methods of handle leaks, and guide developers to establish good handle resource usage habits during coding. The articles are as follows:

- Handle Leak Fault Modes: This article focuses on five common types of handle leaks in app processes: file handle leak, socket handle leak, pipe handle leak, ASHMEM handle leak, and dmabuf handle leak. It provides developers with the root cause distribution and problem analysis approaches for each type of handle leaks, based on cases.

#### Basic Concepts of Handle Leaks and Fault Detection Mechanism

#### Concepts of Handles and Handle Leaks

In an operating system, a file descriptor (FD), also known as a handle, is a non-negative integer index assigned by the system to each process. It is used to access I/O resources such as files, sockets, and pipes. Each process has an independent file descriptor table, and the system maintains the mapping between the table and the opened files. The system allocates handles as required, usually starting from the smallest available number. The number of handles held by each process is limited by the overall system resources. A handle leak occurs when a program fails to close the corresponding descriptor after opening a file, socket, or other I/O resources. As a result, the system cannot reclaim the resources. The impact of the handle leak increases gradually and is often not noticeable in the early stages.

Common causes of handle leaks:

- Resources not released: After a file or socket is opened, the logic execution is complete, but the close() method is not called.
- Abnormal path omission: When an error or abnormal redirection occurs during function execution, the resource release code following the normal logic is not executed.
- Accumulation in loops: Resources are repeatedly opened in the loop body but are not closed in a timely manner, causing the handle quota to be exhausted within a short period of time.
- Subprocess inheritance issue: After fork() is called to create a subprocess, the subprocess does not close unnecessary file descriptors in a timely manner. As a result, the system cannot reclaim resources.

#### Method of Obtaining the Number of Handles

You can use the following method to read the number of handles currently held by an app process:

- The app queries /proc/self/fd_num to obtain the number of handles it holds.
  ```
  # cat /proc/self/fd_num
  1008
  ```

#### System Detection Mechanism for Handle Leaks

On HarmonyOS, the system periodically checks the handle usage of app processes. If the handle usage exceeds the system threshold, the system determines that a severe handle leak has occurred in the app and manages and controls the app running in the background.

#### Fault Detection

To detect whether a handle leak has occurred in an app, you can subscribe to the following fault events.

#### Subscribing to Resource Leak Events

After a handle leak occurs in an app, you can subscribe to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events) to obtain the handle maintenance and debugging logs managed and controlled by the system. If the value of **resource_type** is **fd**, the app is killed due to a handle leak. You can learn more about the fault parameter details by referring to [params](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-resourceleak-events#params). The following is an example of the resource leak event callback received by the app after a handle leak occurs:

```
HiAppEvent onReceive: domain=OS
HiAppEvent eventName=RESOURCE_OVERLIMIT
HiAppEvent eventInfo={"domain":"OS","name":"RESOURCE_OVERLIMIT","eventType":1,"params":{"bundle_name":"com.example.myapplication","bundle_version":"1.0.1","fd":{"num":20068,"top_fd_num":20008,"top_fd_type":"pipe"},"pid":11796,"resource_type":"fd","time":1784534499111,"uid":20020215,"external_log": ["/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1784534499125_11796.log"], "log_over_limit": false}}
```

#### Subscribing to App Killed Events

After an app triggers a handle leak, you can subscribe to [app killed events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-killed-events) to check the reason for system management and control. If the value of **reason** is **ResourceLeak(FDLeak)**, the app is killed by a handle leak. You can learn more about the fault parameter details by referring to [params](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-killed-events#params). The following is an example of the app killed event callback received by the app after a handle leak occurs:

```
HiAppEvent eventInfo={"domain":"OS","name":"APP_KILLED","eventType":2,"params":{"app_running_unique_id":"2273502076130646286","bundle_version":"1.0.1","foreground":false,"reason":"ResourceLeak(FDLeak)","time":1784534489402}}
```

#### Log Specifications and Log Obtaining

After detecting a handle leak in an app, the system sends the fault logs captured by the system to the app sandbox through a resource leak event. You can extract the log path **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** from the **external_log** field of the fault event and analyze the extracted maintenance and debugging logs.

#### Log Specifications

For handle leak faults, you can analyze the problem based on the following maintenance and debugging logs:

- Basic handle maintenance and debugging logs: record the detailed distribution of handles requested by apps. For details about the log content, see Handle Leak Log Specifications.
- Handle stack logs: record the call stack information of handle application. Note: Handle stack logs cannot be directly opened. You can import the logs to the Profiler tool of DevEco Studio for analysis by referring to Handle Stack Analysis Method.

#### Methods of Obtaining Handle Stack Logs

The maintenance and debugging logs in the O&M state for handle leaks contain only basic handle maintenance and debugging logs. To further locate the code line, you can obtain the handle stack logs for further analysis by referring to the following methods:

- Subscribe to handle call stack logs in the O&M state by subscribing to app gray-scale collection.
- The app listens for the handle waterline by referring to Method of Obtaining the Number of Handles and calls the OH_HiDebug_StartProfiler() method at a proper time to proactively collect handle call stack logs.
- Based on the user description or logs, infer the fault reproduction path and use the Allocation function of the Profiler tool in DevEco Studio to capture related handle call stack logs.

#### Analysis Methods in the O&M State

After detecting a handle leak in the O&M state by referring to [Subscribing to Resource Leak Events](#section151162273105), you can preferentially analyze the obtained basic maintenance and debugging logs by referring to [Methods of Analyzing Basic Handle Logs](#section9627141273) and preliminarily demarcate the level-2 root cause of the handle leak. If the maintenance and debugging logs of the app handle stack are obtained by referring to [Methods of Obtaining Handle Stack Logs](#section4734165151217), you can further locate the leak point by referring to [Handle Stack Analysis Method](#section1937413433216).

#### Methods of Analyzing Basic Handle Logs

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), developers can receive fault logs **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** in the sandbox.
2. Find the keyword **Summary** in the fault log and read the basic maintenance and debugging logs as follows:
  ```
  *****************************
  Summary:
  Leaked fd:socket
  
  Leaked fd Top 10:
  20007	socket
  10	eventpoll
  8	eventfd
  8	pipe
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-dwr
  5	/data/storage/el2/base/files/hiappevent/databases/ap*ev*nt.db-wal
  3	/dev/null
  3	/sys/kernel/debug/tracing/trace_marker
  2	/dev/kmsg
  Top Dir 10:
  2	/proc/
  01	/proc/12196/sched_rtg_ctrl
  01	/proc/12196/task/12266/sched_qos_ctrl
  ```
3. In the basic maintenance and debugging logs, the system has clustered all handles held by the process by handle type and sorted each type of handles by the number of handles. **Leaked fd Top 10** displays the top 10 handles by quantity. For file handles, the system also performs clustering based on the file path. **Top Dir 10** displays the top 10 path handles by quantity. You can filter out the handles with the largest quantity from **Leaked fd Top 10** and **Top Dir 10** as the main root cause of the handle leak. You can locate the corresponding level-2 fault based on the top handle type, as described in the following table.
  | Handle Type | Root Cause of Level-2 Fault | Locating Method |
  | --- | --- | --- |
  | File | File handle leak | Reference: [File Handle Leak](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode1#section1460613474513) |
  | socket | Socket handle leak | Reference: [Socket Handle Leak](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode1#section1232317539454) |
  | pipe | Pipe handle leak | Reference: [Pipe Handle Leak](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode1#section94463205454) |
  | ASHMEM | ASHMEM handle leak | Reference: [ASHMEM Handle Leak](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode1#section1338618214454) |
  | dmabuf | dmabuf handle leak | Reference: [dmabuf Handle Leak](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fdleak-fault-mode1#section15702142194514) |
4. The maintenance and debugging logs of handle leaks only contain basic maintenance and debugging information. To further locate the code line, obtain the handle stack by referring to [Methods of Obtaining Handle Stack Logs](#section4734165151217) and then perform further analysis by referring to [Handle Stack Analysis Method](#section1937413433216).

#### Handle Stack Analysis Method

You can import the handle stack logs to the Profiler tool of DevEco Studio to analyze suspicious handle call stacks and locate the leak points.

1. Click **Open File** in area 1 in the following figure to import the handle stack logs.
2. Click **File Descriptors**, as shown in area 2 in the following figure.
3. Click **Call Trees** in area 3 in the following figure to view the handle application call stack.
4. Click **Created & Existing** in area 4 in the following figure to filter out the handles that have been applied for but not released and their call stacks.
5. Sort the handles by count and preferentially check the handles with the largest number, as shown in area 5 in the following figure.
6. Click the handle to be checked and expand its call stack, as shown in area 6 in the following figure.
7. Analyze the code based on the call stack to find the root cause of the leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/ylccWxzuRsOxCCJKoVLnnA/en-us_image_0000002824005117.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C05F6B598345A0E66B6CF5E52BD7074B6A5324D8A68BB1F5645FEE8F5B8E697D)

#### Analysis Methods in the Development State

For handle leaks encountered during development and verification or in known scenarios during O&M, developers can reproduce the issue locally and use the hidumper, hiprofiler, or Allocation function of the Profiler tool in DevEco Studio to capture maintenance and debugging logs for analysis.

#### Fault Analysis Tools

- hidumper: Run the hidumper -p pid --fd command in Querying FD and Thread Information to query detailed FD information of a process.
  ```
  # hidumper -p 22519 --fd
  fd num: 386
  Summary:
  Leaked fd:ashmem
  
  Leaked fd Top 10:
  35      ashmem
  23      socket
  22      eventfd
  20      eventpoll
  16      pipe
  6       /data/storage/el2/database/entry/rdb/browser.db
  6       /data/storage/el2/database/entry/rdb/newsfeed.db
  5       /data/storage/el2/base/cache/web/rdb/nweb_stats.db-dwr
  5       /data/storage/el2/base/cache/web/rdb/web_snapshot.db
  5       /data/storage/el2/base/cache/web/rdb/web_snapshot.db-dwr
  Top Dir 10:
  31      /proc/
  01      /proc/22519/sched_rtg_ctrl
  01      /proc/22519/task/22759/sched_qos_ctrl
  01      /proc/22519/task/22799/sched_qos_ctrl
  01      /proc/22519/task/22828/sched_qos_ctrl
  01      /proc/22519/task/22829/sched_qos_ctrl
  01      /proc/22519/task/22862/sched_qos_ctrl
  01      /proc/22519/task/23033/sched_qos_ctrl
  01      /proc/22519/task/23232/sched_qos_ctrl
  01      /proc/22519/task/23234/sched_qos_ctrl
  01      /proc/22519/task/23235/sched_qos_ctrl
  5       /data/storage/el2/database/entry/kvdb/
  ```
- hiprofiler: If the current leakage issue is a handle leak, you can use the handle capture command to capture the handle application call stack and analyze the leak point.
- DevEco Profiler: You can use the Allocation function of the Profiler tool in DevEco Studio to capture the handle application call stack and analyze the specific leak point. For details, see Memory Analysis: Allocation.

Development phase: You are advised to use the tuning function of the Profiler tool in DevEco Studio. This tool not only displays the handle growth trend of an app in graphics, but also captures the handle call stack requested by the app during recording.

Test phase: In this phase, batch deployment using scripts and long-term collection are required. You are advised to use the hidumper command line tool to periodically monitor the handle usage of the app. If the usage exceeds a specified threshold, use the hiprofiler command to capture the handle application stack for a period of time to locate the fault.

#### Fault Analysis Method

During debugging, if you encounter background service interruption or cold start issues of an app, you can detect handle leaks by referring to [Subscribing to Resource Leak Events](#section151162273105) or [Subscribing to App Killed Events](#section19969124021018). For issues in the development state, if you can roughly determine the scenario where a handle leak occurs, you are advised to use the Allocation function of the Profiler tool in DevEco Studio to capture the abnormal increase points of handles.

1. After confirming that the issue is a handle leak, you can use the Allocation function of the Profiler tool in DevEco Studio to capture the number of handles and application call stack. For details, see [Memory Analysis: Allocation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations).
2. After the recording starts, continuously try to reproduce the scenario where a handle leak occurred.
3. After the recording is complete, locate the handle leak point by referring to [Handle Stack Analysis Method](#section1937413433216).
