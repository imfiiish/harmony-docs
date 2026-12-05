---
title: "Overview of RSS Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview
fileName: bpta-stability-rssleak-fault-mode-overreview
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > RSS Memory Leak Faults"
updated: "2026-11-23 13:54:06"
---
# Overview of RSS Memory Leak Faults

The system monitors the RSS memory usage of apps. If the RSS memory usage of an app exceeds the threshold and the system is in low memory state, the system captures maintenance and debugging data and manages the app. This topic describes the RSS memory leak detection mechanism of the system and provides guidance for analyzing problems in the development and O&M states.

In addition, this topic provides approaches on analyzing and locating RSS memory leaks. It aims to systematically sort out common root causes and analysis methods of memory leaks, and guide you to establish good memory usage habits during coding. The following describes the details:

- Memory Leaks Caused by Oversized Native Heap Memory: The native heap memory is an important part of the app RSS memory and is dynamically allocated using the malloc() or new operator. If the allocated memory is not released in a timely manner, the native heap memory keeps accumulating, which may cause RSS memory leaks. This topic provides the analysis approach for the development and O&M states, and constructs a typical case of RSS memory leaks caused by excessive native heap memory to demonstrate the analysis method.
- Memory Leaks Caused by Oversized Anonymous Mapping: Anonymous mapping memory is an important part of the app RSS memory and is allocated using methods such as mmap(). If the allocated anonymous memory is not released in a timely manner, anonymous mappings keep accumulating, which may cause RSS memory leaks. This topic provides the analysis approach for the development and O&M states, and constructs a typical case of RSS memory leaks caused by excessive anonymous mapping to demonstrate the analysis method.

You can learn basic memory concepts by reading [Memory Basics](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-memory-basic-knowledge).

#### Basic Concepts and Fault Detection Mechanism of RSS Memory Leaks

#### Concepts of RSS Memory and Memory Leaks

- Resident Set Size (RSS): refers to the portion of the physical memory allocated by the operating system to a process that is currently residing in the RAM (physical memory).
- Swap RSS: refers to the size of the memory pages swapped out of a process to the disk swap area. When the physical memory is insufficient, the operating system swaps out inactive memory pages of a process to the disk to free up RAM space. This swapped-out memory is referred to as swap RSS.
- Total RSS of an app (referred to as RSS memory in the following) = RSS of the app process + Swap RSS of the app process.
- RSS leak: refers to the continuous and improper increase of the RSS of an app process.
- RSS leak fault: When the RSS of an app exceeds a certain threshold, the memory usage of the app is determined as exceeding a reasonable range and a memory leak occurs. When the system memory is low, the system proactively terminates the app process where a memory leak occurs and reports an RSS leak event. This is called an RSS leak fault.

Common causes of RSS leaks are as follows:

1. The dynamically allocated memory is not released due to code defects.
2. The service implementation is improper, causing excessive memory usage.
3. The service is too complex, causing excessive memory usage.

#### Obtaining the RSS

You can use one of the following methods to read the RSS and swap RSS usage of a process:

Method 1: Read **/proc/{pid}/status** in the shell command line or app code.

```
cat /proc/<pid>/status | grep -E "^(VmRSS|VmSwap|Rss)"
```

After running the command, you can obtain the resident RSS value (**VmRSS**) and swap RSS value (**VmSwap**) of the app.

```
VmRSS:      6572 kB
RssAnon:            2272 kB
RssFile:            4288 kB
RssShmem:             12 kB
VmSwap:     1484 kB
```

Method 2: Use the **hidebug.getRssInfo()** method of Performance Analysis Kit to obtain the current RSS and swap memory usage.

#### Principles of RSS Leak Detection

The system checks the RSS usage of an app when the app applies for the RSS. If the RSS used by the app process exceeds the system threshold, the system determines that an RSS memory leak occurs in the app.

For apps with confirmed memory leaks, the system will take the proactive control policy. This policy is triggered only when both of the following conditions are met:

- App memory leak: The RSS usage of the app exceeds the threshold.
- System resource shortage: The system enters the low-memory state.

