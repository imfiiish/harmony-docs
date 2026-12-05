---
title: "Overview of Overall PSS Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-extpssleak-fault-mode-overreview
fileName: bpta-stability-extpssleak-fault-mode-overreview
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > Overall PSS Memory Leak Faults"
updated: "2026-11-23 13:54:07"
---
# Overview of Overall PSS Memory Leak Faults

The system periodically monitors the overall PSS memory usage of an application. If the overall PSS memory usage of the application exceeds the threshold, the system captures maintenance and debugging logs and notifies the application of the resource leak event. If the application does not deallocate memory in a timely manner after being switched to the background, the system will manage and control the application. This topic provides approaches on analyzing and locating overall PSS memory leaks. It aims to systematically sort out common root causes and analysis methods of memory leaks, and guide you to establish good memory usage habits during coding. The following describes the details:

- Overall PSS memory leak faults: The system periodically monitors the overall memory usage of application processes. If the application processes do not properly manage the DMA, PSS, and GPU memory, the overall memory usage of the application processes will increase and exceed the system control threshold. The system manages and controls the application processes in the background, causing faults such as background service interruption and cold start. This topic describes how to analyze the overall PSS memory leaks in the development and O&M states, and demonstrates the analysis method through a typical case where the PSS memory leaks because the PSS is too large.

#### Basic Concepts and Fault Detection Mechanism of Overall PSS Memory Leaks

#### Concepts of Overall PSS Memory and Memory Leaks

- Overall PSS memory: total memory occupied by an application, including the PSS, DMA, and GPU memory.
- DMA memory: On HarmonyOS, the DMA memory refers to the RAM memory allocated by the DMA driver and can be shared and accessed by multiple processes and hardware devices. For details, see Concepts of DMA Memory and Memory Leaks.
- GPU memory: dedicated onboard GPU memory or graphics/computing buffer resources managed by the unified buffer. For details, see Basic Concepts of GPU Memory.
- PSS memory: total physical memory actually occupied by a process. The calculation method is as follows: Allocate the shared part of the RSS and swap memory based on the number of processes that use the memory, and then add the allocated part to the private memory of the processes.

#### Obtaining the Overall PSS Memory Size

You can obtain the PSS, DMA, and GPU memory usage of an application, calculate the total memory usage of the process, and compare it with the expected total memory usage to determine whether an overall PSS memory leak occurs in the application. The methods for obtaining the memory sizes are as follows:

- PSS: Use the hidebug.getPss() method to read the PSS memory size currently used by the process.
- GPU: For details, see Obtaining the GPU Memory Size.
- DMA: For details, see Obtaining the DMA Memory Size.

#### Principles of Overall PSS Memory Leak Detection

The system periodically monitors the overall PSS memory usage of an application. If the overall PSS memory usage of the application exceeds the preset threshold, the system determines that an overall PSS memory leak occurs in the application. For an application where an overall PSS memory leak occurs, the system performs the following operations based on whether the application is in the foreground or background:

- If the application is in the background when the leak is detected, the system directly manages the application.
- If the application is in the foreground when the leak is detected, the system waits for the application to switch to the background. After a period of time, the system performs a second verification on the overall PSS memory usage of the application.

#### Fault Detection

You can subscribe to related fault events as required:

- Subscribe to resource leak events. The fault event contains the overall PSS memory and each subtype of memory allocated by the application. In addition, basic maintenance and debugging logs such as Smaps, DMA, and GPU logs are attached based on the memory distribution when the application fault occurs. You can further analyze the improvement direction based on the information and maintenance and debugging logs provided by the fault event.
- Subscribe to application killed events. The system will manage and control the application that encounters an overall PSS memory leak. In this case, the cause of the event is ResourceLeak(PSSSoftLeak) or ResourceLeak(PSSLeak). By subscribing to this event, you can quickly determine the fault type. You can also analyze the proportion of this type of fault to all faults by aggregating it with other application killed events.

#### Subscribing to Resource Leak Events

By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), you can detect overall PSS memory leaks in your application. If the value of **resource_type** in the event argument is **pss_memory**, an overall PSS memory leak has occurred in the application process. Example of the received resource leak event:

```
HiAppEvent onReceive: domain=OS
HiAppEvent eventName=RESOURCE_OVERLIMIT
HiAppEvent eventInfo={"domain":"OS","name":"RESOURCE_OVERLIMIT","eventType":1,"params":{"app_running_unique_id":"3385906026137528975","bundle_name":"com.example.lk","bundle_version":"1.0.0","external_log":["/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1786179535693_21146.log","/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1786179535694_21146.log"],"level":"kill","log_over_limit":false,"memory":{"gpu":0,"ion":980344,"pss":2621223,"pss_detail":{".db":16,".hap":348,".so":14309,".ttf":219,"anon_page_other":1536012,"ark ts heap":5662,"arkweb-js heap":0,"arkweb-pa heap":5,"dart heap":0,"dev":22,"file_page_other":0,"jsvm heap":0,"kotlin heap":0,"native heap":25676,"other":0,"rn-hermes heap":0,"stack":404},"rss":0,"sys_avail_mem":10969088,"sys_free_mem":4494312,"sys_total_mem":16032868,"vss":0},"page_switch_log":"[\"/data/storage/el2/log/page_switch/snapshot/page_switch-com.example.lk-2-1-20260808165855680.log\",\"/data/storage/el2/log/page_switch/snapshot/page_switch-com.example.lk-1-2-20260808165855680.log\"]","pid":21146,"resource_type":"pss_memory","time":1786179535680,"uid":20020205}}
```

The following are valid information extracted from the received resource leak event:

