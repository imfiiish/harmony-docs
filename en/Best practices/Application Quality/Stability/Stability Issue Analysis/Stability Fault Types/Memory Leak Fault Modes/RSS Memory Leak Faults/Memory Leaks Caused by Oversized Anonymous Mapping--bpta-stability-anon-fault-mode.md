---
title: "Memory Leaks Caused by Oversized Anonymous Mapping"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-anon-fault-mode
fileName: bpta-stability-anon-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > RSS Memory Leak Faults"
updated: "2026-11-23 13:54:15"
---
# Memory Leaks Caused by Oversized Anonymous Mapping

#### Introduction

Oversized anonymous mapping of an app is one of the level-2 root causes of RSS memory leaks. This topic describes the possible root causes of oversized anonymous mapping and provides case studies to help you analyze problems in the development and O&M states.

#### Root Cause

Anonymous page memory: memory pages that do not correspond to any specific file on the disk.

Anonymous page memory leak: The app process allocates a large amount of private memory without file backing through **mmap()** or other methods. As a result, the physical memory usage is too high. The anonymous page memory cannot be reclaimed and is not associated with disks. It often causes memory shortage due to leaks or cache growth, occupying the available system memory. This may trigger proactive system control, resulting in experience issues such as unexpected app exit in the foreground.

Generally, this issue occurs because the app uses **mmap()** to allocate memory but does not release it. You can use the **prctl()** method to directly bind a name in the **mmap()** phase, facilitating preliminary issue demarcation based on the memory name.

The following is an example of using the

prctl()

method:

```
prctl(PR_SET_VMA, PR_SET_VMA_ANON_NAME, addr, size, "MyDebugBuffer");
```

#### Problem Analysis

#### Problem Analysis in the O&M State

You can analyze the lightweight smaps information in the maintenance and debugging logs based on the [basic log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section112542151112). If the memory of the **AnonPage other** type is the largest, the RSS memory leak issue can be accurately identified as a memory leak caused by oversized anonymous mapping. To further analyze the leak point, you can obtain the memory stack logs by referring to the [method of obtaining memory stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section18531162841113), import the logs to DevEco Studio, and analyze the call stack based on the [memory stack log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515) to locate the leak point.

#### Problem Analysis in the Development State

If an RSS memory leak occurs in your app, you can reproduce the issue based on the scenario and use the Allocation feature of the Profiler tool in DevEco Studio to locate the anonymous page memory leak issue by referring to [Analysis approach in the development state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section1663214591559).

#### Keywords

Keywords in smaps maintenance and debugging logs: **LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO**.

#### Case Analysis

#### Case 1: Improper Use of Memory Allocated by mmap()

The following is a negative case. If the app uses **mmap()** to allocate a large amount of memory and does not release it in a timely manner, a RSS memory leak occurs. As a result, the system control is triggered, and the foreground app exits unexpectedly. This case aims to guide you on how to analyze anonymous page memory leaks.

**Problem analysis in the O&M state**

- By subscribing to resource leak events, you can receive fault logs /data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXX.log in the sandbox.
- Find the keyword LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO in the fault log and read the data as follows:
  ```
  LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO
  Size         Rss        Swap                Category      Counts    Name
          512           0          52       arkts-static heap           2    [anon:ArkTs Static Object Space]
          256           0         224       arkts-static heap           1    [anon:ArkTs Static Non Movable Space]
      8869848     4218636     2827804          AnonPage other          48    [anon]
      1778944        1080        1052             ark ts heap          29    [anon:ArkTS Heap]
          512          12           4             ark ts heap           2    [anon:ArkTS Heapread only space]
         3072        2376         192             ark ts heap          12    [anon:ArkTS Heapnon movable space]
          256          24          24             ark ts heap           1    [anon:ArkTS Heapshared non movable space]
          256          28          20             ark ts heap           1    [anon:ArkTS Heapshared read only space]
        40960           8       40472             ark ts heap           1    [anon:ArkTS Heapshared huge object space]
         5888        5144         584             ark ts heap          23    [anon:ArkTS Heapappspawn space]
         1792         460        1204             ark ts heap           7    [anon:ArkTS Heapsemi space]
          768         108         540             ark ts heap           3    [anon:ArkTS Heapshared old space]
         2560         228        1364             ark ts heap          10    [anon:ArkTS Heapshared appspawn space]
     33554432           0         120          AnonPage other           5    [anon:partition_alloc]
  ......
  ```
