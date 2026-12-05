---
title: "Thread Leak Fault Modes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-threadleak-fault-mode1
fileName: bpta-stability-threadleak-fault-mode1
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Thread Leak Fault Modes"
updated: "2026-11-23 13:53:50"
---
# Thread Leak Fault Modes

#### Introduction

During app running, if the thread lifecycle management is not standard or the parameter configuration of the thread pool is improper, the number of threads may increase continuously. Once the total number of threads exceeds the system threshold, the system determines that a thread leak occurs and starts the hierarchical traffic control policy. In severe cases, the system terminates the app process.

This document describes the common root causes of thread leaks and provides cases on how to analyze problems in the development and O&M states.

#### Root Cause

If threads created by an app do not exit properly, threads are blocked and cannot be reclaimed, or threads are created in batches within a short period of time, the number of threads will continuously increase, causing thread leaks.

Common causes of thread leaks are as follows:

1. Leak caused by the lack of a thread exit mechanism: The thread created by pthread_create() does not have an exit mechanism, and the thread keeps alive.
2. Leak caused by deadlock or I/O blocking: A resource deadlock or I/O blocking occurs, preventing the thread from properly executing the exit process. As a result, thread resources cannot be released and reclaimed.
3. Leak caused by thread explosion: A large number of threads are created due to intensive tasks within a short period of time, and the number of child threads exceeds the limit, resulting in thread leaks.

#### Problem Analysis

#### Problem Analysis in the O&M State