- The value of the resource_type field is pss_memory, indicating that the resource leak is an overall PSS memory leak.
- The value of the external_log field is ["/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1786179535693_21146.log","/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1786179535694_21146.log"], which is the path to the overall PSS memory leak log.
  By default, the resource leak log delivered by the system through HiAppEvent cannot be distinguished by file name. You need to search for keywords to confirm the memory maintenance and debugging information contained in the log. You are advised to enable the **useRefinedLogFileName** parameter in **resourceoverlimitpolicy** to enable the refined naming feature for resource leak logs. For details, see [configEventPolicy Parameter Settings](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-resourceleak-events#configeventpolicy-parameter-settings). After this feature is enabled, you can directly identify the log usage based on the file name and infer the maintenance and debugging information.
- The value of the memory field is {"gpu":0,"ion":980344,"pss":2621223,"pss_detail":{......},"rss":0,"sys_avail_mem":10969088,"sys_free_mem":4494312,"sys_total_mem":16032868,"vss":0}. After the value is formatted in JSON format, the result is as follows:
  ```
  "memory": {
      "gpu": 0,
      "ion": 980344,
      "pss": 2621223,
      "pss_detail": {
          ".db": 16,
          ".hap": 348,
          ".so": 14309,
          ".ttf": 219,
          "anon_page_other": 1536012,
          "ark ts heap": 5662,
          "arkweb-js heap": 0,
          "arkweb-pa heap": 5,
          "dart heap": 0,
          "dev": 22,
          "file_page_other": 0,
          "jsvm heap": 0,
          "kotlin heap": 0,
          "native heap": 25676,
          "other": 0,
          "rn-hermes heap": 0,
          "stack": 404
      },
      "rss": 0,
      "sys_avail_mem": 10969088,
      "sys_free_mem": 4494312,
      "sys_total_mem": 16032868,
      "vss": 0
  },
  ```
  According to **"pss":2621223**, the PSS memory usage of the application is about 2621223 KB, which is the main cause of the overall PSS memory leak. According to **"ion": 980344**, the DMA memory usage of the application is about 980344 KB, which is the secondary cause of the overall PSS memory leak.

#### Subscribing to Application Killed Events

After an application triggers an overall PSS memory leak, you can subscribe to [application killed events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-killed-events) to monitor the system control cause. If the cause is **ResourceLeak(PSSSoftLeak)** or **ResourceLeak(PSSLeak)**, an overall PSS memory leak has occurred in the application. You can learn more about the fault parameter details by referring to [params](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-killed-events#params).

The following is an example of the application killed event received by the application when the control reason is **ResourceLeak(PSSLeak)**:

```
HiAppEvent eventInfo={"domain":"OS","name":"APP_KILLED","eventType":2,"params":{"app_running_unique_id":"616930575450354120","bundle_version":"1.0.1","foreground":false,"reason":"ResourceLeak(PSSLeak)","time":1777877700534}}
```

In the example, the value of the **reason** field is **ResourceLeak(PSSLeak)**, and the value of the **foreground** field is **false**. This indicates that the overall PSS memory usage of the application exceeds the system control threshold when the application is running in the background, and the system controls the application in the background.

1. Both **ResourceLeak(PSSSoftLeak)** and **ResourceLeak(PSSLeak)** indicate that the overall PSS memory usage of the application is too high, and the system controls the application in the background. You do not need to pay attention to the differences between the two reasons.

2. If an application triggers multiple fault reports within the same lifecycle, these fault events will have the same **app_running_unique_id**. You can use this ID to associate multiple faults that occur in the application.

#### Log Specifications and Log Obtaining

After detecting an overall PSS memory leak in an application, the system sends the captured fault logs to the application sandbox through a [resource leak event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events). You can find the log path from the **external_log** field of the fault event and analyze the extracted maintenance and debugging logs.

#### Log Specifications

For overall PSS memory leak faults, you can analyze the problem based on the following maintenance and debugging logs:

- Smaps logs: used to analyze the detailed PSS memory distribution of processes when a memory leak occurs. For details, see the maintenance and debugging information under the LOGGER_MEMCHECK_SMAPS_INFO field in Memory Maintenance and Debugging.
- Lightweight NMD maintenance and debugging logs: used to analyze the detailed NativeHeap memory distribution of processes. For details, see the maintenance and debugging information under the LOGGER_MEMCHECK_SAMPLE_NMD_INFO field in Memory Maintenance and Debugging.
- jemalloc snapshot details: used to analyze the detailed NativeHeap memory distribution of processes. For details, see the maintenance and debugging information under the LOGGER_MEMCHECK_DETIAL_INFO field in Memory Maintenance and Debugging.
- Basic GPU memory maintenance and debugging log: records the detailed distribution of GPU memory allocated by applications. For details, see the gpu/gpu_rs memory leak maintenance and debugging information in Log Specifications of ashmem/ION/GPU/GPU_RS Memory Leaks.
- Basic DMA memory maintenance and debugging log: records the detailed distribution of DMA memory allocated by applications. For details, see the DMA memory leak maintenance and debugging information in Log Specifications of ashmem/ION/GPU/GPU_RS Memory Leaks.
- Memory stack log: records the call stack of the memory allocated by the process during stack capture. The system determines the type and range of the memory to be captured based on the currently occupied PSS, GPU, and DMA memory sizes.

#### Obtaining Memory Stack Logs

By default, the maintenance and debugging logs for overall PSS memory leaks include basic maintenance and debugging logs such as smaps and jemalloc snapshot details. To further locate the code line, you can obtain the memory stack logs for further analysis by referring to the following methods:

- The application can listen for the size of the overall PSS memory through Obtaining the Overall PSS Memory Size and determine the memory type with the highest usage. At a proper time, the application can call the OH_HiDebug_StartProfiler() method to proactively collect the memory call stack logs of the corresponding memory type.
- Based on the user description, page switch logs, or logs in the resource leak event, you can infer the fault reproduction path. Then, use the Allocation function of the Profiler tool in DevEco Studio to capture the related memory call stack logs.

#### Problem Analysis in the O&M State

For an overall PSS memory leak fault in the O&M state, you can find the memory type with the highest usage based on the memory information provided in the event by referring to [Subscribing to Resource Leak Events](#section151162273105). You can preferentially analyze the top memory usage issues based on the obtained maintenance and debugging logs. The following table lists the memory types and their analysis methods.

| Memory Type | Analysis Method |
| --- | --- |
| PSS | Determine the level-2 root cause by referring to [PSS Basic Log Analysis Method](#section28196459359). If the application memory stack maintenance and debugging logs have been obtained using the [memory stack log obtaining method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section18531162841113), locate the leak point using the [memory stack log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515). |
| DMA | Locate the memory leak point by referring to the DMA memory leak [analysis method in the O&M state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section10889164472315). |
| GPU | Locate the memory leak point by referring to the GPU memory leak [analysis method in the O&M state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gpuleak-fault-mode-overreview#section1045562816). |

#### PSS Basic Log Analysis Method

For PSS memory leaks, you can preferentially analyze smaps logs to locate the problem to level-2 root causes such as oversized NativeHeap and oversized anonymous mapping.

Cluster all memory by memory category and sort the memory by total memory usage. Find the memory type with the highest PSS+SwapPss usage and determine the level-2 root cause of the memory leak based on the [basic log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section112542151112). For example, from the following maintenance and debugging information, you can determine that the **AnonPage other** type of memory uses 9947148 KB of PSS memory and 292948 KB of SwapPss memory, which is the highest. You can determine that the level-2 root cause of this problem is that the mapping of other anonymous pages is large. For details about how to locate the fault, see [Memory Leaks Caused by Oversized Anonymous Mapping](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-anon-fault-mode).

```
                                    Shared      Shared      Private     Private
Size        Rss         Pss         Clean       Dirty       Clean       Dirty       Swap        SwapPss     Counts      Category                         Name
11812668    9947148     9947148     0           0           9947148     0           292960      292948      47          AnonPage other                   [anon]
268         0           0           0           0           0           0           20          0           4           .so                              /data/storage/el1/bundle/arkwebcore/libs/arm64/libadapter_ndk_stub.so
208580      0           0           0           0           0           0           11148       617         5           .so                              /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
2488        0           0           0           0           0           0           168         9           4           .so                              /data/storage/el1/bundle/arkwebcore/libs/arm64/libffmpeg.so
85360       16          16          0           0           16          0           0           0           3           .hap                             /data/storage/el1/bundle/entry.hap
1244        160         160         0           0           144         16          28          28          4           .so                              /data/storage/el1/bundle/libs/arm64/libc++_shared.so
1080        324         324         0           0           312         12          32          32          4           .so                              /data/storage/el1/bundle/libs/arm64/libentry.so
40980       12          8           8           0           4           0           12          12          4           .so                              /data/storage/el1/bundle/libs/arm64/libhypersandemo.so
20          0           0           0           0           0           0           0           0           5           .hap                             /data/storage/el2/base/files/hiappevent/databases/appevent.db-dwr
32          32          32          0           0           32          0           0           0           1           .db                              /data/storage/el2/base/files/hiappevent/databases/appevent.db-shm
2048        76          0           0           76          0           0           0           0           1           dev                              /dev/__parameters__/param_sec_dac
80          0           0           0           0           0           0           0           0           1           dev                              /dev/__parameters__/param_selinux
4           4           0           0           4           0           0           0           0           1           dev                              /dev/__parameters__/u:object_r:accessibility_param:s0
......
```

#### Problem Analysis in the Development State

For overall PSS memory leak issues encountered during development and verification or in known scenarios in the O&M state, you can use the Allocation feature of the Profiler tool and the hidumper tool in DevEco Studio to reproduce the issue locally and capture maintenance and debugging logs for analysis.

#### Fault Analysis Tools

- hidumper: During the locating and analysis of memory leak issues, you can run the following commands to capture maintenance and debugging logs to facilitate fault locating:
  - Run the hidumper --mem pid command in Querying Process Memory to obtain the memory usage of a specified process. pid indicates the specified process ID.
  - Run the hidumper --mem-smaps pid command in Querying Process Memory to obtain the detailed memory usage of a specified process. pid indicates the specified process ID. You can preliminarily analyze the PSS memory leak problem by referring to PSS Basic Log Analysis Method. The command output is as follows:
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
    2048        72          0           0           72          0           0           0           0           1           dev                              /dev/__parameters__/param_sec_dac
    80          0           0           0           0           0           0           0           0           1           dev                              /dev/__parameters__/param_selinux
    4           4           0           0           4           0           0           0           0           1           dev                              /dev/__parameters__/u:object_r:accessibility_param:s0
    4           4           0           0           4           0           0           0           0           1           dev                              /dev/__parameters__/u:object_r:ark_profile:s0
    4           4           4           0           0           4           0           0           0           1           AnonPage other                   [anon:libwifi_utils.z.so.bss]
    4           0           0           0           0           0           0           4           0           1           AnonPage other                   [anon:libwindowstageani_kit.z.so.bss]
    16          12          12          0           0           12          0           4           0           1           AnonPage other                   [anon:libwm.z.so.bss]
    4           4           4           0           0           4           0           0           0           1           AnonPage other                   [anon:libwmutil.z.so.bss]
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
  - Run the hidumper --mem pid --show-dmabuf command in Querying Process Memory to obtain the memory usage of a specified PID and print the detailed DMA memory information. The detailed information about the DMA memory obtained is equivalent to the DMA memory leak fault log obtained through Subscribing to Resource Leak Events. You can preliminarily analyze the DMA memory usage problem by referring to the basic DMA memory log analysis method. The command output is as follows:
    ```
    -------------------------------[memory]-------------------------------
    
                                 Pss         Shared         Shared        Private        Private           Swap        SwapPss           Heap           Heap           Heap
                               Total          Clean          Dirty          Clean          Dirty          Total          Total           Size          Alloc           Free
                              ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )
                     ------------------------------------------------------------------------------------------------------------------------------------------------------
                   GL        1680540              0              0              0        1680540              0              0              0              0              0
                Graph        3534416              0              0              0        3534416              0              0              0              0              0
          ark ts heap           1625           6144              0           1304              0           5992           5992              0              0              0
                guard              0              0              0              0              0              0              0              0              0              0
          native heap          34510          37160              0          32652              0          24412          24080          89600          85130           5389
                 .hap           1620              0              0           1616              4              0              0              0              0              0
       AnonPage other          97850           5732              8          97640              0          10864          10832              0              0              0
                stack           1256              0              0           1256              0             28             28              0              0              0
                  .db            128              0              0            128              0              0              0              0              0              0
                  .so          56735          83004          27968          33336           2732           4252            138              0              0              0
                  dev             21              0            356             16              0              0              0              0              0              0
                 .ttf            379           1496              0              0              0              0              0              0              0              0
       FilePage other          15407           3192           6384          12100           1156              8              0              0              0              0
    -----------------------------------------------------------------------------------------------------------------------------------------------------------------------
                Total        5465570         137004          34716         180048        5218848          45556          41070          89600          85130           5389
    
    native heap:
      jemalloc meta:           874            472              0            848              0            520            493              0              0              0
      jemalloc heap:         32372          31492              0          30772              0          23604          23376              0              0              0
           brk heap:          1248           5196              0           1016              0            272            195              0              0              0
          musl heap:            16              0              0             16              0             16             16              0              0              0
    
    Purgeable:
            PurgSum:0 kB
            PurgPin:0 kB
    
    DMA:
                Dma:3534416 kB
    Process                pid          fd         size_bytes        ino         exp_pid        exp_task_comm         buf_name        exp_name               buf_type           leak_type
    xample.dfx_test        23338        72         101122048         762         22851          allocator_host        NULL            mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
    xample.dfx_test        23338        76         101122048         763         22851          allocator_host        23338           mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
    xample.dfx_test        23338        78         101122048         764         22851          allocator_host        NULL            mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
    xample.dfx_test        23338        82         101122048         765         22851          allocator_host        NULL            mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
    xample.dfx_test        23338        96         101122048         766         22851          allocator_host        23338           mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
    xample.dfx_test        23338        98         101122048         767         22851          allocator_host        23338           mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
    xample.dfx_test        23338        108        101122048         768         22851          allocator_host        23338           mm_heap_helpers        xcomponent         xcomponent-s-surfaceView
    xample.dfx_test        23338        290        13418496          821         1428           allocator_host        23338           mm_heap_helpers        web                web-surface-282
    xample.dfx_test        23338        294        13418496          822         1428           allocator_host        23338           mm_heap_helpers        web                web-surface-311
    xample.dfx_test        23338        305        13418496          823         1428           allocator_host        23338           mm_heap_helpers        web                web-surface-302
    xample.dfx_test        23338        308        13418496          824         1428           allocator_host        23338           mm_heap_helpers        web                web-surface-309
    xample.dfx_test        23338        312        13418496          825         1428           allocator_host        23338           mm_heap_helpers        web                web-surface-320
    ......
    
    Ashmem:
    Total Ashmem:3372 kB
    ```
  - Run the hidumper --mem pid --show-gpumem command in Querying Process Memory to obtain the memory usage of a specified PID and print the detailed GPU memory information. For details, see the description of the GPU memory leak field in Specifications of ashmem/ION/GPU/GPU_RS Memory Leaks. You can preliminarily analyze the GPU memory usage by referring to the basic GPU memory maintenance and debugging analysis methods. The command output is as follows:
    ```
    # hidumper --mem 55126 --show-gpumem
    
    -------------------------------[memory]-------------------------------
    
                                 Pss         Shared         Shared        Private        Private           Swap        SwapPss           Heap           Heap           Heap
                               Total          Clean          Dirty          Clean          Dirty          Total          Total           Size          Alloc           Free
                              ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )         ( kB )
                     ------------------------------------------------------------------------------------------------------------------------------------------------------
                   GL        1030592              0              0              0        1030592              0              0              0              0              0
                Graph              0              0              0              0              0              0              0              0              0              0
          ark ts heap           2474           1112              0           2380              0           7320           6459              0              0              0
    arkts-static heap              0              0              0              0              0            340             11              0              0              0
                guard              0              0              0              0              0              0              0              0              0              0
          native heap          16836           1992              0          16440              0          50128          17561          65396          63523           2022
                 .hap            356              0              0            356              0              0              0              0              0              0
       AnonPage other           1728            236              0           1680              0           6776            784              0              0              0
                stack            324              0              0            324              0             80             80              0              0              0
                  .db             12              0              0             12              0              0              0              0              0              0
                  .so          11072          59652           3348            960            480          33172           1559              0              0              0
                  dev              7              0            328              4              0              0              0              0              0              0
                 .ttf            294           1336              0              0              0              0              0              0              0              0
       arkweb-pa heap              0              0              0              0              0            120              4              0              0              0
       FilePage other           1379           4068            284            256             24           3564            130              0              0              0
    -----------------------------------------------------------------------------------------------------------------------------------------------------------------------
                Total        1091662          68396           3960          22412        1031096         101500          26588          65396          63523           2022
    
    native heap:
      jemalloc meta:           706             48              0            700              0            876            281              0              0              0
      jemalloc heap:         15365           1936              0          14976              0          44248          16770              0              0              0
           brk heap:           749              8              0            748              0           4988            494              0              0              0
          musl heap:            16              0              0             16              0             16             16              0              0              0
    
    Purgeable:
            PurgSum:0 kB
            PurgPin:0 kB
    
    DMA:
                Dma:0 kB
    
    Ashmem:
    Total Ashmem:16 kB
    
    GPU:
    ctx_227      55126      55126 used summary:1053216768 grow:0 driver:3776512 kmd:1695744 jit:0 map:210 0 0 bg:0
    com.example.dfx_test
    Total U(device): 1048610050
    Total A(device): 1049436160
    Total P(device): 0
    Total U(host): 399432
    Total A(host): 614400
    Total P(host): 0
    C: cq memory(not in total memory) : 4096
    
    C: host default memory (Total memory: 208904)
      5:                    5 / 80
      6:                    5 / 240
      7:                  146 / 9472
      8:                   19 / 2912
      9:                  222 / 84288
     10:                  203 / 104840
     11:                    5 / 7072
    
    C: host internal memory (Total memory: 190528)
      7:                  458 / 43968
      8:                  204 / 26112
      9:                  224 / 71808
     10:                    5 / 4360
     11:                    4 / 6208
     16:                    1 / 38072
    
    C: gles default device (Total memory: 14721)
      1:                    1 / 1
      6:                    1 / 32
      7:                    4 / 256
      8:                    1 / 160
     10:                    1 / 512
     11:                    1 / 1024
     12:                    1 / 2048
     14:                    1 / 10688
    ```
- hiprofiler: You can run commands to capture the memory stack based on the memory usage distribution of the application process to analyze the leak point.
- DevEco Profiler: You can use the Allocation feature of the Profiler tool in DevEco Studio to analyze the memory allocation trend, memory usage distribution, and memory allocation call stack of the application process to locate the specific leak point. For more information, see Introduction to DevEco Profiler.

The hidumper command line tool is mainly used to observe the memory usage of applications and the memory usage distribution of processes in real time, but it cannot help you directly locate memory leaks. The hiprofiler command line tool can only capture memory stack logs for a preset duration and does not provide a graphical user interface (GUI). It is mainly used in pressure test scenarios to periodically capture maintenance and debugging logs using scripts. The Profiler optimization feature of DevEco Studio not only graphically displays the memory growth trend of an application, but also captures the memory requested by the application and the corresponding memory call stack during the recording process for direct analysis. Therefore, it is recommended that you use the DevEco Profiler optimization tool to analyze overall PSS memory leaks during development.

#### Fault Analysis Method

During debugging, if you encounter background service interruption or cold start issues of an application, you can by detect whether an overall PSS memory leak occurs by [Subscribing to Application Killed Events](#section19969124021018) or [Subscribing to Resource Leak Events](#section151162273105). You can then determine the top root cause of the overall PSS memory leak based on the **memory** field in the resource leak event. You can capture and analyze maintenance and debugging logs based on the determined top memory type and the corresponding analysis method. The following table lists the memory types and their analysis methods.

| Top Memory Type | Analysis Method |
| --- | --- |
| PSS | PSS is the RSS memory after deduplication. Therefore, you can refer to the RSS memory leak [fault analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section2982114911114). |
| DMA | Refer to the DMA memory leak [fault analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-dmaleak-fault-mode-overreview#section198045621516). |
| GPU | Refer to the GPU memory leak [fault analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gpuleak-fault-mode-overreview#section113804961519). |
