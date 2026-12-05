---
title: "Overall PSS Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-extpssleak-fault-mode1
fileName: bpta-stability-extpssleak-fault-mode1
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > Overall PSS Memory Leak Faults"
updated: "2026-11-23 13:54:10"
---
# Overall PSS Memory Leak Faults

#### Introduction

The PSS, GPU, and DMA memory exclusively held by an application are the main components of the overall PSS memory of the process. Any improper use of memory will cause the overall PSS memory of the application to bloat. This topic describes the main root causes of overall PSS memory leaks in applications and provides case studies to help you analyze problems in the development and O&M states.

#### Root Cause

An overall PSS memory leak occurs when an application improperly manages the PSS, GPU, or DMA memory. As a result, the overall memory usage continuously increases and eventually exceeds the system threshold, triggering proactive system control. The possible cause is that the usage of a single type of memory is too high, or the usage of multiple types of memory exceeds the threshold.

#### Problem Analysis

When encountering an overall PSS memory leak, you can find the memory type with the highest usage analyze the memory leak accordingly by referring to the methods of analyzing problems in the [O&M](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-extpssleak-fault-mode-overreview#section20798125344614) and [development](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-extpssleak-fault-mode-overreview#section14940175311467) states.

#### Case Analysis

To intuitively demonstrate the root cause locating method for overall PSS memory leaks, the following describes the problem analysis process in the development and O&M states based on a negative case where overall PSS memory leaks occur due to excessive NativeHeap memory allocation.

#### Case: Memory Leak Caused by Excessive NativeHeap Memory Allocation

In this negative case, the NativeHeap memory allocated to the application is too large. After detecting an overall PSS memory leak in the application, the system manages and controls the application in the background. When the application is switched back to the foreground, it is found that the application is cold started.

**Analysis approach in the O&M state**

If you encounter this issue in the O&M state, perform the following steps for analysis:

1. Subscribe to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events). After a fault occurs in the application, the following event is received through event callback:
  ```
  HiAppEvent eventInfo={"domain":"OS","name":"RESOURCE_OVERLIMIT","eventType":1,"params":{"app_running_unique_id":"12202262270997654243","bundle_name":"com.example.dfx_test","bundle_version":"1.0.1","external_log":["/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1786362868260_20926.log"],"level":"kill","log_over_limit":false,"memory":{"gpu":0,"ion":0,"pss":4833588,"pss_detail":{".db":32,".hap":41828,".so":14406,".ttf":444,"anon_page_other":0,"ark ts heap":46429,"arkweb-js heap":0,"arkweb-pa heap":5,"dart heap":0,"dev":5,"file_page_other":0,"jsvm heap":0,"kotlin heap":0,"native heap":4726260,"other":0,"rn-hermes heap":0,"stack":424},"rss":0,"sys_avail_mem":10747904,"sys_free_mem":5234728,"sys_total_mem":16032868,"vss":0},"pid":20926,"resource_type":"pss_memory","time":1786362868241,"uid":20020207}}
  ```
  The following key information is analyzed from the event:
  - "bundle_name":"com.example.dfx_test" indicates that the leak process is com.example.dfx_test.
  - "resource_type":"pss_memory" indicates that it is an overall PSS memory leak.
  - "memory":{"gpu":0,"ion":0,"pss":4833588,"pss_detail":{...}} indicates that when an overall PSS memory leak occurs in the application, the application does not use the GPU or DMA memory, but uses 4833588 KB of PSS memory. As a result, the overall PSS memory leak occurs in the application process. You can further determine which subtype of memory is abnormal based on the information displayed in the pss_detail field. For example, after the pss_detail field in this event is converted into the JSON format, it can be determined that the abnormal PSS memory usage is caused by the native heap memory, which uses 4726260 KB of memory.
    ```
    "pss_detail": {
        ".db": 32,
        ".hap": 41828,
        ".so": 14406,
        ".ttf": 444,
        "anon_page_other": 0,
        "ark ts heap": 46429,
        "arkts-static heap": 15,
        "arkweb-js heap": 0,
        "arkweb-pa heap": 5,
        "dart heap": 0,
        "dev": 5,
        "file_page_other": 0,
        "jsvm heap": 0,
        "kotlin heap": 0,
        "native heap": 4726260,
        "other": 0,
        "rn-hermes heap": 0,
        "stack": 424
    },
    ```
  - "external_log":["/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1786362868260_20926.log"] indicates that the system has received a basic maintenance and debugging log about the overall PSS memory leak. You can analyze the fault log by referring to the PSS basic log analysis method to preliminarily determine which subtype of PSS memory is abnormal.