Developers can use the [problem analysis method in the O&M state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-threadleak-fault-mode-overreview#section6755104234513) to analyze the obtained thread leak maintenance and debugging logs and locate the cause of the thread leak.

#### Problem Analysis in the Development State

If a thread leak occurs during app debugging, developers can locate the cause of the thread leak based on the [problem analysis method in the development state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-threadleak-fault-mode-overreview#section4840142124519).

#### Case Analysis

To intuitively demonstrate the method of locating the root cause of thread leaks, the following describes the problem analysis process in the development and O&M states based on two negative cases: thread leak caused by the lack of an exit mechanism and thread leak caused by deadlock.

#### Case 1: Thread Leak Caused by Lack of an Exit Mechanism

In this negative case, **pthread_create()** is called to create threads in batches, but **pthread_join()** is not executed to reclaim the threads, resulting in a thread leak scenario. After detecting a thread leak in the app, the system manages and controls the app in the background. When the app is opened again, the user-perception app is cold started.

**Analysis Approach in the O&M State**

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), developers can receive maintenance and debugging logs **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** in the sandbox.
2. In the maintenance and debugging logs, you can query the top 10 thread names. As shown in the following content, the app has created 2,002 threads named **example.dfx_test**, indicating that a thread leak occurs.
  ```
  Top 10 Thread Name:
  2002    example.dfx_test
  11      V8 DefaultWorke
  5       OS_GC_Thread
  1       OS_FFRT_3_2
  1       OS_FFRT_3_5
  1       OS_FFRT_Delay
  1       OS_EVENT_POLL
  1       OS_IPC_0_3003
  1       OS_IPC_1_3004
  1       OS_AppEvent_Ls
  ```
3. Use the thread name "example.dfx_test" as the keyword to search the maintenance and debugging logs for the following thread snapshot:
  ```
  ...
  Tid:16238, Name:example.dfx_test
  state=S, utime=1, stime=0, priority=10, nice=-10, clk=100
  #00 pc 00000000001f12e8 /system/lib/ld-musl-aarch64.so.1(sleep+64)(24a92346fd47c2687706c034d692ae3f)
  #01 pc 0000000000207b68 /data/storage/el1/bundle/libs/arm64/libentry.so(LogLeakExplosionTask(void*)+72)(c7b58260ef12cb6981b2d34fb0063bae65cf3e9a)
  #02 pc 00000000001e3ba8 /system/lib/ld-musl-aarch64.so.1(start+240)(24a92346fd47c2687706c034d692ae3f)
  Tid:16668, Name:example.dfx_test
  state=S, utime=1, stime=0, priority=10, nice=-10, clk=100
  #00 pc 00000000001f12e8 /system/lib/ld-musl-aarch64.so.1(sleep+64)(24a92346fd47c2687706c034d692ae3f)
  #01 pc 0000000000207b68 /data/storage/el1/bundle/libs/arm64/libentry.so(LogLeakExplosionTask(void*)+72)(c7b58260ef12cb6981b2d34fb0063bae65cf3e9a)
  #02 pc 00000000001e3ba8 /system/lib/ld-musl-aarch64.so.1(start+240)(24a92346fd47c2687706c034d692ae3f)
  ...
  ```
  By analyzing the thread snapshots, it can be found that the leaked threads are in sleep status (**state=S**) and cannot exit and be properly reclaimed. As a result, the number of threads keeps increasing. You can locate the specific leak point by creating a link based on the thread and service logic.
4. After obtaining the thread application call stack by referring to the [method of obtaining thread leak call stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-threadleak-fault-mode-overreview#section2975173711173), you can perform further analysis by referring to the [method of analyzing thread leak call stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-threadleak-fault-mode-overreview#section19835127163117).
  - Click the button in area 1 in the following figure to import the thread leak call stack logs.
  - Click Threads in area 2 in the following figure.
  - Click Call Trees in area 3 in the following figure to view the thread application call stack.
  - Click Created & Existing in area 4 in the following figure to filter the threads that are applied for but not released and their call stacks.
  - As shown in areas 5 and 6 in the following figure, you can identify the threads whose number is abnormal and their call stacks.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/zBj5_0ErSB2yK5tEkHLUVg/en-us_image_0000002795564996.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D05C9DE185CA93FD97398E9EE2B79708D0BEEAB339C067CA1168D9CF82D09A6D)
5. Based on the call stack, the corresponding service logic can be located. After analyzing the service code, it is confirmed that each time the **Thread-No-Exit-Leak** button is clicked, the ArkTS layer responds to the click event and calls the native API **LeakThreadNoExit()** to create threads in batches. After the button is clicked repeatedly, threads continue to accumulate, eventually causing a thread leak.
  - The following figure shows the ArkTS layer function, which responds to the button click action and calls the LeakThreadNoExit() function at the native layer.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/qSu06DO0TyS0y4dqP_TruQ/en-us_image_0000002823965037.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FDB629315E72A3A269DAEB31841B90DC688B435EAC4B739A1AD9E6D51CA1A01)
  - The following figure shows the LeakThreadNoExit() function at the native layer. According to the analysis, this function receives a specified number of parameters passed from the ArkTS layer. Each time the function is executed, a thread is created using pthread_create(). However, pthread_join() is not called to reclaim thread resources before the thread lifecycle ends, which poses a risk of resource leaks.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/MR1pPXAjTuqaynZF_mIYCg/en-us_image_0000002795405070.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5FF82B0C25F1A73FB4BB83B696B71B5AEBF1FEEB1398CD846A7F7DB9BCE3927)
  - The following figure shows the thread execution function ThreadLeakNoExit(). The function contains an infinite while(1) loop that continuously sleeps. There is no logic to exit the loop. After the thread is started, it runs indefinitely and cannot exit or be destroyed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/gR4KJPS2Q026biJ2rVPn8Q/en-us_image_0000002823965043.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C8F2399EB4F21825A1058CB6FD5569976B308D537E0DAD5ECF6E1F15A637E65)
  - The thread cannot exit due to the infinite loop of the resident process. Additionally, LeakThreadNoExit() lacks the logic for reclaiming threads. Repeated calls to this API will continuously add resident threads, causing the number of threads to increase. As a result, a thread leak occurs.

**Analysis Approach in the Development State**

