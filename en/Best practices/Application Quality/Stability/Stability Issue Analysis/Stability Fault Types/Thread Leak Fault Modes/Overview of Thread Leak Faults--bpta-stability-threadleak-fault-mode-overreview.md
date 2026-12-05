---
title: "Overview of Thread Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-threadleak-fault-mode-overreview
fileName: bpta-stability-threadleak-fault-mode-overreview
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Thread Leak Fault Modes"
updated: "2026-11-23 13:53:42"
---
# Overview of Thread Leak Faults

The system monitors the number of threads allocated by an app. When the number of threads exceeds the system threshold, the system captures maintenance and debugging information and manages and controls the app. This topic describes the thread leak detection mechanism of the system and provides guidance for analyzing problems in the development and O&M states. In addition, this topic provides articles on analyzing and locating thread leaks. It aims to systematically sort out common root causes and analysis methods of thread leaks, and guide you to establish good thread usage habits during coding. The articles are as follows:

- Thread Leak Fault Modes: Threads are core resources for concurrent app execution and can be created using pthread_create() or std::thread(). If threads are not properly managed (for example, threads do not exit properly or thread tasks are blocked), threads will continuously accumulate, eventually triggering system control and causing app crash. In addition, this topic provides analysis approaches for the development and O&M states, constructs typical thread leak cases, and demonstrates the analysis process.

#### Basic Concepts and Fault Detection Mechanism of Thread Leaks

#### Concepts of Threads and Thread Leaks

Process: minimum unit for the operating system to allocate resources (such as memory, file handles, and network ports). Each independently running program is a process. For example, WeChat, a browser, and a game each correspond to a process.

Thread: execution path within a process, which is the minimum unit for CPU scheduling and execution. A process contains at least one main thread. All threads in the same process share resources such as the heap memory and file handles of the process. Each thread has its own stack, program counter, and local variables.

Thread leak is a fault symptom. Threads created by a program cannot exit normally after completing tasks, and the system cannot reclaim them. As a result, the threads continuously occupy system thread resources and are repeatedly created without being released. When the number of threads exceeds the preset threshold, the system determines that a thread leak occurs. After detecting a thread leak in an app, the system proactively manages and controls the app process and reports a resource leak event.

Common causes of thread leaks are as follows:

1. The thread is not correctly ended: The thread function does not return due to an exception, and pthread_exit() is not called.
2. The thread reference is not released: The thread object or resource is not deleted, resulting in a failure to reclaim it.
3. Thread creation is out of control: Threads are created without restriction in concurrency scenarios.
4. Synchronization mechanism deadlock: Threads wait for each other and cannot end.

#### Obtaining the Number of Threads

You can use one of the following methods to read the number of threads in a process:

Read **/proc/self/status** in the shell command line or app code:

|  |  |
| --- | --- |
| 1 | cat /proc/self/status \| grep Threads |

After running the command, you can obtain the number of threads in the app process:

|  |  |
| --- | --- |
| 1 | Threads: 39 |

#### Principles of Thread Leak Detection

The system uses a scheduled polling mechanism to scan the number of threads occupied by all processes. If the number of threads requested by an app exceeds the system threshold, the system determines that a thread leak occurs in the app. For an app where a thread leak occurs, the system performs the following operations based on whether the app is in the foreground or background:

- If the app is in the background when the leak is detected, the system directly manages the app.
- If the app is in the foreground when the leak is detected, the system waits for the app to switch to the background. After a period of time, the system performs a second verification on the number of threads occupied by the app.
- If a thread leak is detected and the system freezes the screen at the same time, the system directly triggers management and control, regardless of whether the app is in the foreground or background.

#### Fault Detection

You can subscribe to related fault events as required:

- Subscribe to resource leak events. A resource leak event contains the number of threads requested by the app and maintenance and debugging logs. You can further analyze the improvement direction based on the information and maintenance and debugging logs provided by the fault event.
- Subscribe to app killed events. If an app is terminated due to a thread leak, the reason field of the event will report ResourceLeak(ThreadLeak) or ThreadKiller. By subscribing to this event, you can quickly identify the fault type of the app termination. You can also analyze the proportion of thread leak faults to all faults by aggregating it with other app killed events.

