---
title: "Practices for Locating App Freeze Issues of the Top Stack in Ark Runtime"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-app-freeze-ark-runtime
fileName: bpta-stability-app-freeze-ark-runtime
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Analysis in the Development State > App Freeze Issue Analysis"
updated: "2026-11-23 13:53:54"
---
# Practices for Locating App Freeze Issues of the Top Stack in Ark Runtime

#### Introduction

This document provides guidance for HarmonyOS app developers to locate and demarcate the app freezing issue (AppFreeze) at the top of the stack during Ark runtime (libark_jsruntime.so and libace_napi.z.so).

For details about the basic detection principles of the AppFreeze issue, see [Troubleshooting App Freeze Issues](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-app-freeze-way).

#### Fault Location

The three methods for locating the AppFreeze issue are as follows: checking the freeze stack, checking the trace, and checking the logs.

#### Method 1: Checking the Freeze Stack

Currently, the AppFreeze issue is detected from the following dimensions. Understanding the principles of the AppFreeze issue is helpful for HarmonyOS app developers to locate and analyze the issue.

| **Fault Type** | **Description** |
| --- | --- |
| THREAD_BLOCK_6S | The main thread of the app is suspended for a long time. |
| APP_INPUT_BLOCK | The user input response times out. |
| LIFECYCLE_TIMEOUT | The ability lifecycle switching times out. |

**THREAD_BLOCK_6S** (the main thread of the app is suspended for a long time) is mainly reflected in the AppFreeze issue at the top of the **libark_jsruntime.so** stack.

This type of issue indicates that the main thread of the current app is suspended or too many tasks are executed, affecting the smoothness and experience of task execution.

Such a fault can be detected as follows: The watchdog thread of the application periodically inserts an activation detection to the main thread and inserts a timeout reporting mechanism to its own thread. If the activation detection is not executed within 3 seconds, the **THREAD_BLOCK_3S** event is reported. If the activation detection is not executed within 6 seconds, the **THREAD_BLOCK_6S** event is reported. The two events are matched to generate the AppFreeze log of **THREAD_BLOCK**. When the issue occurs, a freeze stack is generated, including the warning stack (3s) and error stack (6s).

The following information can be obtained by analyzing the freeze stack:

1. By parsing the code lines at the top of the stack, you can know the code logic that is being executed by all threads of the app in 3s and 6s.
2. If the stacks in 3s and 6s are inconsistent, it indicates that the service code is still being executed between 3s and 6s, and the thread is not suspended. In this case, you need to check whether the thread is busy due to heavy tasks executed by the app. This can be further confirmed by using the trace and log.
3. If the stacks in 3s and 6s are the same, you can check whether there is a deadlock caused by the lock held by the main thread and other threads.
4. You can also check whether there are function calls that take a long time, such as DumpHeapSnapshot and RegExpExecutor::Execute, based on the call stack.

#### Method 2: Checking the Trace

The stack of the frozen state only shows the instantaneous stacks of 3s and 6s (some frozen states even have only the instantaneous stack of 6s). To know the status of the entire application process within 6s before the application is frozen, you can further analyze the trace in the application development state. View the trace before the freeze and pay attention to the following information:

1. Check whether there is a large blank area in the main thread. If there is, it indicates that the main thread is waiting for a lock. In this case, you can further check which thread is waiting to wake up the main thread.
2. Check whether a function call in the main thread takes too long. If a function call takes too long (for example, more than 3s), the function call may be the root cause of the freeze. In this case, you need to optimize the function.
3. Check whether a function in the main thread is frequently called. If yes, the possible cause is that the for loop logic is improper.
4. Check whether the main thread frequently triggers GC. If yes, the application may have memory leaks. In this case, you need to locate the memory leak.
5. Check whether there is a large runnable section in the main thread. If yes, it indicates that there is a scheduling problem. In this case, you need to check whether there are too many high-priority tasks in the application or contact the scheduling domain for assistance.
6. Check whether there is a large uninterruptible sleep section in the main thread. If yes, it indicates that there is a D state problem. In this case, you need to analyze the cause of the D state problem.

#### Method 3: Viewing Logs