For issues in the development state, developers can roughly infer the scenario where a thread leak occurs. Developers can try to reproduce the scenario, use the Allocation function of the Profiler tool in DevEco Studio to capture the leak point where the number of threads increases abnormally, and analyze the capture result. For details, see [Fault Analysis Method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-threadleak-fault-mode-overreview#section496433010306).

1. After the recording is complete and the result is obtained, click the **Threads** in **System Resources**. It is observed that the number of threads reaches 1,014, indicating an abnormal increase scenario, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/yi6m2FnTRyOuyXA9a9S0bQ/en-us_image_0000002823965055.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F92F1DB642213481634B180DBAAE3A32A392431D2AF842A5A9E357C317C5191)
2. Click **Call Trees** in area 1 of the following figure, and then click **Created & Existing** in area 2 to identify the threads whose number is abnormal and their call stacks. The call stack is shown in area 3 of the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/5ATT6UiCTre8oCBXTDdWsg/en-us_image_0000002795405062.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2B095963802F4932713F6C52B4E61ACAC05B1446C5266547058065D68E5EE92)
3. Based on the call stack, the corresponding service logic can be located. After analyzing the service code, it is confirmed that each time the **Thread-No-Exit-Leak** button is clicked, the ArkTS layer responds to the click event and calls the native API **LeakThreadNoExit()** to create threads in batches. After the button is clicked repeatedly, threads continue to accumulate, eventually causing a thread leak.
  - The following figure shows the ArkTS layer function, which responds to the button click action and calls the LeakThreadNoExit() function at the native layer.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/wwwYy_3gQruC-GHeA11D0Q/en-us_image_0000002824005045.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C954D67B00B817A7200B5CE86C64BD19B379B69FF0A3B109AB538E744826666)
  - The following figure shows the LeakThreadNoExit() function at the native layer. According to the analysis, this function receives a specified number of parameters passed from the ArkTS layer. Each time the function is executed, a thread is created using pthread_create(). However, pthread_join() is not called to reclaim thread resources before the thread lifecycle ends, which poses a risk of resource leaks.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/BTO7uoKPRzChTSYobLVzqg/en-us_image_0000002795405054.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA8D3002F0B4C10331AF5A18B7845EF4632C440B9B682AA7BDA4923CE6895E5A)
  - The following figure shows the thread execution function ThreadLeakNoExit(). The function contains an infinite while(1) loop that continuously sleeps. There is no logic to exit the loop. After the thread is started, it runs indefinitely and cannot exit or be destroyed.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/Ypxu7N4QQbmGXnQyM4e0wg/en-us_image_0000002795405066.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=085AE4E26703D4886A7F0F077DB06E02435A7A34AC6A71D7CFE03003B2BF745D)
  - The thread cannot exit due to the infinite loop of the resident process. Additionally, LeakThreadNoExit() lacks the logic for reclaiming threads. Repeated calls to this API will continuously add resident threads, causing the number of threads to increase. As a result, a thread leak occurs.

**Handling suggestion**

1. After a thread is created, set the separation attribute or call the pthread_join() API to prevent thread leaks.
2. When creating a thread, explicitly set the thread name to facilitate subsequent troubleshooting.
3. After a thread is created, thread resources must be reclaimed in both normal and abnormal exit paths to prevent thread leaks caused by missing resource reclamation in abnormal branches.

#### Case 2: Thread Leak Caused by Deadlock

In this negative case, a typical AB-BA deadlock scenario is constructed. As a result, the thread is permanently blocked and cannot exit, causing a deadlock-type thread leak. After detecting a thread leak in the app, the system manages and controls the app in the background. When the app is opened again, the user-perception app is cold started.

**Analysis Approach in the O&M State**

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), developers can receive maintenance and debugging logs **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** in the sandbox.
2. In the maintenance and debugging logs, you can query the top 10 thread names. As shown in the following content, the app has created 1,012 threads named **example.dfx_test**, indicating that a thread leak occurs.
  ```
  Top 10 Thread Name:
  1012	example.dfx_test
  11	V8 DefaultWorke
  5	OS_GC_Thread
  1	OS_FFRT_3_0
  1	OS_FFRT_3_1
  1	OS_FFRT_3_2
  1	OS_FFRT_3_3
  1	OS_FFRT_4_0
  1	OS_FFRT_5_2
  1	OS_FFRT_5_3
  ```
