---
title: "Memory Leaks Caused by Oversized Stack Memory"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-stack-fault-mode
fileName: bpta-stability-stack-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > RSS Memory Leak Faults"
updated: "2026-11-23 13:54:18"
---
# Memory Leaks Caused by Oversized Stack Memory

#### Introduction

Oversized stack memory of an app is one of the level-2 root causes of RSS memory leaks. This topic describes the possible root causes of oversized stack memory and provides case studies to help you analyze problems in the development and O&M states.

#### Root Cause

As the basic memory area for program running, the stack memory is typically used to store information such as local variables, function call chains, and return addresses. Generally, the stack memory is automatically managed by the system and is automatically released when a function returns. It is believed in the industry that stack memory does not leak. However, in the actual development and O&M of HarmonyOS, oversized stack memory can also lead to severe memory leak issues.

Memory leak caused by oversized stack memory is rooted in unbalanced thread lifecycle management, which is typically manifested in two types of issues:

- Too many threads: Each thread has an independent stack space (the maximum stack space of the main thread is 8 MB, and that of the child thread is 1 MB). When the number of threads increases sharply, the stack memory accumulates rapidly. For example, the stack memory of 1500 threads can reach up to 1.5 GB. When the heap memory and mapped memory are also considered, system control is easily triggered, and issues such as scheduling overhead, lock contention, and decreased cache hit ratio may occur.
- Threads are not released (zombie threads): Threads cannot exit due to deadlock, uninterruptible I/O, or infinite loops. As a result, the stack memory and resources such as locks, handles, and connections held by the threads cannot be reclaimed. For example, if a process creates 800 child threads and the threads are not released after the task is complete, the stack memory usage can reach up to 800 MB. Such leaks are usually covert and progressive, and they become apparent only after long-term operation, making them difficult to manage.

#### Problem Analysis

#### Problem Analysis in the O&M State

You can analyze the lightweight smaps maintenance and debugging logs based on the [basic log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section112542151112). If the memory usage of the **stack** category is the largest, you can narrow down the RSS memory leak issue to a stack memory leak issue. To further analyze the leak point, you can obtain the memory stack logs by referring to the [method of obtaining memory stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section18531162841113), import the logs to DevEco Studio, and analyze the call stack based on the [memory stack log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515) to locate the leak point.

The speed of memory leaks has a great impact on the validity of the application memory stack. If the speed is too fast or too slow, the memory call stack may fail to hit the leak point. For fast memory leaks, you are advised to subscribe to resource leak events by referring to [Subscribing to Resource Leak Events (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-resourceleak-events-arkts). In addition, use the **configEventPolicy()** method to subscribe to app page switching information to analyze the leak scenario and reproduce and locate the leak issue in the development state.

#### Problem Analysis in the Development State

If an RSS memory leak occurs in your app, you can reproduce the issue based on the scenario and use the Allocation feature of the Profiler tool in DevEco Studio to locate the stack memory leak issue by referring to [Analysis approach in the development state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section1663214591559).

#### Case Analysis

To clearly demonstrate how to locate memory leaks caused by oversized stack memory, the following describes the analysis process in the development and O&M states based on a negative case where memory leaks occur due to excessive thread requests.

#### Case: Memory Leak Caused by Excessive Thread Requests

In this negative case, the app requests a large number of threads but does not release them, resulting in excessive stack memory usage. After detecting an RSS memory leak in the app, the system manages and controls the app in the foreground. As a result, the app crashes.

**Analysis approach in the O&M state**

If you encounter this issue in the O&M state, perform the following steps for analysis:

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), you can receive the fault log **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** in the sandbox.
2. Find the keyword **LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO** in the fault log and read the data as follows:
  ```
  LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO
         Size         Rss        Swap                Category      Counts    Name
          512           0          52       arkts-static heap           2    [anon:ArkTs Static Object Space]
         1028          12           0                    stack          1    [anon:stack:55575]
         1028          12           0                    stack          1    [anon:stack:55576]
         1028          12           0                    stack          1    [anon:stack:55577]
         1028          12           0                    stack          1    [anon:stack:55578]
  ......
  ```