#### Subscribing to Resource Leak Events

You can subscribe to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events) to obtain the thread maintenance and debugging information generated by the system. After a thread leak fault is triggered in an app, the app receives the following **hiappevent.event.RESOURCE_OVERLIMIT** event callback through HiAppEvent. The value of **resource_type** is **thread**. For details about other fault parameters, see [params](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-resourceleak-events#params).

|  |  |
| --- | --- |
| 1 2 3 | HiAppEvent eventInfo.domain=OS HiAppEvent eventInfo.name=RESOURCE_OVERLIMIT HiAppEvent eventInfo={"domain":"OS","name":"RESOURCE_OVERLIMIT","eventType":1,"params":{"app_running_unique_id":"13544159712879771749","bundle_name":"com.example.dfx_test","bundle_version":"1.0.1","external_log":["/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_1784269276384_15802.log"],"level":"warning","log_over_limit":false,"pid":15802,"resource_type":"thread","thread":{"num":1241},"time":1784269276371,"uid":20020212}} |

#### Subscribing to App Killed Events

You can subscribe to [app killed events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-killed-events) to monitor the control reasons. After the app triggers system control, if the **reason** in the event is **ResourceLeak(ThreadLeak)** or **ThreadKiller**, the fault is caused by thread leaks. Different reasons indicate different control modes, as described in the following table.

| reason | Control Mode |
| --- | --- |
| ThreadKiller | When the system freezes due to too many threads, the system triggers control regardless of the foreground and background status of the app. |
| ResourceLeak(ThreadLeak) | When the number of threads requested by an app exceeds the background control threshold, the system clears the threads when the app is switched to the background. This usually results in the app being cold started when it is reopened. |

For example, if the control reason is **ResourceLeak(ThreadLeak)**, an app killed event will be received. The following is an example:

|  |  |
| --- | --- |
| 1 | HiAppEvent eventInfo={"domain":"OS","name":"APP_KILLED","eventType":2, "params":{"app_running_unique_id":"4861316576349011847","bundle_version":"1.0.1","foreground":false,"reason":"ResourceLeak(ThreadLeak)","time":1783932252439}} |

In the preceding information, the value of the **reason** field is **ResourceLeak(ThreadLeak)**, and the value of the **foreground** field is **false**, indicating that the system detects that the thread usage of the app exceeds the control threshold and controls the app after it is switched to the background. You can also learn more about the fault parameter details by referring to [params](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-app-killed-events#params).

#### Log Specifications and Log Obtaining

After detecting a thread leak in an app, the system sends the captured maintenance and debugging logs to the app sandbox through a [resource leak event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events). You can extract the log path from the **external_log** field of the resource leak event and analyze the extracted maintenance and debugging logs.

#### Log Specifications

For thread leaks, you can analyze the fault based on the following maintenance and debugging logs:

- Basic thread leak logs. For details, see Thread Leak Log Specifications.
- Kernel control logs for thread leaks. For details, see Thread Kernel Control.

#### Obtaining Thread Leak Call Stack Logs

The maintenance and debugging logs of thread leaks in the O&M state contain only basic thread logs. To further locate the code line, you can obtain thread call stack logs by referring to the following methods:

- The app monitors the number of threads through Obtaining the Number of Threads and calls the OH_HiDebug_StartProfiler() method at a proper time to proactively collect thread leak call stack logs.
- After determining the fault reproduction path based on the user description or logs, use the Allocation feature of the Profiler tool in DevEco Studio to capture related thread call stack logs. For details, see Memory Analysis: Allocation.

#### Problem Analysis in the O&M State

#### Analyzing Basic Thread Leak Logs

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), you can receive maintenance and debugging logs **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log** in the sandbox.
2. The **summary** field in the maintenance and debugging logs of thread leaks records the total number of threads in the process when the leak occurs. You can evaluate the severity of the thread leak based on the number of threads used by the process.
  |  |  |
  | --- | --- |
  | 1 | summary: XXXX |
3. The maintenance and debugging logs of thread leaks provide detailed information, including the top 10 threads by usage, thread start times, and the last 20 page switches, all clustered by thread name. This information helps you identify and locate the leaks.
  - The page switchover information is as follows. Obtain the information about the last 20 page switchovers of the app based on the APP_PAGE_HISTORY_INFO information and preliminarily analyze the service scenarios that may cause thread leak.
    |  |  |
    | --- | --- |
    | 1 2 3 4 5 6 7 8 9 | ***************************** APP_PAGE_HISTORY_INFO 15:04:19.740 :enters foreground 15:04:18.546 :leaves foreground 15:04:15.931 /ets/pages/threadleak 15:04:12.556 :enters foreground 15:04:00.083 :leaves foreground 15:03:57.669 :enters foreground ***************************** |
  - The following shows the top 10 leaked threads. You can preliminarily locate the top threads occupied and the corresponding thread quantity when a thread leak occurs based on the top 10 thread names.
    |  |  |
    | --- | --- |
    | 1 2 3 4 5 6 7 | Top 10 Thread Name: 913 process1 3 gpu-work-client 2 OS_Actor_402 1 IPC_11_13795 1 IPC_12_13796 1 IPC_13_13797 |
  - The following shows the thread startup information. You can obtain the thread creation time from the thread startup information and further analyze the executed service based on the HiLog logs.
    |  |  |
    | --- | --- |
    | 1 2 3 4 5 | ====================================================== tid thread_name start_time(jiffies) 221 process1 4688297 240 IPC_3_4318 3081382 ...... |
4. The following shows the thread stack snapshot at the sampling time point. You can determine the running status of the thread based on the snapshot data. In the log, **__pthread_cond_timedwait** indicates that the thread is waiting to be woken up. You can locate the specific thread leak point by creating a call chain based on the thread and service process.
  |  |  |
  | --- | --- |
  | 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 | ====================================================== Result: 0 ( no error ) Timestamp:2024-06-27 03:45:20.000 Pid:41897 Uid:1013 Process name:process1 Tid:1527, Name:xxx #00 pc 00000000001b6464 /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+192)(98dc7600a0fc62125e291b93ca336154) #01 pc 00000000001b8468 /system/lib/ld-musl-aarch64.so.1(__pthread_cond_timedwait+188)(98dc7600a0fc62125e291b93ca336154) #02 pc 00000000000c108c /system/lib64/libc++.so(std::__h::condition_variable::wait(std::__h::unique_lock<std::__h::mutex>&)+20)(9cbc937082b3d7412696099dd58f4f78242f9512) #03 pc 000000000024654c /system/lib64/platformsdk/xxx.so(mindspore::Worker::WaitUntilActive()+204)(534ce78b66262dc14658c35fa018662f) #04 pc 000000000023da14 /system/lib64/platformsdk/xxx.so(mindspore::ActorWorker::RunWithSpin()+256)(534ce78b66262dc14658c35fa018662f) #05 pc 000000000023edb0 /system/lib64/platformsdk/xxx.so(void* std::__h::__thread_proxy[abi:v15004]<std::__h::tuple<std::__h::unique_ptr<std::__h::__thread_struct, std::__h::default_delete<std::__h::__thread_struct>>, void (mindspore::ActorWorker::*)(), mindspore::ActorWorker*>>(void*)+60)(534ce78b66262dc14658c35fa018662f) #06 pc 00000000001baac0 /system/lib/ld-musl-aarch64.so.1(start+236)(98dc7600a0fc62125e291b93ca336154) ...... |

#### Analyzing Thread Leak Call Stack Logs

You can obtain the thread leak call stack logs through [Obtaining Thread Leak Call Stack Logs](#section2975173711173), import them to the Profiler tool of DevEco Studio, analyze the suspicious thread call stacks, and locate the suspicious thread leak points. The procedure is as follows:

1. Click the button in position 1 in the following figure to import the thread leak call stack logs.
2. Select **Threads** in position 2 in the following figure.
3. Click **Call Trees** in position 3 in the following figure to view the thread allocation call stack.
4. Click **Created & Existing** in position 4 in the following figure to filter the threads that are allocated but not released and their call stacks.
5. Sort the captured thread stacks by the **Count** column and filter out the threads whose allocation times are abnormal and their call stacks, as shown in positions 5 and 6 in the following figure.
6. Analyze the code based on the call stack to find the cause of the leak.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/SLGrtrABQ-ydn1ldNke5_A/en-us_image_0000002795565608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=790DDF6ADF77451447A05DFFFAC04ADC76847AE15B8ADE048141865401E5E1EE)

#### Problem Analysis in the Development State

For thread leaks found during development and verification and known thread leaks reproduced during O&M, you can use development tools such as Profiler and hidumper in DevEco Studio to reproduce the issues locally and capture maintenance and debugging information for analysis.

#### Fault Analysis Tools

- hidumper: When analyzing thread leaks, you can run the hidumper -p <pid> --thread -v command in Querying FD and Thread Information to obtain the thread usage of a specified process, which helps locate the issue.
  |  |  |
  | --- | --- |
  | 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 | # hidumper -p 48469 --thread -v Thread num: 32 Top 10 Thread Names: 11 V8 DefaultWorke 5 OS_GC_Thread 2 example.dfx_test 1 OS_FFRT_2_3 1 OS_FFRT_3_1 1 OS_FFRT_Delay 1 OS_EVENT_POLL 1 OS_IPC_0_48663 1 OS_AppEvent_Ls 1 OS_IPC_2_48666 tid thread_name start_time 48469 example.dfx_test 2363475 48663 OS_IPC_0_48663 2363555 48664 OS_IPC_1_48664 2363555 48665 OS_DfxWatchdog 2363555 48666 OS_IPC_2_48666 2363557 ...... |
- DevEco Profiler: You can use the Profiler tool in DevEco Studio to analyze the thread allocation trend and call stack of an app process to locate the thread leak point. For more information, see Introduction to DevEco Profiler.

Development phase: You are advised to use the Profiler tool in DevEco Studio. It not only displays the thread growth trend of an app in graphics, but also captures the number of threads allocated by the app and the thread call stack during recording.

O&M phase: Batch deployment using scripts and long-term collection are required. You are advised to use the hidumper command line tool to periodically monitor the thread usage of the app.

#### Fault Analysis Method

During debugging, if the app crashes or is cold started due to thread leaks, you can use the Allocation feature of the Profiler tool in DevEco Studio to locate the fault. For details, see [Memory Analysis: Allocation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations).

1. Before starting recording, perform the following preparations on the Allocation configuration page:
  - Click position 1 in the figure to select the app process to be monitored, click position 2 to select the Allocation feature, and click position 3 to create a session.
  - Click the filter button in position 4 and select the System Resources lane in position 5.
  - Click position 6 to start recording.
  - Run the service that may cause thread leaks in the app. After the service execution is complete, stop the recording and obtain the recording result.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/I_Wf2r0aRD6-hunnV5d7Xg/en-us_image_0000002823965655.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EA59142BE4A04CB13470249AE81D88A81E93E8137726F9641892D4B82D87B07)
2. The following figure shows the recording result. Click position 1 to expand the **Threads** lane, and then click **Call Trees** in position 2 to view the number of threads in position 3.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/CsdY_GoWTLOqBx2qYqw5vw/en-us_image_0000002824005641.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D626FD48ED02B5EFC83BC59EA6F171F45F80215AC5B31925E1B46C0873240060)
3. Finally, it is found that the number of threads is abnormal. Locate the thread leak point by referring [Analyzing Thread Leak Call Stack Logs](#section19835127163117).