3. Use the thread name "example.dfx_test" as the keyword to search the maintenance and debugging logs for the following thread snapshot:
  ```
  ...
  Tid:61219, Name:example.dfx_test
  state=S, utime=1, stime=0, priority=10, nice=-10, clk=100
  #00 pc 00000000001df2bc /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+156)(24a92346fd47c2687706c034d692ae3f)
  #01 pc 00000000001e53e8 /system/lib/ld-musl-aarch64.so.1(__pthread_mutex_timedlock_inner+536)(24a92346fd47c2687706c034d692ae3f)
  #02 pc 00000000000c631c /data/storage/el1/bundle/libs/arm64/libc++_shared.so(std::__n1::mutex::lock()+8)(f80bf3c981494745bc22d1fb7c905b715120a802)
  #03 pc 00000000002079bc /data/storage/el1/bundle/libs/arm64/libentry.so(std::__n1::lock_guard<std::__n1::mutex>::lock_guard[abi:v15004](std::__n1::mutex&)+36)(c7b58260ef12cb6981b2d34fb0063bae65cf3e9a)
  #04 pc 0000000000207a20 /data/storage/el1/bundle/libs/arm64/libentry.so(ThreadDeadlockB(void*)+44)(c7b58260ef12cb6981b2d34fb0063bae65cf3e9a)
  #05 pc 00000000001e3ba8 /system/lib/ld-musl-aarch64.so.1(start+240)(24a92346fd47c2687706c034d692ae3f)
  Tid:61220, Name:example.dfx_test
  state=S, utime=1, stime=0, priority=10, nice=-10, clk=100
  #00 pc 00000000001df2bc /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+156)(24a92346fd47c2687706c034d692ae3f)
  #01 pc 00000000001e53e8 /system/lib/ld-musl-aarch64.so.1(__pthread_mutex_timedlock_inner+536)(24a92346fd47c2687706c034d692ae3f)
  #02 pc 00000000000c631c /data/storage/el1/bundle/libs/arm64/libc++_shared.so(std::__n1::mutex::lock()+8)(f80bf3c981494745bc22d1fb7c905b715120a802)
  #03 pc 00000000002079bc /data/storage/el1/bundle/libs/arm64/libentry.so(std::__n1::lock_guard<std::__n1::mutex>::lock_guard[abi:v15004](std::__n1::mutex&)+36)(c7b58260ef12cb6981b2d34fb0063bae65cf3e9a)
  #04 pc 00000000002078ec /data/storage/el1/bundle/libs/arm64/libentry.so(ThreadDeadlockA(void*)+44)(c7b58260ef12cb6981b2d34fb0063bae65cf3e9a)
  #05 pc 00000000001e3ba8 /system/lib/ld-musl-aarch64.so.1(start+240)(24a92346fd47c2687706c034d692ae3f)
  ...
  ```
  According to the thread snapshot analysis, a large number of threads are in the sleep and blocked status (**state=S**), and the stack is stuck in the __pthread_mutex_timedlock_inner mutex waiting logic. Tid 61219 thread and Tid 61220 thread execute the **ThreadDeadlockA()** and **ThreadDeadlockB()** service functions of **libentry.so**, respectively. The two threads wait for the lock held by each other, causing a deadlock. As a result, the threads cannot exit normally, and a large number of threads of the same type are stacked. You can check whether the lock usage in the source code is normal based on the service scenario to locate the lock conflict issue.
4. After obtaining the thread application call stack by referring to the [method of obtaining thread leak call stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-threadleak-fault-mode-overreview#section2975173711173), you can perform further analysis by referring to the [method of analyzing thread leak call stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-threadleak-fault-mode-overreview#section19835127163117).
  - Click the button in area 1 in the following figure to import the thread leak call stack logs.
  - Select Threads in area 2 in the following figure.
  - Click Call Trees in area 3 in the following figure to view the thread application call stack.
  - Click Created & Existing in area 4 in the following figure to filter the threads that are applied for but not released and their call stacks.
  - As shown in areas 5 and 6 in the following figure, you can identify the threads whose number is abnormal and their call stacks.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/gJ_tav1sTBm9vfjQABkuTA/en-us_image_0000002823965045.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE525626CE62E66DAD31CB62409112D9AF650F402DA76991AEF99FCC7BE7A1CC)
5. Based on the call stack, the corresponding service logic can be located. After analyzing the service code, it is confirmed that each time the **Blocked-Thread-Leak** button is clicked, the ArkTS layer responds to the click event and calls the native API **LeakThreadBlocked()** to create threads in batches. After the button is clicked repeatedly, threads continue to accumulate, eventually causing a thread leak.
  - The following figure shows the ArkTS layer function, which responds to the button click action and calls the LeakThreadBlocked() function at the native layer.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/6R-hkaK0SzGV7LHllsassg/en-us_image_0000002823965051.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D1FAD67DC2EC8A8DD35EC38DC16770B4843CBB8915D800CB78A99CFBE56E99B)
  - The following figure shows the LeakThreadBlocked() function at the native layer. Each time this function is executed, it uses pthread_create() to create ThreadDeadlockA and ThreadDeadlockB threads in batches and records the thread IDs. However, pthread_join() is not called to reclaim thread resources throughout the process.
    By default, the threads created by **pthread_create()** are joinable. If the threads are not joined, the system will not release the thread resources even if the threads end normally, which may cause a resource leak.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/cE8rOOLETbOLDjUSUqNfuQ/en-us_image_0000002823965039.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C06F6E5C2B953712A5F71B66CA6175EF83BD3EDC75ED23F508623921E904B56)
  - The following figure shows the service thread execution functions, ThreadDeadlockA() and ThreadDeadlockB(). The two threads obtain g_mutex_a and g_mutex_b in reverse order, resulting in an AB-BA lock sequence conflict and triggering a deadlock. The threads wait for each other's lock resources, causing a permanent block and preventing them from exiting. In addition, after the thread is blocked, the lock_guard object on the stack cannot destruct and release the mutex, and the lock resource is continuously occupied.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/nZFpGgytQW6VqXBtrEK9Lg/en-us_image_0000002795565002.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=77894866299E1BACFAC6F87DF6E89C392FCE9492844AED15E04A4FB80A0C59FF)
  - The deadlock causes the thread resident process to fail to be destroyed. In addition, LeakThreadBlocked() lacks the logic for reclaiming threads. After the button is clicked multiple times to call this API, the number of threads in the process keeps increasing, eventually causing a thread leak.

