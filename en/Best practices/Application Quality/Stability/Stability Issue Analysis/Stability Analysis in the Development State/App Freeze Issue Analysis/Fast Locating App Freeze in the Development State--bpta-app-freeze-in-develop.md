---
title: "Fast Locating App Freeze in the Development State"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-freeze-in-develop
fileName: bpta-app-freeze-in-develop
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Analysis in the Development State > App Freeze Issue Analysis"
updated: "2026-11-23 13:53:57"
---
# Fast Locating App Freeze in the Development State

#### Introduction

When an app screen freezes, developers may observe the following symptoms:

1. No response: The app screen does not respond to user operations (such as swiping or tapping buttons).
2. System dialog box: After 3 to 6 seconds, the system displays a dialog box indicating that the app is not responding, prompting the user to wait or close the app.
3. App crash or forced termination: If the screen freezing persists, the system may forcibly terminate the app process to ensure overall smoothness, resulting in the app crashing.
4. Log characteristics: Specific fault type keywords, such as THREAD_BLOCK_6S (main thread screen freezing timeout) and APP_INPUT_BLOCK (user input response timeout), may appear in system or app logs.

This document describes high-frequency screen freezing scenarios and analysis cases to help you quickly locate screen freezing issues.

#### High-Frequency Screen Freeze Scenarios

#### THREAD_BLOCK_6S (main thread screen freezing timeout)

- Trigger conditions
  1. If the main thread does not execute the activation detection task within 3 seconds, the system reports the THREAD_BLOCK_3S warning event and captures an instantaneous stack (warning stack).
  2. If the main thread does not execute the activation detection task within 6 seconds, the system determines that the main thread has frozen the screen, reports the THREAD_BLOCK_6S main thread screen freezing event, and captures the final stack (error stack).
  3. After the two events are matched, the system generates a complete app screen freezing log and usually forcibly terminates the app.
- Root cause
  This indicates that the main thread of the app is blocked for a long time and cannot process new tasks. Common causes include time-consuming calculations, synchronous network requests, large file I/O, or complex UI rendering performed on the main thread. In addition, if there is a deadlock or too many high-priority tasks in the message queue, the system cannot schedule watchdog tasks in a timely manner.

#### APP_INPUT_BLOCK User Input Response Timeout

- Trigger conditions
  If the receipt from the app times out, the system determines that the user input response times out and reports an APP_INPUT_BLOCK fault.
- Root cause
  The main thread is busy or blocked, and therefore cannot process input events in a timely manner.

#### Criterion-based Troubleshooting Process

Fault logs are generated during screen freezing detection, including the screen freezing stack (3s Warning stack and 6s Error stack).

1. **Obtain the screen freezing log.**

You can directly go to the **FaultLog** module at the bottom of DevEco Studio or click the dialog box displayed in the lower right corner of DevEco Studio when the screen freezing occurs. For details, see the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/MlSET64WSTiJ7PcKaKugbA/en-us_image_0000002795564296.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=079F1C53EE84F08F3428BCF023F7608B8C27F9E222E0004EEA8CF9FC3A366632)

2. **View the information and analyze the fault type.**

Go to the **Fault Analysis** tab page and view the freeze type. For details, see the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/5FsIwzkkTFu8h5uH9UfZvQ/en-us_image_0000002795404364.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=24E1F8FE892B584F241D545C701B35A11E9CF977325CCC85CD004FFFA81A4DDE)

- THREAD_BLOCK_6S: The main thread of the app freezes (6 seconds in the foreground and 21 seconds in the background).
- APP_INPUT_BLOCK: The user input response times out.

3. **Analyze the main thread stack.**

Check the sampling stack for fault locating. There may be no sampling stack in some scenarios. If there is a sampling stack, check whether the sampling stack is consistent.

- Consistent sampling stack: If the main thread is blocked, analyze the stack information.
- Inconsistent sampling stack: If the proportion of sampling stacks that are the same exceeds 30%, the main thread is busy. Analyze the stacks that account for more than 30% to locate the fault. If the proportion of sampling stacks that are the same does not exceed 30%, you are advised to perform big data analysis using the APMS.
- No sampling stack: Check whether the stacks at 3s and 6s are consistent on the 3s/6s Compare tab page. If they are consistent, the main thread is blocked. Analyze the 3s/6s stacks to locate the fault. If they are inconsistent, the main thread task is still being executed, and the suspended stack cannot be determined. In this case, perform big data analysis using the APMS.

4. **Optimize the code to fix the issue.**

Based on the service path and system load information, infer the service code logic that causes the main thread to be busy or blocked, and optimize and fix the issue.

The following figure shows the criterion-based troubleshooting process for screen freezing issues.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/WN--tgAuThST2QPIVGR8Wg/en-us_image_0000002795404360.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=29DFF8A0327503AA213B84BADA51F2FFCFF38762DE516F2BBFD7448DB7FC6AC6)

#### Screen Freeze Analysis Case