Sometimes, the problem cannot be demarcated based on the freeze stack and trace (for example, the trace at the corresponding time point is lost or the code logic that is being executed cannot be viewed in the trace). In this case, you need to use the log information before the freeze to further locate the problem. View the logs before the freeze and pay attention to the following information:

1. Check whether the main thread still frequently prints service logs before the freeze. If yes, the possible cause is that the service is busy. In this case, you need to find the corresponding code logic based on the printed log information and optimize it.
2. If only a few logs are printed before the freeze, check the last few log information and find the corresponding code to check whether a deadlock occurs or the function execution takes a long time.

#### Category

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/9hxvLFEjS8OOZk2q_xsamw/en-us_image_0000002824005441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FEA498BF4E76CD13F31D086F37B0003347D49FB9214A95671AB4883C43FCDC3)

The root causes of the app freeze (AppFreeze) problem on the top of the stack in Ark and the typical characteristics of each problem are summarized as follows:

#### Application Issue

1. The application code logic is complex and the execution takes a long time, resulting in the freeze. The typical characteristics of this problem are as follows:
  1. If the application JS code executed by the freeze stack in 3s and 6s is the same after the stack top of the JS runtime is removed, the application may be frozen due to timeout caused by the execution of time-consuming functions. For details, see case 1.
  2. The trace shows that the main thread of the application frequently calls an application API. For details, see case 2.
  3. The trace shows that the main thread of the application takes a long time to call an application API. For details, see case 3.
  4. Key app logs are printed in the logs before the freeze. For details, see case 4.
2. Frequent GC or OOM dump is triggered due to memory leakage. The typical characteristics of this problem are as follows:
  1. The trace shows that GC is frequently triggered. For details, see case 5.
  2. Dump is triggered by OOM. The DumpHeapSnapshot API is called in the Freeze stack. For details, see case 6.
3. There are too many high-priority tasks. The typical characteristics of this issue are as follows:
  1. The total number of VIP Priority Event, Immediate Priority Event, and High Priority Event tasks in the Freeze file task queue exceeds 400. For details, see case 7.
  2. The top of the stack contains two frames of napi and four frames of libruntime. After the first two frames are decompiled, they are IsValidScriptBuffer and RunScriptBuffer. For details, see case 7.
4. The stack shows that the so library of the application holds the lock and waits for the lock. The typical characteristics of this issue are as follows:
  1. The stacks of 3s and 6s are the same.
  2. The main thread is waiting, and other threads hold the lock and do not release it.

#### Scheduling Issue

The thread priority is low, and the CPU resources cannot be scheduled. As a result, the application process remains in the runnable state, and the application screen is frozen. The typical characteristics of this issue are as follows:

- According to the trace, the main thread is in the runnable state for a long time. For details, see case 9.
- The main thread sleeps and waits for the child thread to wake up. The child thread is runnable.

#### System Library Issue

1. The system library code logic is complex and the execution time is long, which causes the freeze. The typical characteristics of this issue are as follows:
  1. After the top of the stack of the JS runtime is excluded, the system library code executed by the Freeze stack of 3s and 6s is the same. For details, see case 10.
  2. The trace shows that the main thread of the application frequently calls an API of a system library.
  3. The trace shows that the main thread of the application takes a long time to call an API of a system library.
  4. Key system library logs are printed in the logs before the freeze.
2. The stack shows that the system library so holds the lock and waits for the lock. The typical characteristics of this issue are as follows:
  1. The stacks of 3s and 6s are the same.
  2. The main thread is waiting, and other threads hold the lock and do not release it. For details, see case 11.

#### I/O Issue

The D state issue is caused by read/write problems. The typical characteristics are as follows:

- The main thread is in the uninterruptible sleep state for a long time. For details, see case 12.
- The main thread sleeps and waits for the child thread to wake up. The child thread sleeps uninterruptible.

#### Typical Case Analysis

#### Case Analysis of App Issues

**Case 1: The same JS code is called in 3s and 6s.**

The following figure shows the call stacks of an application screen freezing (AppFreeze) issue in 3s and 6s. The top of the stack is JSStableArray::IndexOfBigInt, which is a Builtins API. No lock is added in the process. Therefore, the deadlock issue can be excluded. As shown in the preceding figure, the application code lines executed by the 3S and 6S stacks are the same, except for the top of the JS runtime stack: LeakXXXModel.ts:440:1. It is suspected that the thread is busy due to cyclic calls. After confirmation, the root cause is that the execution of a large for loop in the corresponding application code takes a long time. This problem is resolved after the code is optimized.

