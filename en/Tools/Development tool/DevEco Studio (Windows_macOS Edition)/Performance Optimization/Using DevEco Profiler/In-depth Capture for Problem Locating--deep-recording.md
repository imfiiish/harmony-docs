---
title: "In-depth Capture for Problem Locating"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording
fileName: deep-recording
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Using DevEco Profiler"
updated: "2026-12-03 06:50:58"
---
# In-depth Capture for Problem Locating

#### Function Description

You can select an analysis task specific to the performance problem scenario to perform in-depth analysis on your app/atomic service. Currently, the following scenarios are supported:

- Frame: used to deeply analyze the causes of janky frames of an app/atomic service.
- Launch: used to analyze the start time of an app/atomic service, the duration of each phase in the startup period, and the running status of core threads. It helps you identify startup bottlenecks.
- Snapshot: used to take ArkTS heap memory snapshots for multiple times and analyze the differences between a single memory snapshot or multiple memory snapshots. It can be used to locate ArkTS memory problems.
- Allocation: used to analyze the memory usage of an app/atomic service, collect memory data in depth, display memory trends of different categories, and provide call stack traces of memory instance allocation. It is suitable for in-depth analysis of memory problems.
- ArkUI: used to identify frame freezing and frame loss issues caused by page layout, component time consumption, and state variable update.
- ComMemory: used to locate the memory usage of UI components.
- Energy: used to analyze energy consumption exceptions of apps or atomic services.
- ArkWeb: used to locate web app loading and frame loss issues.
- Network: used to diagnose HTTP stack network information and analyze the time consumption of each phase in a network request.
- Concurrency: used to gain real-time visibility into how concurrent and parallel processes are executing and help optimize code.
- Time: used to analyze the function execution efficiency, capture the function call stack and the time consumed by each frame, and display the cross-language call stack from ArkTS to native code. It is used to analyze typical native API problems.
- CPU: used to collect CPU core data and display the CPU usage of the app/atomic service, scheduling information of each CPU core time slice, frequency and usage of each CPU core, CPU usage of each process, thread status, and trace information.
- FileSystem: used to locate I/O latency issues based on the read/write latency of logical and physical I/Os of the app and the entire device (all apps on the device).

#### Starting In-depth Capture

1. [Open DevEco Profiler](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-layout), select a scenario-based analysis template, and create a session.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/-ffR8Jv5RuSw2FmDEulMRA/en-us_image_0000002821742731.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=887137F161C2B958031DBA09643967591ED305DA914586CE61CC3C577CB087C4): Select a device from the device list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/7zQNm_8eTzK4A7oS497WMg/en-us_image_0000002792862824.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE80141F6810998EA7B44925DD1E5CF8A74F5A8249A9DE48294143BE51D5E94A): Select the app to be debugged from the process list. (The app can be a running app or an installed but not started app.) Since version 26.0.0, foreground apps are displayed at the top of the **Running Applications** list in the process list.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/aKxpnv9hSiS17M2AArtVRA/en-us_image_0000002821742737.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=276FDFCD587792ABDDB4FE5528433C46A8CC12D52D43BC183F2C038735591BAA): In the task creation area, select the desired task type and click **Create Session**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/XTuP9yWXTcS_i2zNc1kCJg/en-us_image_0000002821742739.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=78AFF4E92CCBEB458C5F43D9AA02A8EBFFA934805BCCF2CBF4691AEBC90DB942)
2. Configure and confirm the session environment. In the capture details panel (area ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/7mmyiW7qR6u6qBiNiiTgSA/en-us_image_0000002793022794.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D062F59206F6A39FB14D29760F58F9FA833152A749363378BBEEF405515F3165) in the figure), there are multiple icons on the toolbar. You can hover over an icon to view its tooltip and add capture options. You can also adjust the capture features by selecting options from the drop-down list box in each lane area. For details, see [Data Area](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-data).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/6A6ot3DUSXihtCAEX4M4pw/en-us_image_0000002792862840.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AB32675126711C3A995598F6EC4E572AAA3534BC188A59C639727F552615449)
3. Start capture to reproduce the performance degradation scenario.
  Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/FMvRtaMfSRqLc_Pw8EUpFw/en-us_image_0000002792862826.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1629F43CB50BF6A6B5C774E12431B827F5D8F6D4EF3336479FDEEC0CB938240) in the upper-left corner of the task window or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/Co6atjR_S2iSoCnCe0HDJQ/en-us_image_0000002821822737.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA513258CCF8771265872BEF63663DEF2CE2A1749D1C9874DE01C41D0F0F8B26) in the task list on the left to start capture. Operate the target app on the profiling device and execute required test actions, then wait for the task status to switch from **initializing** to **recording**. During capture, you cannot change the template. To use another template, stop the current capture and select that template to start a new round of capture.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/1qR2QyomQ-GzokGvy4c80w/en-us_image_0000002821822745.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=5654AE7DCD2438F7A686E8221F44262E04A1170D26CF07B955B2692CD2AAA24F)
4. Once you finish reproducing the performance degradation scenario, stop the capture.
  Click the stop button ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/uNuf2ODNS7C5Po2G46nxyw/en-us_image_0000002793022804.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A604E45227AD151BCDE8059C599498A1E4B7CC23257AE839441A68C3B35CB2CD) to trigger data parsing. The parsing completes when the lane task status switches from **analyzing** to **rendering**, and detailed profiling data appears in the right-side details pane. The parsing process may involve a large amount of data. Wait patiently for the parsing to complete.
  If lanes such as ArkTS Callstack, Callstack, All Heap & Anonymous VM, All Heap, All Anonymous VM, and ArkTS Allocation display **No Data** after the capture, hover over the triangular warning icon next to the lane name to view the cause.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/p2lrvaghQdahH34Ozdq0nw/en-us_image_0000002821822747.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F410F70E7245323FFCBBE4D257C052D7AEC95814770524EDEBC6AF1657912AB)