- Analyze smaps information, perform clustering based on the Category column, and sum up the values in the Rss and Swap columns for each type to obtain the total amount of memory allocated for each type. After sorting, it is found that the total memory of the AnonPage other type with Name being [anon] is the largest.
  ```
     Size         Rss        Swap                Category      Counts    Name
  8869848     4218636     2827804          AnonPage other          48    [anon]
  ......
  ```
- Based on the preceding information, it can be preliminarily determined that the RSS memory leak is caused by the oversized memory allocation of other types of anonymous pages.
- After obtaining the memory call stack by referring to the method of obtaining memory stack logs, you can perform further analysis based on the memory stack log analysis method.
  - Open the Profiler component in DevEco Studio and click the button in position 1 in the following figure to import the obtained memory stack logs.
  - Click VM:others lane under All Anonymous VM, as shown in position 2 in the following figure.
  - Click Call Trees in position 3 to view the memory allocation call stack.
  - Click Created & Existing in position 4 to filter the memory that has been allocated but not released and its call stack.
  - Find the memory that fails to be allocated and its call stack, as shown in positions 5 and 6 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/yZ17jpalT-uLtPddRb2eCw/en-us_image_0000002823964481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F4DDB39239E098410E16118B10165789B9A8C553B0F26D51EF4BD30F4DD852D)
- Analyze the code snippet pointed to by the memory stack. It can be concluded that when the mmap button is clicked, the MmapMemoryLeak() function at the native layer is called to allocate an ultra-large anonymous page memory, which is not released.
  - The following figure shows the ArkTS layer function, which responds to the button click action and calls the MmapMemoryLeak() function at the native layer.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/7oOO5Eb7T_C6XdR24_BAwQ/en-us_image_0000002795404486.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC8C65C54DA7FD188B28D494B2CFC9FEEAB13559AEF116B2C3D037A7B75DF601)
  - The following figure shows the implementation of the native layer function. Each time the function is executed, the anonymous page memory is created through mmap(), and the memory is not released before the function exits.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/zIHpjxUjQsukYzJT0E4UPQ/en-us_image_0000002795564428.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=64BA851597356777E88B3FAC1C6ECAF5D1E1F99D88C52559F635F5A0B5849818)

**Problem analysis in the development state**

For problems in the development state, you can roughly infer the test scenario where the RSS memory leak occurs. In this case, you can try to reproduce the scenario and use the Allocation feature of the Profiler tool in DevEco Studio to capture the point where the memory usage increases abnormally. For details, see [Memory Analysis: Allocation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations).

- After the recording is complete, select the AnonPage Other check box (position 2) in the options button in the Memory area (position 1), as shown in the following figure. It is found that the AnonPage Other (position 3) memory increase trend is the most obvious.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/u2VU-uOFSyO5pASfLyYnig/en-us_image_0000002824004463.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=29AA5A6C4598C19767C32F2F177A2A5CA8DD3DB3A3B23B4D15643ABC321A600A)
- Select VM:others lane in ALL Anonymous VM (position 1), as shown in position 2. Click Call Trees (position 3) to view the memory allocation call stack. Click Created & Existing (position 4) to find the memory allocation call stack at the memory growth point. The memory allocation call stack is shown in positions 5 and 6 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/VBotFkf5RaK41FFyAPLCzQ/en-us_image_0000002795564430.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=49DACE2446BDDA475B5DC61033EEA416DFA8829C15366D41ECF72FD55D6AEABD)
- Based on the call stack, you can find the specific code line. By analyzing the code functionality, you can find that each time the mmap button is clicked, the ArkTS layer responds to the click action and calls the MmapMemoryLeak() function at the native layer to allocate 500 MB anonymous page memory using mmap. After the button is clicked for multiple times, the RSS memory leak occurs.
  - The following figure shows the ArkTS layer function, which responds to the button click action and calls the MmapMemoryLeak() function at the native layer.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/3ObPBDONSiCz_tvxD3b6hQ/en-us_image_0000002795564426.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=9686158A6389ABA8D45B8DE801C92BBFA3D30EF6EE8DE96A297EA261B427F1C0)
  - The following figure shows the implementation of the native layer function. Each time the function is executed, the anonymous page memory is created through mmap(), and the memory is not released before the function exits.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/V9d3MvTxRayWlqsT8rjKdQ/en-us_image_0000002824004467.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7B397704BEDD688E1B3BD25C0AD91F24B3F281008F93021F2E1604E08E21EEB)

#### Prevention Suggestion

You need to comprehensively review the code execution flow, covering exception redirection, loop iteration, and asynchronous signal context. Ensure that **mmap()** and **munmap()** appear in pairs to prevent memory leaks.
