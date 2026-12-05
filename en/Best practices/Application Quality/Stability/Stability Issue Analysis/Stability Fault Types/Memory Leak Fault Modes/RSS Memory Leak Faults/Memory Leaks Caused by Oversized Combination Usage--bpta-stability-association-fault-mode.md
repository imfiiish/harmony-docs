---
title: "Memory Leaks Caused by Oversized Combination Usage"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-association-fault-mode
fileName: bpta-stability-association-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > RSS Memory Leak Faults"
updated: "2026-11-23 13:54:19"
---
# Memory Leaks Caused by Oversized Combination Usage

#### Introduction

Single-type issues such as oversized NativeHeap, anonymous mapping, and file mapping may not necessarily trigger RSS leak control. When these single-type issues accumulate, it is very likely that the system threshold will be exceeded, which will also cause RSS memory leaks. This topic focuses on the scenario where the combined memory usage is too large and provides analysis methods and optimization suggestions.

#### Problem Analysis

#### Problem Analysis in the O&M State

You can analyze the lightweight Smaps maintenance and debugging logs by referring to the [basic log analysis methods](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section112542151112). Cluster all memory by memory category and sort the memory by total usage. Select the top 3 memory categories as the focus of this problem analysis. After obtaining the memory stack logs using the [memory stack log obtaining method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section18531162841113), you can use the [memory stack log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515) to analyze the call stack and find optimization points.

If the suspected memory type is NativeHeap, you can also analyze the problem by referring to the [problem analysis method in the O&M state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section174994597510).

#### Problem Analysis in the Development State

If an RSS memory leak occurs in the application, find the top 3 memory types by referring to the [analysis method in the development state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section1663214591559). Then, analyze the recorded memory call stack based on the [memory stack log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515) to determine the suspicious memory leak point.

#### Case Analysis

To intuitively demonstrate the method of locating memory leaks caused by excessive combinations, the following describes the analysis process in the development and O&M states based on a negative case where memory leaks occur due to excessive combinations of NativeHeap and anonymous mappings.

#### Case: Memory Leak Caused by Excessive Combinations of NativeHeap and Anonymous Mappings

In this negative case, the NativeHeap memory and the combination of anonymous mappings are excessively large. After detecting an RSS memory leak in the application, the system manages and controls the application in the foreground. As a result, the application crashes.

**Analysis approach in the O&M state**

- By subscribing to resource leak events, you can receive the fault log /data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log in the sandbox.
- Find the keyword LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO in the fault log and read the data as follows:
  ```
  LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO
      Size         Rss        Swap                Category      Counts    Name
       512           0          52       arkts-static heap           2    [anon:ArkTs Static Object Space]
       512           0         288       arkts-static heap           2    [anon:ArkTs Static Non Movable Space]
   4150716     2253640       18176          AnonPage other          61    [anon]
   1778944         120         804             ark ts heap          19    [anon:ArkTS Heap]
      3328         232        2380             ark ts heap           4    [anon:ArkTS Heapnon movable space]
       512           8           8             ark ts heap           2    [anon:ArkTS Heapread only space]
       256           4          44             ark ts heap           1    [anon:ArkTS Heapshared non movable space]
       256          28          20             ark ts heap           1    [anon:ArkTS Heapshared read only space]
     40960           0       40480             ark ts heap           1    [anon:ArkTS Heapshared huge object space]
      6144         292        5740             ark ts heap           1    [anon:ArkTS Heapappspawn space]
      1792         236        1196             ark ts heap           6    [anon:ArkTS Heapsemi space]
      2560         188        1540             ark ts heap           8    [anon:ArkTS Heapshared appspawn space]
       256         104         120             ark ts heap           1    [anon:ArkTS Heapshared old space]
  33554432           0         120          arkweb-pa heap           5    [anon:partition_alloc]
       148         144           4          FilePage other           4    /system/bin/appspawn
        36          20          16             native heap           1    [anon:native_heap:meta]
      2180        1852          20                     .so           4    /system/lib/ld-musl-aarch64.so.1
      2992          60          20          AnonPage other           1    [anon:ld-musl-aarch64.so.1.bss]
        28           8          12                     .so           4    /system/lib64/chipset-sdk-sp/libclang_rt.ubsan_minimal.so
         4           0           4          AnonPage other           1    [anon:ArkTS Code:/etc/abc/framework/arkCommon.abc]
     34844         980        1020             native heap          21    [anon:native_heap:jemalloc meta]
   7391744     3783808      989812             native heap          16    [anon:native_heap:jemalloc]
       284         256           8                     .so           4    /system/lib64/chipset-sdk-sp/libunwinder.z.so
         8           8           0          AnonPage other           1    [anon:libunwinder.z.so.bss]
        84          80           0                     .so           4    /system/lib64/chipset-sdk-sp/libhitrace_meter.so
         4           4           0          AnonPage other           1    [anon:libhitrace_meter.so.bss]
  ......
  ```