2. After obtaining the basic maintenance and debugging logs from **external_log**, find the keyword **LOGGER_MEMCHECK_SMAPS_INFO** in the fault log and read the data as follows:
  ```
                                      Shared      Shared      Private     Private                                                                 
  Size        Rss         Pss         Clean       Dirty       Clean       Dirty       Swap        SwapPss     Counts      Category                         Name
  1572612     8           8           0           0           8           0           12          0           37          AnonPage other                   [anon]                                      
  268         0           0           0           0           0           0           20          0           4           .so                              /data/storage/el1/bundle/arkwebcore/libs/arm64/libadapter_ndk_stub.so
  208580      0           0           0           0           0           0           11148       529         5           .so                              /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
  2488        0           0           0           0           0           0           168         7           4           .so                              /data/storage/el1/bundle/arkwebcore/libs/arm64/libffmpeg.so
  85380       41824       41824       0           0           41824       0           0           0           3           .hap                             /data/storage/el1/bundle/entry.hap          
  1244        392         392         0           0           392         0           44          44          4           .so                              /data/storage/el1/bundle/libs/arm64/libc++_shared.so
  1096        476         476         0           0           468         8           36          36          4           .so                              /data/storage/el1/bundle/libs/arm64/libentry.so
  40980       12          8           8           0           4           0           12          12          4           .so                              /data/storage/el1/bundle/libs/arm64/libhypersandemo.so
  20          4           4           0           0           4           0           0           0           5           .hap                             /data/storage/el2/base/files/hiappevent/databases/appevent.db-dwr
  32          32          32          0           0           32          0           0           0           1           .db                              /data/storage/el2/base/files/hiappevent/databases/appevent.db-shm
  2048        76          0           0           76          0           0           0           0           1           dev                              /dev/__parameters__/param_sec_dac           
  80          0           0           0           0           0           0           0           0           1           dev                              /dev/__parameters__/param_selinux           
  4           4           0           0           4           0           0           0           0           1           dev                              /dev/__parameters__/u:object_r:accessibility_param:s0
  4           4           0           0           4           0           0           0           0           1           dev                              /dev/__parameters__/u:object_r:ark_profile:s0
  4           0           0           0           0           0           0           4           0           1           AnonPage other                   [anon:libworkschedextension.z.so.bss]       
  4           0           0           0           0           0           0           4           4           1           AnonPage other                   [anon:libxml2.z.so.bss]                     
  72          0           0           0           0           0           0           12          0           1           AnonPage other                   [anon:libxmpsdk.so.bss]                     
  4           0           0           0           0           0           0           4           0           1           AnonPage other                   [anon:libzlib.z.so.bss]                     
  5752        136         133         4           0           132         0           5564        1117        104         native heap                      [anon:native_heap:brk]                      
  47136       952         920         36          0           916         0           896         344         24          native heap                      [anon:native_heap:jemalloc meta]            
  7354880     4657436     4655706     2188        0           4655248     0           94296       68008       11          native heap                      [anon:native_heap:jemalloc]                 
  32          0           0           0           0           0           0           32          32          1           native heap                      [anon:native_heap:meta]                     
  50331648    0           0           0           0           0           0           120         5           5           arkweb-pa heap                   [anon:partition_alloc]                      
  28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:21023]    
  ......
  ```
  Cluster all memory by memory category and sort the memory by total memory usage. Find the memory type with the highest PSS+SwapPss usage. In this example, the memory type is native heap, which occupies more than 4655706 KB PSS memory and 68008 KB SwapPss memory.