#### Case Background

During developer testing (such as tapping a button, swiping the screen, or pressing a key), the app screen does not respond at all, as if it is frozen. After about 5 seconds, the system terminates the app process or displays a message indicating that the app does not respond.

#### Analysis Process

1. **Configure the app to obtain screen freeze enhancement logs.**
  Before viewing the sampling stack data, configure the following environment variable in the
  AppScope/app.json5
  file to obtain the app screen freeze enhancement logs:
  ```
   "appEnvironments": [
      {
        "name": "DFX_APPFREEZE_LOG_OPTIONS",
        "value": "mainthread_sampling:enable"
      }
    ]
  ```
2. **View FaultLog.**
  Open the **FaultLog** window and double-click the app screen freeze log. View the **Event**, **Timestamp**, and **Reason** fields in the **FaultLog** header to preliminarily locate the scenario.
  For details, see the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/-BeLzT4wTu6oMR7nnl-wzw/en-us_image_0000002823964347.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCFEFBACCC81C7B179FAF871D639D1318D09C11F0BA32B2444675A85246DC720)
3. **View Fault Analysis.**
  The **Fault Analysis** tab page is displayed on the right of the **Fault Info** tab page. Click the **Fault Analysis** tab to view structured log information.
  Check the value of **Freeze type**. The scenario is THREAD_BLOCK_6S (main thread suspension timeout).
  For details, see the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/UcSefusPS5mMvHNnMbNwFA/en-us_image_0000002795404354.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA04795E160F9EE314FE43E816F64D20D117531A2B22486466826D5B1666820F)
  **Compare the stacks of 3 seconds (Warning) and 6 seconds (Error).**
  - If the stacks of 3 seconds and 6 seconds are inconsistent, the thread is still executing service code. The main thread may be busy due to heavy tasks. In this case, further confirmation is required based on the sampling stack. For details, see the following figure.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/YKNwSKS9SfaxJ677OK90ag/en-us_image_0000002795564294.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AC63DC66197DBB12E0548BF069AEFDFD32CE4B6531D2C619CB0720E786E7147)
4. **Analyze Sampling Stack.**
  The **Sampling Stack** tab page displays the application stack (marked in green) and system stack (marked in blue). For details, see the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/nVMxQC3lS7edoORBq01qXw/en-us_image_0000002824004335.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=D615CE786553F48FBE7B50D55CDEB82CE3A38AD8E840DD8ED850F3EA797AA902)
  Click the button to switch the chart type to the stack flame graph, which identifies stack types in different colors. The red part indicates the abnormal stack, which points to the service page in the figure. Based on the scenario where the 3s and 6s stacks are inconsistent in the previous step, you need to locate the service logic that causes the main thread to be busy on the page. For details, see the following figure.![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/SK94TPXqSHSbIZ6cV6jMdQ/en-us_image_0000002795566022.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=2ED3B57F8572D6F26BA7A6CE7CC7A039695533E7CD32A7C7E5269EBA1043711C)
  After checking the corresponding service code, developers can find two major issues that cause the main thread to be busy.
  1. This is an empty loop that runs continuously on the main thread for 3 seconds. The loop body does not perform any operations and simply consumes CPU resources. During this period, the main thread is completely blocked and cannot respond to any UI events, touch inputs, or rendering updates.
  2. Ultra-large-scale synchronous I/O operations.
  For details, see the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/CtoN5JpCRqWlSN8ttzw1Bw/en-us_image_0000002823964339.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=3261AE3EF4E30A99C67835BA75A8E11E6ED51D75ECCEFDCB0615E2986C63625A)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/1s5pDYHyQ3ubYJ1BBeIifQ/en-us_image_0000002795404352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=56CA2F6440C32CA66E6CFDFFCC1D0A7FBF9755526CD761186A0937BA60F73090)

#### Optimization and Rectification

1. Remove the busy-wait loop.

2. Use asynchronous APIs instead of synchronous APIs.

3. Set a proper number of loop times based on actual requirements.

For details, see the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/lLoIAI_kSiWkOiGPzMnq2g/en-us_image_0000002823966061.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=93CAAFB92EBA3ECA70D46A75348D340ECD50CD03AC62D024714C925D6AAAF79E)

#### Common Rectification Suggestions

Based on the problem characteristics, the root causes of screen freezing can be classified into the following types:

1. Application code issues: For example, time-consuming functions are executed, frequent GC occurs due to memory leaks, or there are too many high-priority tasks. The optimization methods include moving time-consuming operations to the child thread, reducing memory leaks, and properly controlling task priorities.
2. Deadlock: The stack shows that the lock is held and waiting. Check the lock usage in the code to avoid circular waiting.
3. Scheduling issue: The trace shows that the main thread is runnable for a long time. Adjust the task priority or contact the scheduling domain for assistance.
4. System library or I/O issue: The stack is stuck in system library calls or I/O operations. Check the time consumption or I/O blocking of the system library interface.