3S stack:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/cMA3gq9OS3KdxVrG1Lbxgg/en-us_image_0000002823965445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AEC63E3E1AC9177674EFAB54266994D87038D811E602172F17317417B236106)6S stack:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/TQaPYSoZRc-0KRvmOzskyg/en-us_image_0000002795405456.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BF1771EC3A35355A352615E079D3ECC4C5E62F37A3F102EF72FCFEE513B863E)

Solution: The following is a pseudocode example of the **findXXXList** API, which is used to return a list of missing messages in the [start, end] range. When the indexList is large, it takes a long time to traverse the indexList, which may cause app freeze. The workaround on the partner side is to set a timer for timeout detection. When the for loop code execution times out, the loop exits directly to avoid app freeze.

```
public async findXXXList(indexList, start, end) {
    let needBreak = false;
    setTimeout(() => {
        needBreak = true;
    }, 100); // Timer
    while (start <= end) {
        // do some thing
        start++;
        if (needBreak) {
            break; // Exit upon timeout.
        }
    }
}
```

**Case 2: The main thread of an app frequently calls an app API.**

The following figure shows the trace of the main thread in this case. The trace indicates that the application frequently calls an API. A small segment of the trace is opened and it is found that the deserialization API is frequently called. The deserialization time of each segment is longer than 1 μs. The deserialization API is called when data is transmitted across threads in an application, for example, when the **PostMessage** API of Work or the **execute** API of TaskPool is called. Therefore, it can be confirmed that the root cause of the freeze problem is that the application frequently transmits data across threads.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/TIrGuCUVQuKfTWEVHmob4g/en-us_image_0000002823965471.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=0220BCF79AD825090A99370BACDEF338C8C147059C108D35DB77BF320942C2CB)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/hmi1lXQNRuGh1ntEdQOkqA/en-us_image_0000002824005423.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EB1CC210376340A98CBE4DA4F839D7BD53C0BF928074943DD83B9DD85FC0CBF)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/UBhnnVvwS3qFuG1dT2qwdQ/en-us_image_0000002795405484.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=7662A09CD4C8968395933DE0DA439FE1E69BEBE3E5D9947056859B34E67A5949)

Solution: Reduce the operations of frequently transmitting data across threads in the same period.

**Case 3: The main thread of an app calls an API that takes a long time.**

In this case, the top of the stack of the frozen application is performing regular expression operations. The trace shows that the main thread keeps performing regular expression matching, causing timeout and freeze.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/hgpApTzaQuiSgBa3eKW1HA/en-us_image_0000002795405468.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B811A625EB42692595D52CA4AD226D2AEA0826FC20B52439181A17BA9087CBF6)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/V3jLiPvxTRa5HmS-PJgVwg/en-us_image_0000002795405450.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=93B4FE518536F6173261C67EFBF542F979AD5045E4E8510CD70F0BEC50C0D541)Solution:

1. Optimize the regular expression matching logic to avoid regular expression matching of ultra-long character strings.
2. Perform time-consuming operations in the taskpool thread to avoid blocking the main thread.

**Case 4: Key app logs are printed before the freeze.**

The following is a case of a service process suspension. The problem cannot be demarcated through the freeze stack and trace. Finally, the root cause is analyzed based on logs.

According to the trace analysis, the trace shows that the GC is cyclically invoked. However, the percentage of the GC in the running state is not high each time, which complies with the GC invoking rules. Therefore, it is confirmed that the problem is not caused by the GC. The possible cause is that the running status is not instrumented, resulting in no response. Therefore, the problem cannot be further located.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/fb_GtbMMQ6W3zEGbEPqPoQ/en-us_image_0000002824005427.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=8810B26C41421E6F8227F27CF295FEAE93C39D9B4533590EC26EDEE9657B1694)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/jUCkFFiuTHivaWH37VMzAA/en-us_image_0000002824005435.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=59082D73F526082CFA8DC65F846C313FE0F9694B918E4346BDE93055CB9F5C58)

According to the HiLog analysis, the HiLog searches for the crashed thread 28040, which crashes at 06:44:16 and is suspended for 6s. It is suspected that the problem occurred around 06:44:10.

