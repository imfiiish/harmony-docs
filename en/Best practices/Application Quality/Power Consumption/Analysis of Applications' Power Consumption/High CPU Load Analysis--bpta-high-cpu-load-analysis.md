---
title: "High CPU Load Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-high-cpu-load-analysis
fileName: bpta-high-cpu-load-analysis
lang: en
section: "Best practices > Application Quality > Power Consumption  > Analysis of Applications' Power Consumption"
updated: "2026-11-23 13:53:16"
---
# High CPU Load Analysis

#### Obtaining Logs

To analyze the high CPU load issue, you need to start an Energy analysis task in the Profiler and reproduce the issue.

The IDE integrates a diagnostic feature for detecting abnormal high CPU load scenarios. The procedure is as follows:

1. Click the Profiler, select the application process to be analyzed, create an Energy session, operate the application according to the reproduction path, and capture information for about 15 seconds.
2. Observe the Energy Anomaly lane. If an anomaly is marked in red, a high CPU load anomaly has been identified.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/v-3AJQ6tRdSCaLc-OEoltA/en-us_image_0000002795405304.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=63302FABB14BB020282BE7C182E3E1FC6F34CD9DEB2DDD251823FE29154FBB08)
  The CPU load is the average load within 3 seconds. If a thread runs at the maximum frequency of the big core for 3 seconds, the load reaches 100%. If a thread runs on different cores at different frequencies for different durations, the load is proportionally calculated according to the chip computing capability and running time.
3. Click the arrow in More to view the functions that take a long time to execute. Then, analyze the causes of the long execution time.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/kJooV4pPRHqAUqL5DmLm8A/en-us_image_0000002795565248.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CD5A416F0752ABF8E5C2AAE994AF468A5A005256CF07A1F9A80C872171957A9)

#### Analysis

High CPU load may occur in the following scenarios:

1. High GC thread load. In this case, analyze memory usage through the Allocation and Snapshot templates.
2. High UI thread load. In this case, check whether redundant drawing exists and whether components are not reused based on the Trace lane. The analysis focuses on the frame rate, frame length, and display failures within the main application process, render_service, RSUniRenderThre, and RSHardwareThread pipelines.
3. High load of other threads. In this case, analyze the function stack base on the Callstack lane and identify if there are any abnormalities in the application's service logic, if long-duration tasks are being frequently executed, or if an infinite loop has occurred due to irregularities in the service logic.

For above cases, conduct a thorough analysis to pinpoint the issue. After confirming the root cause, fix it. Then, monitor whether power consumption and thermal performance meet the performance requirements. If not, repeat the aforementioned analysis and troubleshooting steps.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/FwGapK5PSXeBWjYRQ7Cn3g/en-us_image_0000002824005275.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C94F2530EB0E7724356566109A86C59093AAE7A446AD58C7636373322BE4CDE)

#### Analysis Procedure

#### Case 1: High Load of an Application Thread

When an application is used to watch videos while simultaneously viewing comments or recommendations, the mobile phone becomes severely overheated. The device temperature gradually returns to normal after the application is closed.

1. Enable the Energy template analysis in Profiler and reproduce the issue.
2. Observe the **CPU Core** lane to locate the thread with a longer running duration. For details, see [CPU Activity Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-cpu).
  Select the **CPU Core** lane. You can see the duration of application processes is relatively longer in the details panel.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/Mnh6DAE-TfmYZ6IfKm6zHA/en-us_image_0000002823965285.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD3E66B86E29D1EC44E1E36017D255538F754273CA08C5EA06C4A4D06C530F16)
  By checking the CPU frequencies in the Frequency lane, it can be seen that the frequencies for CPU cores are high, and CPU scheduling is frequent.
  The Frequency sub-lane indicates the CPU frequency. Hovering your mouse over the Frequency sub-lane displays the CPU's running frequency.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/S5L-zB1bTMGWMNByjhT2CA/en-us_image_0000002795565252.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=947F1EC3C6CC4167C5ED380679B8297EE0CAF63DBBF211AB8B426D785FC91336)
  When the frequencies of all CPU cores are high, select the **CPU Core** lane to view the CPU load source. In the details panel, you can see the CPU load primarily originates from the sub-threads (thread ID: 55523) on the application side.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/gigE508jRt2BA2SwmDM-8g/en-us_image_0000002795565246.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F1E22F870ED4CAE37D4C02E2A9E3126564C99E2844EB5F9C98EB1842CE2D53C)