- Analyze the Smaps maintenance and debugging logs, perform clustering based on the Category column, and sum up the values in the Rss and Swap columns for each type of memory to obtain the total amount of memory requested for each type. After sorting, it is found that the NativeHeap heap memory (about 4.5 GB) and anonymous mapped memory (about 2.1 GB) occupy the largest proportion.
  ```
     Size         Rss        Swap                Category      Counts    Name
   4150716     2253640       18176          AnonPage other          61    [anon]
  ......
     34844         980        1020             native heap          21    [anon:native_heap:jemalloc meta]
   7391744     3783808      989812             native heap          16    [anon:native_heap:jemalloc]
  ......
  ```
- Analyze the NativeHeap memory that occupies the most space first. Obtain the lightweight NMD maintenance and debugging logs and memory call stack by referring to the method of obtaining memory stack logs. Then, perform further analysis based on the problem analysis approach in the O&M state.
  - According to the following NMD maintenance and debugging logs, 4831838208 bytes were allocated for the 402653184-byte memory, resulting in excessive NativeHeap memory usage.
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
  - Select the Native Heap lane and find the memory for which the memory allocation is abnormal and its call stack, as shown in the following figure. For details, see the memory stack log analysis method. As shown in the figure, the memory stack allocated 12 memory blocks of 402653184 bytes, totaling 4.5 GB. This is consistent with the result obtained from analyzing the NMD maintenance and debugging logs, further confirming that this call stack is the one that leaks memory.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/Nl7ilqAyQDejkKr6lOsyPg/en-us_image_0000002823964709.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=00ABE381FBC40DBCF13E6CE858F7A60DC412A32779470415ECC96F42E4A5A217)
  - Analyze the code snippet pointed to by the memory call stack. It is found that the application is repeatedly allocating large amounts of memory but not releasing it. As a result, the NativeHeap memory usage becomes excessively high. The code snippet pointed to by the memory call stack is shown in the following figure.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/2svj5EJ0QEOzSgKIxV7KyA/en-us_image_0000002795404718.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=875B8C0F03A32CFE186F830AA4480FA475A453CC7055107BBFC0BC55DBD62554)
- Analyze the second largest anonymous page memory usage and find the cause of the excessively large anonymous mapping. The procedure is as follows:
  - Select VM:others lane and sort the lanes in descending order by Bytes by referring to the memory stack log analysis method. Find the memory for which the memory allocation is abnormal and its call stack, as shown in the following figure.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/XpZnFCj_SNSnqqykvFC9gw/en-us_image_0000002795564664.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE063817133E6E4E580861D542DCEE76750CA1D5CC303B253AC68A062376B2D5)
  - Analyze the code snippet pointed to by the memory call stack. It is found that the application allocates a large amount of anonymous page memory at a time using the MmapMemoryLeak() function at the native layer and does not release it. The anonymous page memory is too large due to excessive memory allocation. The code snippet pointed to by the memory call stack is shown in the following figure.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/VArFn171Q7WkjVENwJvFKg/en-us_image_0000002795564662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD3D1ACCABABEAA76B6F19ADD9ADA72DDEA1DF4146D4A3D3967C81597C4F05EC)