The system will only manage and control the problematic app (by terminating the process) when both of the above conditions are met. This ensures system stability and prevents severe faults such as black screen and freezing caused by resource exhaustion.

1. Low-end devices have a smaller total memory capacity and are more likely to enter the low-memory state.
2. Many factors affect the overall system pressure. Your app needs to monitor whether its memory usage exceeds the threshold or a reasonable range. If so, you need to improve the app keepalive success rate and ensure a good user experience through optimization.

#### Fault Detection

You can subscribe to related fault events as required:

- Subscribe to resource leak events. A resource leak event contains memory information such as the RSS allocated by the app, as well as subtype memory information such as NativeHeap and ArkTSHeap, and maintenance and debugging logs such as smaps. You can further analyze the improvement direction based on the information and maintenance and debugging logs provided by the fault event.
- Subscribe to app killed events. If an RSS leak occurs in an app, the event reason will be displayed as RssThresholdKiller. By subscribing to this event, you can quickly determine the fault type. You can also analyze the proportion of this type of fault to all faults by aggregating it with other app killed events.

#### Subscribing to Resource Leak Events

You can subscribe to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events) to obtain the memory maintenance and debugging logs generated by the system. After an RSS leak fault is triggered in an app, the app can receive the following **hiappevent.event.RESOURCE_OVERLIMIT** event callback via HiAppEvent. The value of **resource_type** is **rss_memory**. You can learn more about the fault parameter details by referring to [params](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-resourceleak-events#params).

```
HiAppEvent onReceive: domain=OS
HiAppEvent eventName=RESOURCE_OVERLIMIT
HiAppEvent eventInfo={"domain":"OS","name":"RESOURCE_OVERLIMIT","eventType":1,"params":{"bundle_name":"com.example.myapplication","bundle_version":"1.0.0","memory":{"pss":2100257,"rss":1352644,"sys_avail_mem":250272,"sys_free_mem":60004,"sys_total_mem":1992340,"vss":2462936},"pid":20731,"resource_type":"rss_memory","time":1502348798106,"uid":20010044,"external_log": ["/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1725614572401_6808.log"], "log_over_limit": false}}
```

#### Subscribing to App Killed Events

After an app triggers an RSS leak, you can subscribe to [app killed events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-killed-events) to monitor the system control reason. If **reason** is **RssThresholdKiller**, the app is killed due to an RSS leak. You can learn more about the fault parameter details by referring to [params](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-resourceleak-events#params).

```
HiAppEvent eventInfo={"domain":"OS","name":"APP_KILLED","eventType":2,"params":{"app_running_unique_id":"616930575450354120","bundle_version":"1.0.1","foreground":true,"reason":"RssThresholdKiller","time":1777877700534}}
```

If an app triggers multiple fault reports within the same lifecycle, these fault events will have the same **app_running_unique_id**. You can use this ID to associate multiple faults that occur in the app.

#### Log Specifications and Log Obtaining

After detecting an RSS memory leak in an app, the system sends the captured fault logs to the app sandbox through a [resource leak event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events). You can find the log path from the **external_log** field of the fault event and analyze the extracted maintenance and debugging logs.

#### Log Specifications

For RSS leaks, you can analyze the fault based on the following maintenance and debugging logs:

- Lightweight smaps logs: used to analyze the detailed RSS distribution of processes when an RSS leak occurs. For details about the log content, see the RSS kernel control.
- Lightweight NMD maintenance and debugging logs: used to analyze the detailed native heap memory distribution of the process when an RSS leak occurs. For details, see the LOGGER_MEMCHECK_SAMPLE_NMD_INFO field in Memory Maintenance and Debugging. The log content is as follows:
  ```
  LOGGER_MEMCHECK_SAMPLE_NMD_INFO
  
              size       allocated         nmalloc         ndalloc
  
                 8           17384          511848          509675
                16          129376          338438          330352
                32         1138816         1026155          990567
                48         3161808         1322095         1256224
                64         1869376          908151          878942
  ......
  
  ************ endl ************
  
  LOGGER_MEMCHECK_SAMPLE_NMD_INFO
  
              size       allocated         nmalloc         ndalloc
  
                 8           17384          511848          509675
                16          129376          338438          330352
                32         1138816         1026155          990567
                48         3161808         1322095         1256224
                64         1869376          908151          878942
  ......
  
  ************ endl ************
  ```
  You need to pay special attention to the **size** and **allocated** columns.
  - size: size of the memory applied by the app after alignment. The value is rounded down. Check which size in all size blocks applies for the larger total memory. Generally, the size corresponding to the larger memory is analyzed first.
  - allocated: size of the native heap memory applied by the size.
- Memory stack logs. The logs record the call stack of the RSS memory allocated by the process during stack capture. For details about the log content, see Memory Stack.

#### Method for Obtaining Memory Stack Logs

The maintenance and debugging logs of RSS leaks in the O&M state contain only lightweight smaps as the basic maintenance and debugging logs. To further locate the code line, you can obtain NMD maintenance and debugging logs and memory stack logs using one of the following methods:

- Subscribe to memory call stack logs in the O&M state by subscribing to app gray-scale collection.
- The app monitors the RSS waterline by obtaining the RSS size, and calls OH_HiDebug_StartProfiler() at a proper time to proactively collect memory call stack logs.
- Determine the fault reproduction path based on the user description, page switch information or logs in the resource leak event. Use the Profiler optimization feature of DevEco Studio to capture memory call stack logs by referring to Problem Analysis in the Development State.

1. The app memory stack is greatly affected by the speed of app memory leaks. For quick leak issues, you are advised to subscribe to resource leakage events (ArkTS) and use the setEventConfig() method to subscribe to app page switch information. This helps analyze leak scenarios and reproduce and locate leak issues in the development state.
2. Collecting the memory call stack affects app performance. The impact depends on the frequency of app memory allocation and the service scenario. In addition, the leak time must be captured, but the hit rate cannot be predicted.

#### Problem Analysis in the O&M State

For resource leaks detected in the O&M state by [Subscribing to Resource Leak Events](#section151162273105), you can first analyze the obtained basic maintenance and debugging logs by referring to the [Basic Log Analysis Method](#section112542151112) to preliminarily demarcate the fault to level-2 root causes. If you have obtained the maintenance and debugging logs of the app memory stack using [Method for Obtaining Memory Stack Logs](#section18531162841113), you can locate the leak point by referring to [Analyzing Memory Stack Logs](#section94641340515).

#### Basic Log Analysis Method

You can analyze the lightweight smaps logs, cluster all memory by category, and sort the memory by total memory usage. Select the memory type with the highest RSS+Swap usage as the level-2 root cause of the memory leak.

| Memory Category (Obtained from the Category Column) | Level-2 Root Cause | Troubleshooting |
| --- | --- | --- |
| native heap | The native heap is too large. | For details, see [Memory Leaks Caused by Oversized Native Heap Memory](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-nativeheap-fault-mode). |
| AnonPage other (including **[anon]** or a **Name** set) | Other anonymous page mapping is large. | For details, see [Memory Leaks Caused by Oversized Native Heap Memory](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-nativeheap-fault-mode). |
| ark ts heap | Anonymous mapping – The dynamic ArkTS VM heap memory is large, but OOM has not occurred. | Use smaps to demarcate the level-2 root cause. |
| FilePage other (**name** contains **ashmem**) | Anonymous mapping – The Ashmem is too large, but Ashmem leak control has not been triggered. |  |
| jsvm heap | Anonymous mapping – The Longque JSVM heap memory is large, but OOM has not occurred. |  |
| kotlin heap | Anonymous mapping – The KMP Kotlin heap memory is large, but OOM has not occurred. |  |
| dart heap | Anonymous mapping – The Flutter VM heap memory is large, but OOM has not occurred. |  |
| rn-hermes heap | Anonymous mapping – The RN VM heap memory is large, but OOM has not occurred. |  |
| arkweb-js heap | Anonymous mapping – The ArkWeb V8 VM heap memory is large, but OOM has not occurred. |  |
| arkts-static heap | Anonymous mapping – The static ArkTS VM heap memory is large, but OOM has not occurred. |  |
| stack | Stack memory is too large. |  |
| .so | File mapping – The shared library is too large. |  |
| .ttf | File mapping – The font file is too large. |  |
| .hap | File mapping – The HAP is too large. |  |
| FilePage other | File mapping – Other files are too large. |  |
| / | The combined usage of the native heap, ArkTS VM heap, and file mapping is too large. |  |

The analysis method is as follows:

- By subscribing to resource leak events, developers can receive fault logs /data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log in the sandbox.
- Find the keyword LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO in the fault log and read the data as follows:
  ```
  LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO
      Size         Rss        Swap                Category      Counts    Name
       512          44           8       arkts-static heap           2    [anon:ArkTs Static Object Space]
       256         180          44       arkts-static heap           1    [anon:ArkTs Static Non Movable Space]
   1582104         112           0          AnonPage other          42    [anon]
   1780224        1044         292             ark ts heap          34    [anon:ArkTS Heap]
       512          12           4             ark ts heap           2    [anon:ArkTS Heapread only space]
      3072        1424        1112             ark ts heap          12    [anon:ArkTS Heapnon movable space]
       256          40           8             ark ts heap           1    [anon:ArkTS Heapshared non movable space]
       256          44           4             ark ts heap           1    [anon:ArkTS Heapshared read only space]
     40960         320       40160             ark ts heap           1    [anon:ArkTS Heapshared huge object space]
      5888        5712          16             ark ts heap          23    [anon:ArkTS Heapappspawn space]
       512         272          32             ark ts heap           2    [anon:ArkTS Heapshared old space]
       768          36         340             ark ts heap           3    [anon:ArkTS Heapsemi space]
      2560        1592           0             ark ts heap          10    [anon:ArkTS Heapshared appspawn space]
  33554432         120           0          AnonPage other           5    [anon:partition_alloc]
       128          32           4          FilePage other           4    /system/bin/appspawn
        32           0          32             native heap           1    [anon:native_heap:meta]
      2124        1796           8                     .so           4    /system/lib/ld-musl-aarch64.so.1
      2992          48          16          AnonPage other           1    [anon:ld-musl-aarch64.so.1.bss]
         4           4           0          AnonPage other           1    [kshare]
        16          16           0          AnonPage other           2    [shmm]
      6288        3724        2520             native heap         108    [anon:native_heap:brk]
       280           4           0          FilePage other           1    /system/etc/zoneinfo/tzdata
     47136         904         872             native heap          24    [anon:native_heap:jemalloc meta]
   9186304     6041112      277404             native heap           9    [anon:native_heap:jemalloc]
       512          44           8       arkts-static heap           2    [anon:ArkTs Static Object Space]
       256         180          44       arkts-static heap           1    [anon:ArkTs Static Non Movable Space]
     47136         904         872             native heap          24    [anon:native_heap:jemalloc meta]
   9186304     6041112      277404             native heap           9    [anon:native_heap:jemalloc]
  ......
  ```
- Analyze the lightweight smaps maintenance and debugging logs, perform clustering based on the Category column, and sum up the values in the Rss and Swap columns for each type. Obtain the total amount of memory requested for each type, and sort the types to find the type that occupies the largest amount of memory.
  For example, after sorting, it is found that the native heap occupies the largest amount of memory:
  ```
       Size         Rss        Swap                Category      Counts    Name
      47136         904         872             native heap          24    [anon:native_heap:jemalloc meta]
    9186304     6041112      277404             native heap           9    [anon:native_heap:jemalloc]
  ......
  ```
  In this case, it can be determined that the level-2 fault of the RSS leak is that the native heap memory is too large.

#### Analyzing Memory Stack Logs

You can import the memory stack logs to DevEco Studio to analyze suspicious memory call stacks and identify potential memory leaks.

- Click the Open File button in position 1 in the following figure to import the memory stack logs.
- Click to select different lanes based on the level-2 root cause, as shown in position 2 in the following figure.
  - If the level-2 fault is that the native heap memory is too large, select the All Heap lane.
  - If the level-2 fault is of another type, select the All Anonymous VM lane.
- Click Call Trees in position 3 to view the memory allocation call stack.
- Click Created & Existing in position 4 to filter the memory that has been allocated but not released and its call stack.
- Find the memory that fails to be allocated and its call stack, as shown in positions 5 and 6 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/ej3Pay5tSGOvtzgh_EuDbw/en-us_image_0000002824004637.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2E22898A21B7E88A9C9351D6CAE070C0A98E92D5B74344241E05C51D052D48D)
- Analyze the code based on the call stack to find the root cause of the leak.

#### Problem Analysis in the Development State

For RSS leaks encountered during development and verification or in known scenarios in the O&M state, you can use the Allocation feature of the Profiler tool in DevEco Studio and other development tools such as hidumper to reproduce the issue and capture maintenance and debugging information for analysis.

#### Fault Analysis Tools

- hidumper: During the locating and analysis of memory leak issues, you can run the following commands to capture maintenance and debugging logs to facilitate fault locating:
  - Run the hidumper --mem pid command in Querying Process Memory to obtain the memory usage of a specified process. pid indicates the specified process ID.
    ```
    # hidumper --mem 9598
    
    -------------------------------[memory]-------------------------------
    
                                 Pss         Shared         Shared        Private        Private           Swap        SwapPss           Heap           Heap           Heap
                               Total          Clean          Dirty          Clean          Dirty          Total          Total           Size          Alloc           Free
                              ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )
                     ------------------------------------------------------------------------------------------------------------------------------------------------------
                   GL              0              0              0              0              0              0              0              0              0              0
                Graph              0              0              0              0              0              0              0              0              0              0
          ark ts heap          46325           6888              0          45804              0             88              2              0              0              0
    arkts-static heap              4              0              0              4              0            416             15              0              0              0
                guard              0              0              0              0              0              0              0              0              0              0
          native heap        2382093           3528              0        2381572              0          31500           1365          68892          67285           3247
                 .hap          41744              0              0          41744              0              0              0              0              0              0
       AnonPage other           1544            356              0           1500              0           6140            172              0              0              0
                stack            420              0              0            420              0              0              0              0              0              0
                  .db             32              0              0             32              0              0              0              0              0              0
                  .so           9701          56360           3720           1020           1096          31772            905              0              0              0
                  dev             17              0            384             16              0              0              0              0              0              0
                 .ttf            436           1564              0             12              0              0              0              0              0              0
       arkweb-pa heap              0              0              0              0              0            120              4              0              0              0
       FilePage other            314           2332              8              0             12           4284            169              0              0              0
    -----------------------------------------------------------------------------------------------------------------------------------------------------------------------
                Total        2485262          71028           4112        2472124           1108          74320           2632          68892          67285           3247
    
    native heap:
      jemalloc meta:          1199             72              0           1196              0            528             30              0              0              0
      jemalloc heap:       2379910           3432              0        2379392              0          25916           1101              0              0              0
           brk heap:           952             24              0            952              0           5056            234              0              0              0
          musl heap:            32              0              0             32              0              0              0              0              0              0
    
    Purgeable:
            PurgSum:0 kB
            PurgPin:0 kB
    
    DMA:
                Dma:0 kB
    
    Ashmem:
    Total Ashmem:16 kB
    ```
  - Run the hidumper --mem-smaps pid command in Querying Process Memory to obtain the detailed memory usage of a specified process. pid indicates the specified process ID.
    ```
    # hidumper --mem-smaps 9598
    
    -------------------------------[memory]-------------------------------
    
                                        Shared      Shared      Private     Private
    Size        Rss         Pss         Clean       Dirty       Clean       Dirty       Swap        SwapPss     Counts      Category                         Name
    1572536     4           4           0           0           4           0           12          0           27          AnonPage other                   [anon]
    264         0           0           0           0           0           0           20          0           4           .so                              /data/storage/el1/bundle/arkwebcore/libs/arm64/libadapter_ndk_stub.so
    200324      0           0           0           0           0           0           11136       443         5           .so                              /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
    2476        0           0           0           0           0           0           168         6           4           .so                              /data/storage/el1/bundle/arkwebcore/libs/arm64/libffmpeg.so
    85312       41740       41740       0           0           41740       0           0           0           3           .hap                             /data/storage/el1/bundle/entry.hap
    1244        436         436         0           0           392         44          0           0           4           .so                              /data/storage/el1/bundle/libs/arm64/libc++_shared.so
    1080        536         536         0           0           492         44          0           0           4           .so                              /data/storage/el1/bundle/libs/arm64/libentry.so
    40980       24          20          8           0           4           12          0           0           4           .so                              /data/storage/el1/bundle/libs/arm64/libhypersandemo.so
    20          4           4           0           0           4           0           0           0           5           .hap                             /data/storage/el2/base/files/hiappevent/databases/appevent.db-dwr
    32          32          32          0           0           32          0           0           0           1           .db                              /data/storage/el2/base/files/hiappevent/databases/appevent.db-shm
    4           4           0           4           0           0           0           0           0           1           AnonPage other                   [anon:libvsync.z.so.bss]
    4           0           0           0           0           0           0           4           0           1           AnonPage other                   [anon:libwallpaperextensionability.z.so.bss]
    8           8           0           8           0           0           0           0           0           1           AnonPage other                   [anon:libwant.z.so.bss]
    4           0           0           0           0           0           0           4           0           1           AnonPage other                   [anon:libwebview_common.z.so.bss]
    4           0           0           0           0           0           0           4           0           1           AnonPage other                   [anon:libzlib.z.so.bss]
    6072        976         952         24          0           952         0           5056        234         100         native heap                      [anon:native_heap:brk]
    24600       1268        1199        72          0           1196        0           528         30          18          native heap                      [anon:native_heap:jemalloc meta]
    3422720     2382392     2379481     3428        0           2378964     0           25916       1101        12          native heap                      [anon:native_heap:jemalloc]
    32          32          32          0           0           32          0           0           0           1           native heap                      [anon:native_heap:meta]
    50331648    0           0           0           0           0           0           120         4           5           arkweb-pa heap                   [anon:partition_alloc]
    28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:10790]
    28          12          12          0           0           12          0           0           0           1           stack                            [anon:signal_stack:15311]
    28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:9818]
    28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:9819]
    28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:9820]
    ......
    ```
- hiprofiler: For RSS leaks, if you have determined that the leak is of the native heap, AnonPage other, FilePage other, or Ashmem type, you can use the command in Sampling Records of Heap Memory Allocation Call Stack Data to capture the stack of the heap memory allocation of the process. This helps you analyze the leak point.
- DevEco Profiler: You can use the Allocation feature of the Profiler tool in DevEco Studio to analyze the memory allocation trend and call stack of an app process to locate the specific memory leak point. For more information, see Introduction to DevEco Profiler.

#### Fault Analysis Method

- If the app crashes during debugging, you can find the log component in DevEco Studio, as shown in position 1 in the following figure. Then, click AppKilled (position 2). Click 3 to select the app process name and filter out the reasons for historical exits of the app. If the reason is RssThresholdKiller as shown in position 4, it indicates that an RSS leak occurs during app debugging.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/6Pf5TxhTRx-NXNuU3Bmhug/en-us_image_0000002823964653.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=E98724D2D1B34BA459523C8FA63B60B3EAB3AC82221A39944122C239A2EE7CA9)
- After confirming that the problem is an RSS leak, you can use the Allocation feature of the Profiler tool in DevEco Studio for analysis. For details, see Memory Analysis: Allocation. If the memory usage of the app exceeds your expectation, it can be preliminarily determined that a memory leak exists.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/ALLU3g-SRY-4C9LXfUVb1w/en-us_image_0000002795404660.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C224DB4C0D42083D5C252BA3A605D4C39671EC8B2E8BFC6CB6F985B9ECA8096)
- Expand the Memory lane. If the memory use of lanes such as Native Heap, AnonPage Other, Dev, Guard, .so, .ttf, or Stack increases significantly, it can be preliminarily determined that the problem is an RSS leak, and the specific level-2 root cause can be identified.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/lfGFZXzGSPqjqxPxiF6FvA/en-us_image_0000002823964649.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=61AEB6AABA1DEFC1195844185C70F56AF155ABB9FBFA10D282119F7D60E038C0)
- Finally, locate the memory leak point based on the level-2 root cause by combining Analyzing Memory Stack Logs.