Further analysis of the HiLog logs shows that the application keeps calling the **FusionSearch** API. After confirming with the application, it is confirmed that the problem is caused by the cyclic calling of the **FusionSearch** API.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/BZdTIqpoRKy4zgsDvc4E9A/en-us_image_0000002795565426.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=59C3916DC68D00FB4578E4DA6140AF54DE962676751D9A5453D5BD717DCE385D)**Case 5: Frequent GCs caused by memory leaks**

The following figure shows the trace of this case. It can be seen that the main thread keeps triggering GCs, which almost occupies the entire thread. When the application memory is normal (far less than the upper limit of the application JS memory), the GC threshold is increased based on the size of the surviving objects after each GC to prevent frequent GCs. However, when memory leakage occurs in the application, the JS memory occupied by the application may be always on the edge of OOM, and the space for adjusting the GC threshold is very limited (the GC threshold cannot exceed the upper limit of the JS memory). As a result, frequent GCs may occur.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/hMYokKbnS12JNlDI3gS3mQ/en-us_image_0000002823965443.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B20D2E650F35219C6B755431FFC44D7A0E5D0D76AE41E71E0FA5AFBAC3F08471)To further verify the preceding hypothesis, further analysis is performed based on the GC logs. According to the logs, the allocated ArrayBuffer memory of the application has reached 1.4 GB, and the GC still cannot release the memory. In addition, the total memory size is close to 3 GB, including the NativeBindingSize. According to the GC memory triggering policy of the VM, when the native memory exceeds 2 GB, the GC is triggered each time the memory is allocated.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/WRxPPf5kT4GtLfsmBN4IiA/en-us_image_0000002795405462.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=5595E43887E8008A4101B38E53B03BD88B6698DFF530A897B3119F5CE69F401F)Solution: As analyzed above, this problem is actually converted from a freeze problem to a memory leakage problem. Application memory leakage can be classified into two types: JS memory leakage and native memory leakage. For JS memory leakage, you can use the HeapSnapshot tool to generate memory snapshots to help locate the problem. For details, see [Memory Leak Analysis: Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-snapshot). For native memory leakage, DevEco Profiler provides basic memory scenario analysis Allocation. For details, see [Memory Analysis: Allocation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations).

**Case 6: OOM dump triggered by app memory leak**

The typical freeze stack of this problem is as follows. A JS thread (main thread, taskpool thread, or worker thread) triggers the dump of the OOM. The stack shows that the **DumpHeapSnapshotBeforeOOM** API is called. The cause of this problem is that the VM memory of a JS thread exceeds the upper limit (448 MB for the main thread and 768 MB for the worker and taskpool threads). This is generally caused by memory leakage in the application. The solution is the same as that in case 5.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/c4WEA7hCSWudYHGhY5bbrw/en-us_image_0000002795565408.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=5469D6817838022356F250E1A82309039999579D7D66215DBFEBB793D7960C80)**Case 7: Too many high-priority tasks**

Working Principle

The dump information about the task queue is contained in each freeze file. Tasks with higher priorities preempt the queue resources of tasks with lower priorities to ensure that the tasks with higher priorities can be executed as early as possible.

The detection mechanism of **THREAD_BLOCK_6S** is that the watchdog throws a watchdog task (Timer) to the main thread queue every 3s. These tasks must be executed by the main thread within 3s after being thrown.

The watchdog task is a high-priority task (High Priority Event). Therefore, if the total number of VIP Priority Event, Immediate Priority Event, and High Priority Event tasks in the task queue is too large, the watchdog scheduled task may fail to be executed in time. As a result, the app freezes.

Features:

Generally, if the total number of tasks in the three types exceeds 400, the app may freeze. In this case, the app needs to be optimized to reduce the number of high-priority tasks.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/7JsIOLBVQmaeFm658HlZkg/en-us_image_0000002795565384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CAFA0E791F145AF0C542A1EEC2DD761A04AA7A59610F5EAA74A5A92EB68853A)There are too many high priority events.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/gStPfp1-TVOtpNAix5u3nA/en-us_image_0000002795565392.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=223778EC202D6B6F8C174068C437DC21B1BCA6C6DE3BF360674FA64831A108CB)There are too many immediate priority events.

