---
title: "Analyzing App Stuttering Issues Using the Frame Template"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-frame-case
fileName: ide-frame-case
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Janky Frames Analysis"
updated: "2026-12-03 06:50:58"
---
# Analyzing App Stuttering Issues Using the Frame Template

This section describes how to identify janky frames in an app, and then analyze the app's runtime logic using call stacks and trace information to identify the root causes.

For details about the basic operations related to app stuttering analysis, see [Frame Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-frame).

#### Analysis Steps

To analyze app stuttering issues:

1. Check whether janky frames exist.
2. If janky frames exist, further pinpoint the issue based on call stacks and trace information.

#### Analyzing Frame Data

#### Determining Whether Janky Frames Exist

1. Select the Frame lane. The **Statistics** area in the lower part of the window displays the frame information in the selected time range by process. If **Jank Count** is greater than 0, janky frames exist.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/aM_7p_O0Tg-4rr3iAeLF2Q/en-us_image_0000002793023586.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C511882FF3A53976F88C2CFAA65B1FA63BD8627704D7086A69BDCF73E2F5A85F)
2. Find the process with janky frames in the **Statistics** tab, and click the jump button next to the process name to go to the **Frame List** tab.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/Zlp_jeM8RQOQ0TSUnoEmfQ/en-us_image_0000002793023588.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED96624CC3382D147B42EC9F1A0D16E236154555951CED902AB99B3170F7D450)
3. On the **Frame List** tab, sort the process's frames by **Jank Type** in ascending order. You can click any janky frame on this tab to jump directly to that frame, and the frame will be selected in the lane.
  - In the sub-lanes labeled RS Frame or App Frame, frames that are rendered normally are displayed in green; janky frames are displayed in red.
  - AppDeadlineMissed indicates app-side frame stuttering.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/2F-oyTdeTZSlI3R3RSxxUQ/en-us_image_0000002821743523.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFA6381C05FBDD1555212F506912C8D4AC2CFB208C2AB27A7450D050789CB020)
4. Click the janky frame. The **Details** pane in the lower part of the window displays key information about this frame. Click the jump button in front of the app process on the right to navigate to the app process trace.
  - Expected Duration: expected duration for rendering a frame. It is related to the frame rate. For example, if the frame rate is 120, and the corresponding Vsync period is 8.3 ms. That is, the frame rendering duration on the app or Render Service must be within 8.3 ms.
  - Actual Duration: actual duration for rendering a frame.
  As shown in the following figure, the expected frame rendering duration is 8 ms 330 μs, and the actual duration is 44 ms 54 μs, which far exceeds the expected duration. Thus, this frame is identified as a janky frame.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/ZAKbpGQ_SPm-r5bA30NJeQ/en-us_image_0000002821743535.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C8AF321AAEC99A150C3CAA25EC81C2A0EAC20A64E3C7FA9A7C8CC0C7B8AC9C4)
5. Select the time range of the abnormal frame and conduct further analysis to locate the root causes based on the ArkTS Callstack lane, Callstack lane, and trace information.

#### Analyzing Application Stuttering

1. Locate and select the abnormal frame to analyze. Check the ArkTS Callstack lane to analyze time-consuming functions on the ArkTS side. Prioritize the main thread call stack, that is, the ArkVM sub-lane where the thread ID matches the process ID. Here, you can view the execution duration of some methods on the ArkTS side.
2. Check the call stack in the figure below. Except for **(program)**, the execution time of all other entries in the call stack is within the expected frame rendering duration—8.3 ms (since the optimized device runs at 120 fps). Thus, the key focus for analyzing this janky frame is the execution time of **(program)**.
  **(program)** indicates that the program has entered a phase of pure native code execution. During this phase, no ArkTS code runs, nor are there any instances of ArkTS calling native code or native code calling ArkTS. As such, it is generally difficult to derive effective information from this phase, and you need to switch to the Callstack lane to view specific call stack details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/9H3ezfXLT2-ETjys4RHLqw/en-us_image_0000002821823541.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1D2A75F3FD5B59F6DC45C76975A74220C727CBE653DDAB6C422264A5A87BE6C)
3. Switch to the Callstack lane and check the main thread sub-lane (where the thread ID matches the process ID). Scroll to observe the function call stack with the largest proportion in the **%** column of the **Heaviest Stack** area below. In the **Category** column, bright colors represent the developer call stacks, while gray represents the system call stacks. It can be seen that the time spent in the figure below is mainly in system-side .so files, and the specific cause of the abnormality cannot be identified. Next, further analyze the app process trace information.
  You can also click **Call Trees** at the bottom to hide system call stacks, reducing interfering information.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/bgQo1UNVTFS9t6bQoMNDbw/en-us_image_0000002793023592.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BB8F3AE9FDC73D823E1776B9553CB82C63F27F8A259D24CDC6481317DFB4D25)
4. Switch to the Process lane and view the main thread (whose thread ID is the same as the process ID).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/WBNxqwJuQReC6PHPEWFwKw/en-us_image_0000002821823531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B790283BE143D02CA0DEF7ADE968E0112E8755B2864F0D334E82F5BA280C6E34)
5. The trace statistics list is available in the **Details** area at the bottom of the window. By expanding the most time-consuming trace layer by layer, you can pinpoint that the main time cost comes from three H:CreateImagePixelMap operations. Next, analyze the time consumption of the three **H:CreateImagePixelMap** operations.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/mN2rkxM8SUGS3Qc7I-eP4A/en-us_image_0000002792863624.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF7F0A82236225E836D183D129449B40FD37220A506BBB8FD2D89691E0006F07)
6. **H:CreateImagePixelMap** is related to image loading. By checking the service code, it can be seen that this is due to the synchronous loading of network images. You are advised to change the loading mode to asynchronous.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/5DXUJuHOSZ2Kd-eUyR3XjA/en-us_image_0000002793023598.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=36702352A6F293DDD0916FAA066E8821AC551112008D199B101D459720C1E90E)
  Generally, the image loading process is performed asynchronously to avoid blocking the main thread and to streamline UI interaction. Synchronous loading is not recommended when the image loading takes a long time.