**Analysis approach in the development state**

For issues in the development state, you can roughly infer the test scenario where the RSS memory leak occurs. Try to reproduce this scenario and use the Allocation feature of the Profiler tool in DevEco Studio to capture the abnormal increase points of memory. The analysis procedure is as follows:

- After the recording is complete, click the options button of Memory in position 1 in the following figure to expand and observe the memory types, and select all memory check boxes except GL and Graph in position 2.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/VzbSR1DaSvKlgCwRkJtKSw/en-us_image_0000002824004699.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=21C91890B5835D917E5FBEEA65012CF10FA4ACE6EE3D17C163C6250763FB1FF8)
- Expand the Memory lane and observe the memory usage and growth trend of each memory type at each moment. As shown in the following figure, the Native Heap and AnonPage Other lanes have a significant growth trend. You should check whether memory leak occurs in these two lanes first.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/n0qAyX1BSzC-w_rcu0qZDQ/en-us_image_0000002795564656.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=081BFF8757F3190153F2F403FB4F0FE192C8731A496BC189AF3E462B528B5293)

- Select the Native Heap lane and find the abnormally allocated memory and its call stack, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/Kro2-t95RR6n2-ddTEoLuA/en-us_image_0000002795564666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=873EAED758E5B353E76ED6006E63B654346E86E10D325C22A4B37B6DA2F69034)
- Analyze the code snippet pointed to by the memory call stack. It is found that the application is repeatedly allocating large amounts of memory but not releasing it. As a result, the NativeHeap memory usage becomes excessively high. The code snippet pointed to by the memory call stack is shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/XmJa8wStS6m2xXbjKufCog/en-us_image_0000002824004695.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=B73E7E7298A56F8E8AA66A187F73D676202A14F60FB92D52C40C3E6DDCADC2A5)
- Select the VM:others lane and sort the data in descending order by the Sizes column. Find the memory for which the allocation is abnormal and its call stack, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/BOMOfV06SPSITMymUrqbug/en-us_image_0000002824004701.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=850468FCD2B37D2800522F591F95C04679CC0A2D2196CF1AF8CAFBE4660B5DDA)
- Analyze the code snippet pointed to by the memory call stack. It is found that the application allocates a large amount of anonymous page memory at a time using the MmapMemoryLeak() function at the native layer and does not release it. The anonymous page memory is too large due to excessive memory allocation. The code snippet pointed to by the memory call stack is shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/7WWTjh4bQnC7GKInzAl9eQ/en-us_image_0000002823964719.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=45EDE46E9EA08FE4AA8F169605BA97FD2A6A4188C1ECEFB0C95999E897B793D2)

**Suggestion**

If the NativeHeap memory is too large, allocation and deallocation must strictly match in pairs. Ensure that each **malloc()** or **new** operation has a corresponding **free()** or **delete** operation. Before resetting the pointer, release the old memory. In addition, use the RAII mechanism to manage resource release in exception branches and reduce repeated release code caused by multiple return paths in functions to avoid leak risks from the source.

If the anonymous mapping is too large, comprehensively sort out the code execution flow, including abnormal jumps, loop iterations, and asynchronous signal contexts. Ensure that **mmap()** and **munmap()** appear in pairs to prevent memory leaks.

If the RSS memory leak is caused by an excessively large combination, preferentially analyze the sub-memory type that occupies the most memory. You can refer to the [overview of RSS memory leak faults](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview) to demarcate the specific level-2 root cause, and then go to the corresponding fault description based on the level-2 root cause to find the problem analysis method.