**Case 8: Encrypted app**

Principle: The main thread cannot obtain the decryption key for a long time. As a result, the main thread is suspended for a long time and then freezes.

Characteristics: This problem can be determined only by the stack. The 00 frame and 20 frame are basically the same. After the 01 and 02 frames are decompiled, the result is IsValidScriptBuffer and RunScriptBuffer.

Solution: This problem is generally caused by the installation mode of the encryption application hdc install. You can reinstall the application from the application market.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/9KchuuGER42W5i_kDtzDqQ/en-us_image_0000002795405476.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA6486FF4256B7B3A706B9D5D80A96EEB60FB1FFAA77CECE02D8E287542DA7FB)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/C87Uo7ZjRh2D2omfYlQDhA/en-us_image_0000002824005461.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3DC709193E535BDB6DF22B347F7BBEA07A672A121DB987EEA7687A20D94FD66)Check the kernel stack. It is found that the code logic enters the kernel code and waits for the lock.

#### Case Analysis of Scheduling Issues

**Case 9: The GC thread of the background application cannot be scheduled due to high CPU load of the entire system.**

A typical feature of scheduling problems is that there is a long period of time when the trace is in the runnable state before the freeze. The following figure shows the trace of the appfreeze issue of the hiviewx app. According to the trace, all threads of the app were in the state that they could not be scheduled before the issue occurred. At this time, the main thread was triggering the GC of Ark VM. Therefore, the freeze stack was suspended in the GC of Ark VM.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/JrnZWUViQA2b_DEicS7-pQ/en-us_image_0000002824005433.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C8E14F5E9E51E20074F57984C96F66BFFC9B8F3AE736280DB2512BA3B980625)Further analysis of the logs showed that the CPU usage of the entire device reached more than 60%. However, hiviewx was a background app, and the GC thread had a low priority. In the heavy-load scenario, the CPU resources could not be scheduled, resulting in execution timeout.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/Rymv7IuiR6W8YYva2rQACg/en-us_image_0000002795565424.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCC904C778507014DD6261A5E739A33BCC71C7758384C834D4D1B207EFA150F5)

Solution: The GC was triggered by the IdleGC function, which was triggered when the VM determined that the process was idle. In the heavy-load scenario, the IdleGC function can be disabled. Before the GC task is triggered in the idle scenario, the current CPU usage is obtained. If the CPU usage is higher than 50%, the task notifications are not sent.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/k8YQsifHQum4gyq6W-otFg/en-us_image_0000002823965439.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6FD20B25AFE8C4BEAC76C53CD53F630AE4A9320834A65FBEBA8D0D0A69981C9)

#### Case Analysis of System Library Issues

**Case 10: After the stack top of the JSRuntime is removed, the system library code executed in the freeze stack at 3s and 6s is the same.**

Background:

A Beta user reported that the online table editing on the web page suddenly stopped responding, and the table did not respond to clicks.

Troubleshooting:

According to the trouble ticket, the Beta user only provided the AppFreeze and HiLog logs. The best analysis method is to view the trace. However, the trace of the crash point was missing. Therefore, the analysis can only be performed based on the AppFreeze and HiLog logs.

3s stack:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/Jfu74Ew8QwqWHvW4olgkzA/en-us_image_0000002824005421.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=57EAB2CB5A91A7F1261FA0171ABD7A1F91A42D9276EECCA742CC2DD3F6BE9CFD)

6s stack:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/HijxW5vySlGEJ3jAm7Yraw/en-us_image_0000002823965461.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=8105202148627CAC845CED0121DAFE7D4F50A083B71181D6A8EF5B2FE6298A8B)According to the 3s and 6s stacks, the top of the stack is **libark_jsruntime.so**, but the top of the stack is different. As the trace cannot be provided, the analysis can only be performed based on the stack and logs.

By further checking the stack, it is found that the call stacks of 3s and 6s under **libark_jsruntime.so** are the same. Then, skip libark_jsruntime.so and find that the deep copy (**getDeepCopyOfObjectRecursive**) of ArkUI is being called.