3. After obtaining the lightweight NMD maintenance and debugging and memory call stack using the [memory stack log obtaining method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section18531162841113), perform the next step by referring to [Problem Analysis in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-nativeheap-fault-mode#section151162273105).
  1. According to the following NMD maintenance and debugging logs, the application allocates 402653184 bytes of memory 12 times, totaling 4831838208 bytes. As a result, an overall PSS memory leak occurs in the app.
    ```
    ******************************
    LOGGER_MEMCHECK_SAMPLE_NMD_INFO
                size       allocated         nmalloc         ndalloc
                   8          380464          335069          287511
                  16          595840          234006          196766
                  32         4292576          288151          154008
                  48         7271040          310762          159282
                  64         7685056          567100          447021
                  80         4250640          106810           53677
                  96         1257792           32049           18947
                 112         1301552           14495            2874
                 128         2095232           27505           11136
                 160          770080            9013            4200
       ......
              393216          393216               3               2
              458752          458752               1               0
              524288         1048576               3               1
              655360          655360               6               5
              917504          917504               2               1
             1048576         2097152               3               1
             1835008         1835008               2               1
             8388608         8388608               2               1
           402653184      4831838208              12               0
    ************ endl ************
    ```
  2. Import the memory stack logs to the Profiler tool in DevEco Studio and locate the memory that is abnormally allocated and its call stack based on Problem Analysis in the O&M State, as shown in the following figure. According to the filtered memory call stack, the memory was allocated 12 times, totaling 4.5 GB. The memory allocated at a single time was about 402653184 bytes, which is consistent with the result obtained from analyzing the NMD maintenance and debugging logs. This further confirms that the call stack is the leaked memory stack.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/WNp3YakARwS0q4s6CEdGMw/en-us_image_0000002795405232.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=579DD03A610F5AAC7A2E3F04F90D16FCB9F6A27F5970315D69FADC9FB96AE525)
4. Analyze the code snippet pointed to by the memory call stack. It is found that the application repeatedly allocates large amounts of memory but does not release it, resulting in an overall PSS memory leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/EYZvyMX6TCC2AU0sSVQ9Ig/en-us_image_0000002795405238.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AFB35A68DDFEB87022F34AA309EA261AE0A31772E9D36563EE6A289E6099AB0)

**Analysis approach in the development state**

For issues in the development state, you can roughly infer the scenario where the overall PSS memory leak occurs. In this case, you can try to reproduce the scenario and use the Allocation feature of the Profiler tool in DevEco Studio to capture the point where the memory usage increases abnormally. The analysis procedure is as follows:

1. After the capture is started, traverse suspicious leak scenarios to reproduce the overall PSS memory leak issue.
2. After the recording is complete, click the **Native Heap** lane in **All Heap**. It is found that the NativeHeap memory usage increases abnormally.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/S_7kbj0NRcOHkXzKuroYUQ/en-us_image_0000002823965219.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=E46BE69122CDBFC81FEFC66A79E4B844E8003B748E972CD2F4AE02EBFF0E9E31)
3. Click the **Native Heap** lane and find the suspicious memory call stack by referring to the [memory stack log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515), as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/iSq8_cpZTXeT69SB6adcpQ/en-us_image_0000002823965221.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=8243B6DDACF6E04EFA2C224766A7EF7D8B91C50B37A3E6231E57129C5DE672CD)
4. Analyze the code snippet pointed to by the memory call stack. It is found that the application repeatedly allocates large amounts of memory but does not release it, resulting in an overall PSS memory leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/JQjF8OnhT9qWPJeOhDjsHQ/en-us_image_0000002795565170.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC51533144B1C8E6B0E626516BA5FD5D8D45D8D97EF4A4D92ADD54AFB770F245)

**Handling suggestions**

Pairing of allocation and release:

- Each malloc() or new must have a corresponding free() or delete.
- Release the pointer before resetting it.

Exception safety and early return paths:

- Use RAII to handle abnormal branches.
- Reduce the repeated release code in multiple return paths within a function.