3. Analyze the smaps maintenance and debugging logs, perform clustering based on the **Category** column, and sum up the values in the **Rss** and **Swap** columns for each type to obtain the total amount of memory requested for each type. After sorting, it is found that the total amount of memory for the **stack** type is the largest. Therefore, it can be preliminarily determined that the current RSS memory leak is caused by stack memory leak.
4. After obtaining the Profiler logs using the [method for obtaining memory stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section18531162841113), use the Profiler tool in DevEco Studio to import the memory stack logs and further analyze the leak point based on the [memory stack log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515).
  1. In the following figure, open the Profiler component in DevEco Studio and click the position 1 to import the obtained memory stack logs.
  2. Click the Threads lane under System Resources, as shown in position 2.
  3. Click Call Trees in position 3 to view the memory allocation call stack.
  4. Click Created & Existing in position 4 to filter the memory that is allocated but not released and its call stack.
  5. Filter out the threads whose number of allocations is abnormal and their call stacks, as shown in position 5.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/cxPs-nQPRXiVqM3NhvkXZA/en-us_image_0000002795564880.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=205AD195F160C24FB23B73BECD1A4E5FD4261E13CABD9A806B12BCAC4486706B)
5. Analyze the code snippet pointed to by the call stack. It is found that the app repeatedly allocates threads, and the threads are always running and not released. As a result, an RSS memory leak occurs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/aBRcPaK_RTC4LcUBq8Yx1A/en-us_image_0000002795404938.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=127F58925CFD3FE965AAF0D1DFAB85F775391A7513E30983B14DDC4FD1FBEFA1)

**Analysis approach in the development state**

For problems in the development state, you can roughly infer the scenario where the RSS memory leak occurs. You can perform the following steps to check whether the problem is caused by thread stack leak and locate the fault:

1. Run the **hidumper --mem-smaps pid** command to obtain the memory usage details of the specified process by referring to the [method of analyzing problems in the development state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section1663214591559). If the command output contains a large number of stack memories in the **Category** column, a thread leak occurs.
  ```
  # hidumper --mem-smaps 43709
  
  -------------------------------[memory]-------------------------------
  
                                      Shared      Shared      Private     Private
  Size        Rss         Pss         Clean       Dirty       Clean       Dirty       Swap        SwapPss     Counts      Category                         Name
  ......
  28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:43766]
  28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:43767]
  28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:43768]
  28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:43770]
  28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:43802]
  28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:43817]
  28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:43878]
  28          0           0           0           0           0           0           0           0           1           stack                            [anon:signal_stack:654]
  ......
  1028        12          12          0           0           12          0           0           0           1           stack                            [anon:stack:43766]
  1028        12          12          0           0           12          0           0           0           1           stack                            [anon:stack:43767]
  1028        16          16          0           0           16          0           0           0           1           stack                            [anon:stack:43768]
  8196        24          24          0           0           24          0           0           0           1           stack                            [anon:stack:43816]
  1028        28          28          0           0           28          0           0           0           1           stack                            [anon:stack:43817]
  1028        8           8           0           0           8           0           0           0           1           stack                            [anon:stack:43878]
  ......
  ```
2. Try to reproduce this scenario and use the Allocation feature of the Profiler tool in DevEco Studio to capture the abnormal increase points of memory.
3. After the recording is complete, click the **Threads** lane under **System Resources**. It is found that the number of threads increases abnormally.
4. Click the **Call Trees** button in position 1 shown in the following figure, and then click **Created & Existing** in position 2 to find the abnormal thread allocation call stack in position 3.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/7ecCx2cZSAu0ba5nDFC06g/en-us_image_0000002795404940.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=83253B26B3DB2D003BF80008100D5CF73AAC0728B5028EA62C9C18371E6E89AA)
5. Analyze the code snippet pointed to by the call stack. It is found that the app is repeatedly allocating threads, and the threads are always running and not released. As a result, an RSS memory leak occurs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/LGoV9QhqSMifWO4foGUmFA/en-us_image_0000002795564878.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA65204BC38D26C81350855B3271D41884B282961545048AE52CB5FF3A48560A)

#### Rectification Suggestions

1. Standardized thread lifecycle management
  - For all threads created using new Thread(), explicitly call join() to wait for the thread to finish or call detach() to set the thread to the detached state after the thread is started. This ensures that the system automatically reclaims resources when the thread exits.
  - Use a thread pool for unified management to avoid missing resource reclamation logic.
2. Completeness of loop exit conditions
  - All infinite loops, such as while(true) and for(;;), must contain an explicit exit path, such as based on a counter threshold, timestamp expiration, or an external cancellation flag.
  - The loop body must check the thread interruption status and be able to respond to external interruption requests.
3. Lock acquisition timeout and fairness
  - Avoid nested locks. If nesting is necessary, ensure that all threads acquire locks in the same sequence to eliminate the necessary conditions for deadlocks.