Then, check the logs at the corresponding time point. It was found that the GC operation was performed for a long time before the appfreeze occurred. This indicates that the app was executing the JS logic. Based on the crash stack, it was found that the app was performing a deep copy of a large object, which caused the appfreeze.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/YhHy3waLS0WWlZTcJoj8aQ/en-us_image_0000002795565416.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8330DEF9AB9A5CF71F4F9523847A446FB895C8C7D329E47AE7F607C69E495F9)

Solution: When the @prop decorator is used to modify a child component, the child component object is deeply copied when the parent component is refreshed. When the child component is complex, the copy may time out. After the application is checked, the @ObjectLink decorator is used to avoid the overhead of deep copy.

**Case 11: App freeze caused by system library deadlock**

Background:

The HUAWEI Video app was frozen. The 3s and 6s stacks showed that the main thread was always waiting.

3s stack

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/gzp_4vieRnS9yJ-pT4ZJtg/en-us_image_0000002795405482.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9DEE640938BC2065471AA992DCDE28E04943F48FD9F92D5057FF34F036A9219)6s stack

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/fHTSj6zwTTmNr3LhPPud6w/en-us_image_0000002795565398.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=F10583DE9C64BF22FB89747E9D53A68E8790B7B6FD08C5A4D8EDA26DEAB8BC99)Locating process:

The stack of the main thread is 3s and 6s, and the main thread is always in the wait state. This problem occurs when the main thread needs to wait for other threads to wake up, but other threads are deadlocked. As a result, the main thread cannot be woken up and the screen is frozen. Therefore, you need to check which thread the main thread is waiting for to wake up, and then check whether the corresponding thread is deadlocked. In this scenario, the main thread is in the UpdateState state, indicating that another thread has initiated the SuspendAll task to trigger the SharedGC. However, the SharedGC needs to wait until all threads are suspended. It is suspected that other work/taskpool threads are deadlocked. As a result, the threads cannot be suspended. Check the status of other threads in the stack. It is found that thread 18544 holds the lock and initiates the SuspendAll task (the **AllocateWithExpand** API holds allocateLock_). However, thread 18545 calls the **TryAllocate** API and waits for the allocateLock_ lock. As a result, a deadlock occurs.

1. Observe the frozen screen stack and lock the problem direction.
  Check the frozen screen stacks of 3s and 6s. It is found that the two stacks are the same and the main thread is in the wait state. Generally, this problem occurs because the main thread is blocked due to waiting for a resource (such as a lock or signal) instead of being busy due to time-consuming tasks. Therefore, the problem is caused by thread deadlock.
2. Analyze the root cause of the main thread waiting.
  Analyze the stack information. It is found that the main thread is executing UpdateState, which is usually related to the garbage collection (GC) mechanism of Ark runtime. The wait state of the main thread is probably caused by the fact that another thread has initiated the SuspendAll task (to suspend all threads for garbage collection). As the suspended thread, the main thread needs to wait until the SuspendAll task is complete before it can be woken up.
3. Locate the cause of the SuspendAll task suspension.
  The SuspendAll task needs to wait until all threads are suspended. If a thread cannot be suspended, a deadlock occurs. Check the status of all other threads recorded in the frozen screen file. The stack of thread 18544 shows that it initiates the SuspendAll request when holding the allocateLock_ lock in the AllocateWithExpand function.
  The stack of thread 18545 shows that it is trying to obtain the allocateLock_ lock in the TryAllocate function. Therefore, it is in the waiting state.

The deadlock chain is formed as follows:

Thread 18544 holds the allocateLock_ lock and needs to wait until all threads (including thread 18545) are suspended before the SuspendAll task can be completed. However, thread 18545 needs to obtain the allocateLock_ lock first to continue execution and enter the suspendable state. This leads to a circular wait: 18544 waits for 18545 to suspend, and 18545 waits for 18544 to release the lock. This is a typical deadlock scenario.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/IdDUX2IxTACQWcRRNnWdog/en-us_image_0000002823965451.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=C16920067AA4A7EDCE1E9C62076AC84CAB2F762D0F91072F38587017F6C7596E)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/PCnE4_4EQ5KmwdboyaYfDA/en-us_image_0000002824005455.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFA069969E1690E26B0FE82B880CD219774E1A064CC780BEB74804338D7448E0)