3. Check the issue based on the threads with high CPU load. In this case, the CPU load is mainly caused by the sub-thread (thread ID: 55523) on the application side. You should use the [Analyzing Touch Completion Latency](https://developer.huawei.com/consumer/en/doc/best-practices/bpta-click-to-complete-delay-analysis) to analyze the tasks executed by the thread and investigate if there are any abnormalities in the service logic based on the function stack. This issue typically arises when the thread repeatedly executes time-consuming tasks or infinite loop logic.

#### Case 2: High GC Thread Load

During use of an application, the screen becomes severely hot, with the case temperature reaching as high as 40°C; after the application is closed, the temperature automatically returns to normal.

1. Enable the Energy template analysis in Profiler and reproduce the issue.
2. Observe the **CPU Core** lane to locate the thread with a longer running duration. For details, see [CPU Activity Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-cpu).
  Select the **CPU Core** lane. You can see the duration of application processes is relatively longer in the details panel. The application process name varies depending on the application. Generally, it is the same as the application bundle name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/mZe-3JSZT76AD2PytdrvRg/en-us_image_0000002824005281.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0650943F647DB050FD6AAA187D40A374FB6C572E61FCDC1372E068A6E3BC770)
  By checking the CPU frequencies in the **Frequency** lane, it can be seen that the frequencies for some CPU cores stay in the highest state during runtime. As shown in the following figure, CPU 10 and CPU 11 have their corresponding **Frequency** sub-lanes basically filled.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/u2fx-2VlSf2aXcTgj5JsAQ/en-us_image_0000002795405312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=904D541B41B009A81F129DBB9E6CA6B13655DB2B726A1B94DF549FD74DCB8F96)
  When the frequencies of some cores are high, select the **Slice** sub-lane corresponding to the core with a higher CPU frequency to view the CPU load source. That is, for the **Slice** sub-lanes corresponding to CPU 10 and CPU 11, you can see that the CPU load mainly comes from the OS_GC_Thread thread of the application process in the details panel.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/xDFARw2eRWS51NVrj36EFA/en-us_image_0000002824005277.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B561B0FA6214A05F54AFF3DB67198A3627EE0495C7BBE62DC4FE0FCCC9D0E6C)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/V_e6FHO6QnOBYGMB-OnagA/en-us_image_0000002823965293.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B5663207E7F44CEA8BB1BCBED29808C260B8DF0E4CE45CFED7BA72C97A1CF69)
3. Check the issue based on the threads with high CPU load. In this case, the CPU load is mainly caused by the OS_GC_Thread thread of the application process. When the GC thread load is high, you should analyze memory usage through the Allocation and Snapshot templates. For details, see [Memory Analysis: Allocation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations) and [Memory Leak Analysis: Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-snapshot).

#### Case 3: High UI Main Thread Load

When live streaming is watched on an application, the power consumption exceeds 100 mA and phone temperature is continuously rising.

1. Enable the Energy template analysis in Profiler and reproduce the issue.
2. Observe the **CPU Core** lane to locate the thread with a longer running duration. For details, see [CPU Activity Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-cpu).
  Select the **CPU Core** lane. You can see the duration of application processes is relatively longer in the details panel.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/zfCXvQasR1mey_sqrFXnSw/en-us_image_0000002824005283.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=209AFE7030F0BF0E832B9DFE03B6CE976BE59EAA2F3184EBCAFD5E3C468F6ABD)
  By checking the CPU frequencies in the **Frequency** lane, it can be seen that the frequencies for some CPU cores (CPU 10 and CPU 11) are high, and each CPU core scheduling is frequent.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/5lv3TqLbT_OfBxXUFOg5Ng/en-us_image_0000002824005287.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=773E8A4ED7BDF913E550D823604657EAD3D5556CA08F18C0F266A1764B86C03E)
  Check the CPU load sources in the details panel under the **CPU Core** lane. In the details panel, you can see that the CPU load mainly comes from the main thread of the application UI (thread ID 43436, which matches the application process ID).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/FiSiqjszSI-LTi2O0fA1tw/en-us_image_0000002795565238.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=50741F3A4777E91A7CCEBE106A05970D8F247BCD4C6D04E313FA810958CD763F)
3. Check the issue based on the threads with high CPU load. In this case, the CPU load mainly comes from the application UI's main thread. You should analyze whether redundant drawing exists and whether components are not reused based on the Trace lane of the UI main thread.
  First, find the Trace lane corresponding to the UI main thread, which can be found using the application bundle name or the thread ID obtained in the previous step. Second, choose the corresponding thread lane and then choose **Thread States** in the details panel to see that the proportion of threads in the Running state is very high.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/dju0MT1iQVa2HfemScCeTA/en-us_image_0000002823965295.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=E797A475ACFC4311399129479708126750250908B756DC1283270E6BA3D5A9E0)
  Third, in **Slice List** panel, check whether redundant drawing exists and whether components are not reused. You can see that the image with **[id: -1]** continuously performs the drawing task, with occurrences reaching over 40,000. Also, you can use ArkUI Inspector to check related issues. For details about how to use the ArkUI Inspector, see [Layout Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-arkui-inspector).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/hcrKwkgKQWWrmz7gBT0TeQ/en-us_image_0000002823965291.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E38D175F4E2FE97D976F486B0A85C35D9F958114A92287C18FFFC7D121183D4)
