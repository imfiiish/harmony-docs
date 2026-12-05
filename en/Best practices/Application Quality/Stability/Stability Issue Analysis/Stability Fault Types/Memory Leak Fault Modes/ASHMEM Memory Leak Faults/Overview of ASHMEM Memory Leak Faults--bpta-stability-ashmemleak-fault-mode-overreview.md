---
title: "Overview of ASHMEM Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ashmemleak-fault-mode-overreview
fileName: bpta-stability-ashmemleak-fault-mode-overreview
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > ASHMEM Memory Leak Faults"
updated: "2026-11-23 13:54:07"
---
# Overview of ASHMEM Memory Leak Faults

#### Introduction

The system monitors the Anonymous Shared Memory (ASHMEM) usage of apps. When the ASHMEM usage of an app exceeds the system control threshold and the entire system is in the low-memory state, the system captures maintenance and debugging data and controls the app. This topic describes the ASHMEM memory leak detection mechanism of the system and provides guidance for analyzing problems in the development and O&M states. In addition, this topic provides approaches on analyzing and locating ASHMEM memory leaks. It aims to systematically sort out common root causes and analysis methods of memory leaks, and guide you to establish good memory usage habits during coding. The following describes the details:

- ASHMEM memory leak faults: When an app uses ASHMEM for inter-process communication (IPC) data transmission, image sharing, or media buffering, the shared memory region created by the ASHMEM mechanism is not correctly released. As a result, the continuous memory usage exceeds the system control threshold. The system then proactively controls the faulty app, causing faults such as unexpected exit of the app in the foreground. This topic uses typical ASHMEM memory leak cases to provide guidance for you to analyze problems in the development and O&M states.

You can learn basic memory concepts by reading [Memory Basics](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-memory-basic-knowledge).

#### Basic Concepts and Fault Detection Mechanism of ASHMEM Memory Leaks

#### Concepts of ASHMEM Memory and Memory Leaks

- ASHMEM: anonymous shared memory, which is an IPC mechanism that allows processes to create and access shared memory regions.
- ASHMEM memory leak: The allocated ASHMEM region cannot be reclaimed or reused because it is no longer referenced and the corresponding release API is not called.
- ASHMEM memory leak fault: When the ASHMEM usage of an app exceeds a certain threshold, the system determines that the app's memory usage is beyond a reasonable range and a memory leak occurs. When the system memory is low, the system proactively terminates the app process where the ASHMEM memory leak occurs and reports an ASHMEM memory leak event. This is referred to as an ASHMEM memory leak fault.

ASHMEM is mainly used in the following scenarios in HarmonyOS:

- IPC data transmission: Multiple processes share large blocks of data through ASHMEM for data transfer during cross-process communication.
- Image/Bitmap sharing: An app shares image data between different components or processes through ASHMEM to avoid performance overhead caused by data copying.
- Media buffer sharing: During audio and video playback and encoding/decoding, buffer data is transferred between the player and the codec through ASHMEM.
- Graphics buffer sharing: In the graphics rendering pipeline, buffer resources are shared between different graphics modules through ASHMEM.

#### Principles of ASHMEM Memory Leak Detection

The system monitors the total ASHMEM usage of the device in real time through periodic polling and key operations (such as ASHMEM memory allocation).

When the ASHMEM usage of the system exceeds the preset system detection threshold, the system starts the memory leak check process and analyzes the app processes that hold ASHMEM memory. If the system detects that the ASHMEM usage of an app exceeds the system control threshold, the system determines that a memory leak occurs in the app.

For apps with confirmed memory leaks, the system will take the proactive control policy. This policy is triggered only when both of the following conditions are met:

1. App-specific leak: The ASHMEM usage of the target app exceeds its reasonable upper limit (that is, the system control threshold).
2. System resource shortage: The system enters the low-memory state.

The system will only manage and control the problematic app process when both of the above conditions are met. This ensures device stability and prevents severe faults such as restarts and screen freezes caused by resource exhaustion.

1. Low-end devices have a smaller total memory capacity and are more likely to enter the low-memory state.

2. There are many factors that affect the overall system pressure. Your app needs to monitor whether its memory usage exceeds a reasonable range. If the memory usage exceeds or approaches the system control threshold, you need to optimize the app to improve the app keepalive success rate and user experience.

#### Fault Detection

You can subscribe to related fault events as required:

- Subscribe to resource leak events. A resource leak event contains memory information such as the size of the ASHMEM memory allocated by the app, as well as basic maintenance and debugging logs of the ASHMEM memory. You can further analyze the improvement direction based on the information and maintenance and debugging logs provided by the fault event.
- Subscribe to app killed events. If an app encounters an ASHMEM memory leak, the termination cause of the event is ResourceLeak(AshmemLeak) or AshmemKiller. By subscribing to this event, you can quickly determine the fault type. You can also analyze the proportion of this type of fault to all faults by aggregating it with other app killed events.

#### Subscribing to Resource Leak Events

You can subscribe to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events) to detect ASHMEM memory leaks in your app. If the leak type is **ashmem_memory**, it indicates that an ASHMEM memory leak occurs in the app process. The following is an example of a received resource leak event:

```
HiAppEvent eventInfo={"domain":"OS","name":"RESOURCE_OVERLIMIT","eventType":1,"params":{"app_running_unique_id":"11235809489999226959","bundle_name":"com.example.dfx_test","bundle_version":"1.0.1","external_log":["/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1779983144774_34482.log"],"level":"warning","log_over_limit":false,"memory":{"ashmem":20971520,"gpu":0,"ion":0,"pss":0,"rss":68264,"sys_avail_mem":2196480,"sys_free_mem":1207616,"sys_total_mem":16035444,"vss":71521476},"pid":34482,"resource_type":"ashmem_memory","time":1779983144721,"uid":20020198}}
```

The value of the **resource_type** field is **ashmem_memory**, indicating that the resource leak is an ASHMEM memory leak. The value of the **external_log** field is **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1779983144774_34482.log**. You can find the ASHMEM memory leak log in this path.

#### Subscribing to App Killed Events

You can subscribe to [app killed events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-killed-events) to monitor the control reasons. If the termination reason is **ResourceLeak(AshmemLeak)** or **AshmemKiller**, an ASHMEM memory leak occurs in the app. You can determine the severity of the memory leak based on the control reason. The following table lists the control reasons and their impacts.

| Reason | Control Reason |
| --- | --- |
| AshmemKiller | System control is triggered when the ASHMEM memory of an app exceeds the foreground control threshold of the system and the system enters the low-memory state. This usually results in the app exiting unexpectedly in the foreground. |
| ResourceLeak(AshmemLeak) | System control is triggered when the ASHMEM memory of an app exceeds the periodic detection threshold of the system. This usually results in the app being cold started in the background. |

The following is an example of the app killed event received by the app when the control reason is **AshmemKiller**:

```
HiAppEvent eventInfo={"domain":"OS","name":"APP_KILLED","eventType":2,"params":{"app_running_unique_id":"616930575450354120","bundle_version":"1.0.1","foreground":true,"reason":"AshmemKiller","time":1777877700534}}
```

In the example, the value of the **reason** field is **AshmemKiller** and the value of the **foreground** field is **true**, indicating that the app is killed because the system detects that the app's ASHMEM usage exceeds the foreground control threshold. You can also learn more about the fault parameter details by referring to [params](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-killed-events#params).

If an app triggers multiple fault reports within the same lifecycle, these fault events will have the same **app_running_unique_id**. You can use this ID to associate multiple faults that occur in the app.

#### Log Specifications and Log Obtaining

After detecting an ASHMEM memory leak in an app, the system sends the captured fault logs to the app sandbox through a [resource leak event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events). You can extract the log path from the **external_log** field of the fault event and analyze the extracted maintenance and debugging logs.

#### Log Specifications

For ASHMEM memory leaks, you can analyze the fault based on the following maintenance and debugging logs:

- Basic ASHMEM memory maintenance and debugging logs. The logs record the detailed distribution of the ASHMEM memory allocated by apps, including the name, size, reference count, and mapping status of each ASHMEM region. For details, see the ASHMEM memory leak maintenance and debugging information in Log Specifications of ashmem/ION/GPU/GPU_RS Memory Leaks.
- Memory stack logs. The logs record the call stack of the ASHMEM memory allocated by the process during stack capture. For details, see Memory Stack

#### Obtaining Memory Stack Logs