Solution: When writing multi-thread code, developers must properly manage the lock status to prevent deadlocks between different threads. In the preceding case, the solution is not to initiate SuspendAll when holding the lock. The modification is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/8YVSsC71SDWgSg6jLFYvOw/en-us_image_0000002824005449.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=335173294275E9F08816683F286A05ABC8182EBED245E4A2D44AED67BB5E204E)

#### Case Analysis of I/O Issues

**Case 12: Frequent writes in the read/write alternation scenario affects read performance.**

Background: The application is suspended when it is started. The instantaneous stack is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/MjAnAsJlTpWKJLKC8XmEdw/en-us_image_0000002824005439.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=68DAB747C816AE9CB22408FB0B69F0F96B60FE46C2F2333E88A4435A11EB49B5)Fault locating process:

The instantaneous stack is related to the vm loading the **abc** API.

According to the trace information, the main thread spends most of the time on I/O operations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/won1w_w4RP6nlN1m9McsnQ/en-us_image_0000002795565386.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=42BD378F7A2AA5A017074E050A4CE658DFAB179D4370AE7FD89429237627A930)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/TvRS_YMiTmC4tX4UBcUijA/en-us_image_0000002823965459.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBEB50D6B1EF2BE104518ADC03989A2C2EA4542F523C6A27782DB9C4B61A5C10)

Analysis

The I/O behavior cannot be determined only by the io/non-io displayed in the trace information. Instead, the I/O behavior should be determined by the wakeup relationship. If the next runnable after uninterruptible sleep is displayed as udk-irq thread wakeup in the trace information, the I/O behavior is triggered. According to the trace information, fsverity, fsignature, and hmfs_txn are related to I/O operations. However, verification operations are performed on I/O operations. The I/O behavior analysis direction is as follows:

In the current version, many file systems have been switched, and there may be more threads involving I/O operations than before. However, the wakeup relationship will eventually converge to the udk-irq thread.

- erofs_unzipd: read-only file system, which reads unzip threads from the I/O disk.
- fsverity_rt/fsignature_rt: verifies the permission of the first I/O disk read file.
- hmfs_txn: related to hmfs I/O in the data directory.

The preceding information shows that the overall I/O performance is poor and the write volume is large in the problem scenario. As a result, the component frequently performs GC, reducing the I/O bandwidth of the component. In addition, in the read/write alternation scenario, writes affect the read performance, causing the performance of some read I/Os to deteriorate.

According to the analysis of the read/write scenario, the BMS is installed in the background. During the installation process, the HAP package needs to be copied for three times, and the I/O volume is large. As a result, the read I/O performance deteriorates and the system is suspended.

Solution: In the original application installation process, the HAP package is copied for three times, resulting in a large number of I/O writes. The final optimization solution of the package management subsystem is to optimize the time required for copying the HAP package for the last time and change the copy operation to rename.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/focG6sEgRrODRqu7UGF5pA/en-us_image_0000002795565418.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=50A4775371C929EC9729DF84094EDB2644D1A73DB27F303878098CB77229FA29)

Installation Procedure

1. The AppGallery thread downloads the HAP package from the network and saves it to the tmp file, which is 2.6 GB in total.
2. After the download is complete, the tmp file is renamed to entry.hap. This step does not involve I/O operations.
3. The AppGallery thread invokes the StreamInstall interface of the BMS to write the HAP package to the stream_install folder of el1. (The HAP package is copied from the AppGallery directory to the BMS directory.) The size of the HAP package is 2.6 GB.
4. The BMS thread of the Foundation copies the HAP from stream_install to security_stream_install. (For security reasons, the fd returned in step 3 to the AppGallery client may be tampered with. Therefore, the HAP is copied to the security directory again.) The total size is 2.6 GB.
5. The installs thread unzips various .so files from the HAP package, which is 300 MB in total.
6. The installs thread copies the entry.hap file from the security_stream_install folder to the app sandbox, which is 2.6 GB in total.
7. After the installation is complete, delete the HAP files from the two folders in el1 and the HAP files in the AppGallery sandbox.

#### Recap

To locate and demarcate the screen freezing issue, you need to analyze the freeze stack, trace, and log information. You need to extract the typical problem features and preliminarily determine whether the problem is caused by the app itself, system library, scheduling, or I/O. Then, further determine whether the problem is caused by complex code logic, frequent API calls, or deadlock. Finally, confirm the solution based on the root cause of the problem.
