---
title: "Memory Leaks Caused by Oversized Native Heap Memory"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-nativeheap-fault-mode
fileName: bpta-stability-nativeheap-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > RSS Memory Leak Faults"
updated: "2026-11-23 13:54:10"
---
# Memory Leaks Caused by Oversized Native Heap Memory

#### Overview

Oversized native heap memory of an app is one of the level-2 root causes of RSS leaks. This topic describes the possible root causes of oversized native heap memory and provides case studies to help you analyze problems in the development and O&M states.

#### Root Cause

Native heap memory: In the RSS statistics, the native heap memory is the resident physical memory dynamically allocated by native code (C/C++) through the system memory allocator. For example, you can use **malloc()**, **calloc()**, **realloc()**, **free()**, **new**, or **delete** to allocate resident physical memory.

Native heap memory leak: Large native heap memory can be caused by allocated memory not being freed or excessive cache allocated, leading to RSS leaks.

The possible causes are as follows:

1. Basic object leak: The memory manually allocated using malloc() or new is not manually freed.
2. Cyclic reference: Multiple smart pointers hold each other, forming a cyclic reference. As a result, the smart pointer count is not reset to zero, leading to leaks.
3. Improper lifecycle management: System resources allocated through system APIs are not released.
4. Leaks caused by holding objects across languages: ArkTS objects hold native objects, causing native memory leaks.
5. Excessive cache: To improve performance, services retain memory through the cache mechanism. However, due to improper protection of the cache mechanism, memory leaks occur. For example, if the threshold design is improper, code process errors may occur, resulting in unexpected usage of memory in terms of both quantity and size.
6. Service overload: Services need to apply for memory, but related resources consume a large amount of memory, causing the memory usage to exceed the threshold.

#### Problem Analysis

#### Problem Analysis in the O&M State

You can analyze the lightweight smaps maintenance and debugging information in logs based on [Basic Log Analysis Method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section112542151112). If the memory of the **native heap** type is the largest, you can narrow down the RSS leak issue to a native heap memory leak issue. In addition to the general methods described in [Problem Analysis in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section174994597510), you can use the following methods to narrow down the analysis scope of the memory call stack for the large native heap memory:

- Analyze the lightweight NMD maintenance and debugging logs to check the suspicious memory leak ranges:
  1. About 127 MB (133,161,808 bytes) heap memory is allocated for the 32–48-byte request.
  2. About 336 MB (351,869,376 bytes) heap memory is allocated for the 48–64-byte request.
  ```
  LOGGER_MEMCHECK_SAMPLE_NMD_INFO
              size       allocated         nmalloc         ndalloc
  
                 8           17384          511848          509675
                16          129376          338438          330352
                32         1138816         1026155          990567
                48       133161808         1322095         1256224
                64       351869376          908151          878942
  ......
  ```
- After locating the native heap memory call stack based on Analyzing Memory Stack Logs, calculate the Bytes/Count of each memory block, filter the memory call stacks that meet the suspicious size range, and further confirm the memory leak location based on the call stack. The following figure shows the total memory (in bytes) allocated by each memory call stack and the count of allocation times.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/XlVlsKISSdu0jqF9uf2gIw/en-us_image_0000002795565612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8A8BBAFE10E34519D3E51679885D4E91763ED1B2627E802A037F9E8360DB7D3)

#### Problem Analysis in the Development State

If an RSS leak occurs, you can reproduce the issue based on the scenario and use the Allocation feature of the Profiler tool in DevEco Studio to locate the native heap memory leak issue by referring to [Problem Analysis in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section1663214591559).

#### Case Analysis

#### Case 1: Memory Allocated by malloc Is Not Freed

This case simulates a scenario where the native heap memory allocated by dynamic **malloc** is not freed, causing a native heap memory leak. As a result, the system control is triggered, causing the app to crash.