**Analysis Approach in the Development State**

For issues in the development state, developers can roughly infer the scenario where a thread leak occurs. Developers can try to reproduce the scenario, use the Allocation function of the Profiler tool in DevEco Studio to capture the leak point where the number of threads increases abnormally, and analyze the capture result. For details, see [Fault Analysis Method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-threadleak-fault-mode-overreview#section496433010306).

1. After the recording is complete and the result is obtained, click **Threads** in **System Resources**. It is observed that the number of threads reaches 1,993, indicating an abnormal increase scenario, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/-afN4PfsSsCrnhbVidsUKw/en-us_image_0000002824005029.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=400D09186A74BA29FBDE588D9796EADAECF10C276F41583CBBEB941AE38E3AEE)
2. Click **Call Trees** in area 1 of the following figure, and then click **Created & Existing** in area 2 to identify the threads whose number is abnormal and their call stacks. The call stack is shown in area 3 of the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/a8XB3nrfRTawwWDvcVwS4w/en-us_image_0000002823965053.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF79B56B53F11262FF10BFD0614A705A7308E520B87B3008ED53ACEE5788D8AD)
3. Based on the call stack, the corresponding service logic can be located. After analyzing the service code, it is confirmed that each time the **Blocked-Thread-Leak** button is clicked, the ArkTS layer responds to the click event and calls the native API **LeakThreadBlocked()** to create threads in batches. After the button is clicked repeatedly, threads continue to accumulate, eventually causing a thread leak.
  - The following figure shows the ArkTS layer function, which responds to the button click action and calls the LeakThreadBlocked() function at the native layer.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/XPThljWyRoOwzuG16HajtA/en-us_image_0000002824005033.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4CAD073D3360B26ECDBA2D58A358C3DC41CEB76F0BFD01FB0CF0E520C0B04DA)
  - The following figure shows the LeakThreadBlocked() function at the native layer. Each time this function is executed, it uses pthread_create() to create ThreadDeadlockA and ThreadDeadlockB threads in batches and records the thread IDs. However, pthread_join() is not called to reclaim thread resources throughout the process.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/DpqxIJQJSUexx36T1G0Ktw/en-us_image_0000002795405058.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C243EF5714C0BCBE02F4BD0D578F53BA9E4CBDC323F3EA14AF3D65F0DD654897)
  - The following figure shows the service thread execution functions, ThreadDeadlockA() and ThreadDeadlockB(). The two threads obtain g_mutex_a and g_mutex_b in reverse order, resulting in an AB-BA lock sequence conflict and triggering a deadlock. The threads wait for each other's lock resources, causing a permanent block and preventing them from exiting. In addition, after the thread is blocked, the lock_guard object on the stack cannot destruct and release the mutex, and the lock resource is continuously occupied.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/vA-XBjXyS2uDw7D3g7TyZQ/en-us_image_0000002795405056.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=67900D5215385E783CBA59EC2781E68FA353964E09623AA6686D6FDF1C3CB2EE)
  - The deadlock causes the thread resident process to fail to be destroyed. In addition, LeakThreadBlocked() lacks the logic for reclaiming threads. After the button is clicked multiple times to call this API, the number of threads in the process keeps increasing, eventually causing a thread leak.

**Handling suggestion**

1. Optimize the thread creation logic and use the separated thread or the matching join reclamation mechanism to resolve the issue of permanent resource leaks of a large number of threads.
2. Add the upper limit verification for input parameters, customize thread names, and add thread exit control flags to improve API stability and troubleshooting efficiency.
3. Adjust the sequence of obtaining two thread locks to unify the lock acquisition sequence. It is recommended that scoped_lock() be used to apply for multiple locks at a time to eliminate the risk of AB-BA deadlocks.