The maintenance and debugging logs for ASHMEM memory leaks in the O&M state include only basic maintenance and debugging logs of the ASHMEM memory. To further locate the fault to a specific code line, you can infer the fault reproduction path based on the user description or log stream, and use the Profiler feature of DevEco Studio to capture related memory call stack logs by referring to the [analysis method in the development state](#section796854014215).

#### Problem Analysis in the O&M State

For resource leak faults detected by subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events) in the O&M state, you can first analyze the obtained basic maintenance and debugging logs by referring to the [Analyzing Basic Maintenance and Debugging Logs of the ASHMEM Memory](#section170311436201) to preliminarily demarcate the fault to related services. If you have obtained the maintenance and debugging logs of the app memory stack through the [method of obtaining memory stack logs](#section2689241446), you can locate the leak point by referring to the [memory stack log analysis method](#section94641340515).

#### Analyzing Basic Maintenance and Debugging Logs of the ASHMEM Memory

In the case of an ASHMEM memory leak, you can obtain the basic maintenance and debugging logs of the ASHMEM by using the

resource leak event

and search for the logs using the keyword

LOGGER_MEMCHECK_PROC_INFO

to obtain the following maintenance and debugging logs:

```
*****************************
LOGGER_MEMCHECK_PROC_INFO
ASHMEM_PROCESS_INFO
---------------------------------------------------------------------------------
---------------------------------------------------------------------------------
Process_name	Process_ID	Fd	Cnode_idx	Applicant_Pid	Ashmem_name	                Virtual_size	Physical_size	magic
com.example.lk	23632	        62	328330	        1635	        dev/ashmem/com.example.lk	307200	        16384	        320323
com.example.lk	23632	        64	328330	        23632	        dev/ashmem/XXXXXXXXXX	        2097090436	1951203328	320364
com.example.lk	23632	        65	328330	        23632	        dev/ashmem/XXXXXXXXXX	        2097090436	2097090560	320365
com.example.lk	23632	        66	328330	        23632	        dev/ashmem/XXXXXXXXXX	        2097090436	2097086464	320354
com.example.lk	23632	        67	328330	        23632	        dev/ashmem/Create PixelMap	2097090436	33812480	320369
---------------------------------------------------------------------------------
************ endl ************
```

In the maintenance and debugging logs of the ASHMEM memory, each line represents a handle to the allocated ASHMEM memory. The **magic** field is the unique identifier of the ASHMEM. If the **magic** values in two lines of ASHMEM are the same, the two ASHMEM handles point to the same ASHMEM memory. In this case, deduplication is required when calculating the total memory usage.

You can first check the ASHMEM memory with a large **Physical_size** or a large number of duplicate **Physical_size** values to identify suspicious memory blocks. You can preliminarily check suspicious services based on the **Ashmem_name** of the ASHMEM memory block.

For ASHMEM memory related to PixelMap, you are advised to use the [setMemoryNameSync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#setmemorynamesync13) and [OH_PixelmapNative_SetMemoryName()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_setmemoryname) methods to customize ASHMEM memory tags. When an ASHMEM memory leak occurs, you can quickly determine which image is faulty based on the name of the ASHMEM block and then identify the faulty component and service scenario.

#### Analyzing Memory Stack Logs

After obtaining the memory stack logs through [Obtaining Memory Stack Logs](#section2689241446), you can import them to DevEco Studio to analyze suspicious memory call stacks and identify potential memory leaks. Perform the following steps:

1. Click the **Open File** button in position 1 in the following figure to import the memory stack logs.
2. Click **VM:ASHMem** lane under **All Anonymous VM** to view the call stack of the ASHMEM memory allocation, as shown in position 2 in the following figure.
3. Click **Call Trees** in position 3 to view the memory allocation call stack.
4. Click **Created & Existing** in position 4 to filter the memory that is allocated but not released and its call stack.
5. Find the memory that has been allocated abnormally and its call stack, as shown in positions 5 and 6 in the following figure. You are advised to sort the bytes in descending order, check the memory call stack based on the allocation size, and analyze the suspected memory leak points.
6. Analyze the code based on the call stack to find the root cause of the leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/477HXqIdRHyQw1l6UI2gfw/en-us_image_0000002795564972.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=1743D95B15573230E5101E964B533AE16446E4C0230932C1A472EDCCD9350B11)

#### Problem Analysis in the Development State

To address ASHMEM memory leaks encountered during development and verification, you can use tools such as hidumper or the Profiler optimization feature of DevEco Studio to reproduce the issue locally and capture maintenance and debugging logs for analysis.

#### Fault Analysis Tools

If you encounter ASHMEM memory leaks in the development state, you can use the following tools for analysis:

- hidumper: You can run the hidumper --mem pid --show-ashmem command in Querying Process Memory to query the memory usage of a specified process and print detailed ASHMEM information. The obtained ASHMEM memory details are equivalent to the ASHMEM memory leak logs obtained through subscription in the O&M state. The command output is as follows:
  ```
  # hidumper --mem 46206 --show-ashmem
  
  -------------------------------[memory]-------------------------------
  
                               Pss         Shared         Shared        Private        Private           Swap        SwapPss           Heap           Heap           Heap
                             Total          Clean          Dirty          Clean          Dirty          Total          Total           Size          Alloc           Free
                            ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )
                   ------------------------------------------------------------------------------------------------------------------------------------------------------
                 GL           2048              0              0              0           2048              0              0              0              0              0
              Graph              0              0              0              0              0              0              0              0              0              0
        ark ts heap           8633           1496              0           8512              0            548             36              0              0              0
  arkts-static heap              0              0              0              0              0            340             10              0              0              0
              guard              0              0              0              0              0              0              0              0              0              0
        native heap          22437           7372              0          21432              0          28708           1012          52784          50958           1966
               .hap            280              0              0            280              0              0              0              0              0              0
     AnonPage other           1871            360              0           1796              0           6144            143              0              0              0
              stack            360              0              0            360              0              0              0              0              0              0
                .db             32              0              0             32              0              0              0              0              0              0
                .so          10652          53840           3956           2560           1308          31812            776              0              0              0
                dev             15              0            364             12              0              0              0              0              0              0
               .ttf            165            924              0              0              0              0              0              0              0              0
     arkweb-pa heap              0              0              0              0              0            120              4              0              0              0
     FilePage other        4095893           2240            272             68        4095484           3576            118              0              0              0
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------
              Total        4144485          66232           4592          35052        4098840          71248           2099          52784          50958           1966
  
  native heap:
    jemalloc meta:           960             84              0            944              0            724             32              0              0              0
    jemalloc heap:         19937           2848              0          19420              0          27696            979              0              0              0
         brk heap:          1508           4440              0           1036              0            288              1              0              0              0
        musl heap:            32              0              0             32              0              0              0              0              0              0
  
  Purgeable:
          PurgSum:0 kB
          PurgPin:0 kB
  
  DMA:
              Dma:0 kB
  
  Ashmem:
  Total Ashmem:4095584 kB
  Process_name    Process_ID      Fd      Cnode_idx       Applicant_Pid   Ashmem_name     Virtual_size    Physical_size  magic
  com.example.lk  46206   50      328444  1859    dev/ashmem/com.example.lk       307200  16384   834850
  com.example.lk  46206   64      328444  46206   dev/ashmem/XXXXXXXXXX   1048464400      1048465408      837698
  com.example.lk  46206   65      328444  46206   dev/ashmem/XXXXXXXXXX   1048464400      1048465408      837708
  com.example.lk  46206   66      328444  46206   dev/ashmem/XXXXXXXXXX   1048464400      1048465408      837709
  com.example.lk  46206   67      328444  46206   dev/ashmem/XXXXXXXXXX   1048464400      1048465408      837710
  ```
  You can observe the ASHMEM usage trend of the app based on the value of **Total Ashmem** in the **Ashmem:** section. If the value keeps increasing and does not decrease, the app may have ASHMEM memory leaks.

- DevEco Profiler: You can use the Profiler feature of DevEco Studio to analyze the memory allocation trend and call stack of an app process to locate the specific memory leak point. For more information, see Introduction to DevEco Profiler.

The hidumper command line tool is mainly used to observe the memory usage of an app and the ASHMEM memory usage in real time. It cannot help you directly locate the memory leak point and is more suitable for script-based pressure tests. The Profiler optimization feature of DevEco Studio not only graphically displays the memory growth trend of an app, but also captures the memory allocated by the app and the corresponding memory call stack during the recording process. Therefore, it is recommended that you use the Profiler optimization feature of DevEco Studio to analyze ASHMEM memory leaks during development.

#### Fault Analysis Method

If an app crashes or experiences a cold start during debugging, you can check whether an ASHMEM memory leak occurs by [Subscribing to Resource Leak Events](#section84828182411) or [Subscribing to App Killed Events](#section19969124021018). After confirming that the issue is an ASHMEM memory leak, you are advised to use the DevEco Profiler optimization tool to locate the leak by following these steps:

1. Start Allocation analysis: Use the Allocation feature of the Profiler tool in DevEco Studio to record app memory data. For details, see [Memory Analysis: Allocation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations)
2. Reproduce the leak scenario: After the capture starts, traverse suspicious memory leak scenarios.
3. Analyze the memory stack logs: After the capture is complete, locate the memory leak point by referring to [Analyzing Memory Stack Logs](#section94641340515).