**Analysis Approach in the O&M State**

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
  ```
- Analyze smaps information, perform clustering based on the Category column, and sum up the values in the Rss and Swap columns for each type to obtain the total amount of memory allocated for each type. After sorting, it is found that the total memory of the native heap type is the largest.
  ```
     Size         Rss        Swap                Category      Counts     Name
     47136         904         872             native heap          24    [anon:native_heap:jemalloc meta]
   9186304     6041112      277404             native heap           9    [anon:native_heap:jemalloc]
  ```
- After obtaining the lightweight NMD maintenance and debugging logs and memory call stack based on Method for Obtaining Memory Stack Logs, perform further analysis by referring to Problem Analysis in the O&M State. According to the analysis of the NMD maintenance and debugging logs, 4,831,838,208 bytes are allocated for the 402,653,184-byte memory, causing RSS leaks.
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
- After obtaining the memory stack logs, you can use the Profiler tool in DevEco Studio to import the logs for further analysis of the leak point.
  - Open the Profiler component in DevEco Studio and click the button in position 1 in the following figure to import the obtained memory stack logs.
  - Click the Native Heap lane under All Heap, as shown in position 2 in the following figure.
  - Click Call Trees in position 3 to view the memory allocation call stack.
  - Click Created & Existing in position 4 to filter the memory that has been allocated but not freed and its call stack.
  - Find the memory that fails to be allocated and its call stack, as shown in position 5 in the following figure. According to the selected content, the memory stack was allocated 6 times, totaling 2.25 GB. The memory allocated at a single time was about 402,653,184 bytes, which is consistent with the result obtained from analyzing the NMD maintenance and debugging logs. This further confirms that the call stack is the leaked memory stack.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/nFXs-sM-RiqoduMNTcQPAg/en-us_image_0000002795565610.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C804AA0852BEF0C806C67F3CA4F8EF0856171C5BDBE27425750BEAF93FD632B)
- Analyze the code snippet pointed to by the memory call stack. It can be determined that the app repeatedly allocates a large amount of memory but does not free it, resulting in an RSS leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/Vl8CvWveQS2RqCpJsMBM3g/en-us_image_0000002795405668.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=10582886A61B6A0FCCAF6F7ADAB9FADEE80B1750AA67515651207F74492A683D)

**Analysis Approach in the Development State**

In the development state, you can roughly infer the scenario where the RSS leak occurs. In this case, you can try to reproduce the scenario and use the Allocation feature of the Profiler tool in DevEco Studio to capture the point where the memory usage increases abnormally. For details, see [Memory Analysis: Allocation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations).

- After the recording is complete, click the Native Heap lane in All Heap. It is found that the native heap memory usage increases abnormally.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/3_GdDdceQTubOW3uRHScKw/en-us_image_0000002824005643.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C08230C244B6CB029B9600DAE4CE5D5E3B96855C9591ACC7068D6F3B462F1D20)
- Click Call Trees in position 1 and filter Created & Existing in position 2 to find the memory block that is abnormally allocated and its memory allocation call stack. The memory allocation call stack is shown in position 3 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/fSK7AcwGRZynCpQRa4o5-g/en-us_image_0000002823965659.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=73E9C6973D19F0C5495EF2ED7047B5C5E5F6EF3768AE5A19FECBE26A6D2171D6)
- Analyze the code snippet pointed to by the memory call stack. It can be determined that the app repeatedly allocates a large amount of memory but does not free it, resulting in an RSS leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/pVBDLKd3TGiueBx-hP_mYQ/en-us_image_0000002795405670.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAD047FC31083A62208303270B4955061B03913B50BC5BA14A906739D19FA8FF)

**Suggestion**

Pairing of allocation and deallocation:

- Each time malloc() or new is called, free() or deletemust be called correspondingly.
- Release the pointer before resetting it.

Safety through exception handling and early return paths:

- Use RAII to handle abnormal branches.
- Reduce the repeated release code in multiple return paths within a function.
