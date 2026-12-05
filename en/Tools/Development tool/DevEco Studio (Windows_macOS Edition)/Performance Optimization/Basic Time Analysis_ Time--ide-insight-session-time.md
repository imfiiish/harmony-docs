---
title: "Basic Time Analysis: Time"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-time
fileName: ide-insight-session-time
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization"
updated: "2026-12-03 06:50:26"
---
# Basic Time Analysis: Time

#### Function Description

During app/atomic service development, if performance issues such as janky frames and slow loading occur, check the execution time of functions. Time analysis tasks provided by DevEco Profiler can display call stacks based on CPU and process duration analysis within hotspot areas and supports redirection to the code line.

The Time template supports the following lanes: User Trace, ArkTS Callstack, Callstack, and Energy. This section describes the User Trace, ArkTS Callstack, and Callstack lanes. For details about the Energy lane, see [Energy Consumption Diagnosis: Energy](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-energy).

#### Function Execution Time Analysis and Optimization

After device connection is complete, perform the following steps to carry out time analysis:

1. Build the app with symbol information. In the [module-level build-profile.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-build-profile), add the **strip** field and set it to **false**. (This setting ensures that the symbol table and debugging information in the .so file of the module are preserved. Without the symbol table and debugging information, function names may be missing in the captured data, and the ArkTS Callstack lane may fail to be associated with the native call stack.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/xQnS-mJcQ8C31DrfDJ-Thg/en-us_image_0000002792863940.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=38C9BE0EE748D54C091DF39A06D244DFC43A4690CACFBDAD0FCF59D5F8CECCBD)
2. Create a time analysis task, and capture related data. For details, see [In-depth Capture for Problem Locating](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording). For the time analysis task, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/oghY76ezQb25FuMnGIx6Yw/en-us_image_0000002792863946.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE1D0E8D38B3647EC80747E493FD79A49A5EE40DF676938153C297B300961F1A) to specify the lane to capture.
  - User Trace: custom trace lane, which displays the running status of trace tasks that you have customized using the hiTraceMeter interface in the current period based on the timeline.
  - ArkTS Callstack: lane for ARK Runtime function calls, which displays the CPU usage, VM execution status, current call stack name, and call type based on the timeline. Due to privacy and security policies, this lane is not available for apps that have been released on AppGallery.
    In terms of programming language, call stacks are classified into ArkTS, Node-API, and native. In terms of ownership, call stacks are classified into developer code and system code. DevEco Profiler provides the following call stack types:
    - ArkTS: The app is running the ArkTS code.
    - Node-API: The app is running the Node-API code.
    - Native: The app is running the native code.
      For each type, the bright color indicates that the code belongs to the developer, and the gray color indicates that the code belongs to the system.
  - Callstack: lane for ArkTS and native hybrid calls, which displays the CPU usage of each thread and the hybrid call stack in the current period based on the timeline. The native call stacks are further classified into developer native code and system ArkTS or native code. Due to privacy and security policies, this lane is not available for apps released on AppGallery with profileable set to false in the app.json5 file.
    The Callstack lane collects data based on the sampling mode. The default sampling interval is 500 microseconds. For functions with an execution time of less than 500 microseconds, the timing data in the Details area may exhibit measurement inaccuracies. To obtain more reliable data, trigger the function multiple times during profiling. If it consistently accounts for a significant portion of the total execution time (high time percentage), it can be identified as a hot spot function.
  - You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/Tf9fch5UQqucnNOwvuW17w/en-us_image_0000002793023894.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E3A4A01E0745DA7E0C62E8DACF64452D5E6BE6690A18797DEA92B842C6B522A) next to a lane name to pin it on top.
  - To build .so libraries for the release version, the default optimization level is -O2. The compiler performs optimizations such as function inlining, register allocation, and instruction reordering, which may result in missing function call stacks, optimized-out local variables, and a runtime execution order inconsistent with the source code, leading to incomplete captured data. You can set the optimization level to -O0 in CMakeLists.txt to capture complete data.
3. On the ArkTS Callstack lane and its sub-lanes, hold down the left mouse button and drag to select a time range. The **Details** panel displays the execution time distribution of the function stack within the selected range. The **Heaviest Stack** area displays the complete call stack with the longest duration of the selected node on the **Details** panel. The function stack duration distribution can be displayed in three modes: call tree (default), flame chart, and ice cone chart.
  1. Call tree (default): This mode provides a hierarchical view of function calls with detailed metrics. Weight indicates the total execution time of the current function (including the time spent in subfunctions). Self indicates the execution time of the function itself (excluding the time spent in subfunctions). Average Duration indicates the average execution time of the function itself per call. Category indicates the type of the function call.
  2. Flame chart: This mode can be enabled via the Flame Chart switch at the bottom of the page, which displays the function call stack as a flame chart. The horizontal axis indicates function execution time, and the vertical axis indicates call stack depth.
    - The bar blocks of the flame chart support search. Bar blocks that do not match the search criteria are dimmed.
    - You can hold Ctrl and scroll the mouse wheel, or click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/9t-PIvFIS5W9Y6Ka-LyW5A/en-us_image_0000002821823843.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=190043088E82D223A59B3746A46A231E0FDB7F167787BA5AA23ED452A1625C54) or ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/GGUPCQjTQo-A_0iMQgavAA/en-us_image_0000002792863932.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD6BADA5B8C7F8BE43CE01CADA8F8330E47E432193FFD311C783BC246BA39A25) in the upper-right corner of the area to zoom the timeline of the flame chart. Clicking ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/rVuJdWHnS6aJjfdTiL4xjQ/en-us_image_0000002793023904.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE47D8B283FE5B02F360D21851C68BD01EBD51B7744A94506E3F84573672EFDA) restores the timeline to the initial scale.
    - You can hold Shift and scroll the mouse wheel to adjust the visible area horizontally, and scroll the mouse wheel alone to adjust the visible area vertically.
    - You can select a node and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/351UFjwoQYqRqNjEVgT4Cg/en-us_image_0000002792863944.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0098D24FAE206DD6C83F70F85F37EC474254986A24A8B03E4AAC1B47E126B26) in the upper-right corner to add a breadcrumb. Once the breadcrumb is added, the selected node becomes the new root node with its time consumption ratio set to 100%, and the time consumption ratios of its child nodes are recalculated relative to this new root node.
    - You can hold Alt and left-click a node in the frame chart to move the node to the left bottom and zoom in to 100%. The subordinate nodes on the node are zoomed in accordingly.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/uFF66_FHSpSAD2hvV5PwgQ/en-us_image_0000002821743839.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=045A94540BB3DAF0BBC3D24EF24F40ED6764B9425777142B305212C0AA481077)
  3. Ice cone chart: This mode displays the function call stack as an ice cone chart within the lane chart area and can be enabled via the Unfold CallStack button on the ArkTS Callstack or Callstack sub-lane. The order of call entries matches the actual execution chronological order.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/Ryar2MKcTb2AcPLehUwTJw/en-us_image_0000002793023896.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=20D29A2E2DB5B405CD4A9B799A7829F98435242E03D81339F10F8BEC13E4F5DF)
4. On the Callstack lane, hold down the left mouse button and drag the mouse to select a time range.
  - The Summary tab displays the maximum, minimum, and average CPU usage of all native threads within the selected time range.
  - The Callstack tab displays the function hotspots of all native threads within the selected time range.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/4aLiRGosTnSxh7uaxIsiMw/en-us_image_0000002821743843.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDAEAC81CC25026ADC1750B83EC1A14F8654A9394B9943929362D3B8B244EDDC)
  - Hover over a node to display the option to set it as the root node. Click this option to add a breadcrumb. Once the breadcrumb is added, the selected node becomes the new root node with its time consumption ratio set to 100%, and the time consumption ratios of its child nodes are recalculated relative to this new root node.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/z86wzRTvSEOM7SwiE8_ttw/en-us_image_0000002821823851.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=436B60EC6C569783966A39E3C6F0E28E716866D04593AB9C9A8DA6CE1A285C9D)
5. On the Callstack sub-lane, hold down the left mouse button and drag the mouse to select a time period.
  - The Top Down tab displays the execution time distribution of the function stack in the selected time range. The Heaviest Stack area displays the complete call stack with the longest duration of the selected node on the Details panel.
  - The Bottom UP tab displays the function list. Expanding any function node allows you to view its callers and the execution time of each caller.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/rLO-rulWQ52T8ubiDMvasQ/en-us_image_0000002821823853.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7A538EC381A01FF9206C0F3007A804885E6C07241FA00C33A870998C59EB864)
6. (Optional) In the **Details** panel, double-click the target node (for example, a time-consuming node) to quickly jump to the corresponding source code. This frees you from locating the code by path.
  - Currently, DevEco Profiler does not support redirection to the native code on the user side for a release app.
  - Statically linked system libraries do not support source code redirection. For example, libunwind.a is integrated through static linking, which means that while its symbols may appear in the call stack as if they were defined by the user, navigating to the source code is not available.

#### Hotspot Analysis of Multi-Instance Functions

During app development, you may use the Worker thread or TaskPool to process time-consuming operations. Like the main thread, these threads may encounter performance problems and require profiling. The main thread, along with every Work thread or TaskPool worker thread, corresponds to an Ark instance. By connecting to these Ark instances, you can enable performance sampling and obtain more comprehensive sampling information.

- In the ArkTS Callstack parent lane, you can view the CPU usage of the selected process. After you drag to select a time range, the function call stack information of all Ark instances captured within this range is displayed.
- After you drag to select a time range in the ArkTS Callstack sub-lane, the function call stack information of the corresponding Ark instance captured within this range is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/hKPI1tAgR0SuddBHC3Igog/en-us_image_0000002793023898.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC3082C7C90EA6DD43C0F34DD786357E5E45C8C643AE66D0C3F9BDF1D5EE68C3)

#### Offline Symbol Parsing

DevEco Profiler offers offline symbol parsing, which parses the symbol addresses in a .so library into specific function names to make function locating easier.

For the sampled data with the .so library path and offset address, as shown in the figure below, import the so. library that carries symbols for parsing to supplement the missing symbols in the release .so library (including the system .so libraries, user-compiled .so libraries, and third-party libraries).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/Tn24bn_KQxuA9KiITQOesA/en-us_image_0000002793023890.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=2433EDE22E4B049BC6789B9D25574247A88602F8167449D71C2DCC6DC4D66582)

You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/NTgMh0BLQ-60Ql0cSTNmfA/en-us_image_0000002821743841.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE0A553C8A8BD6E9CE362BF0BE0F8077ED9501DF331CC758EABE825C93AE2B84) on the toolbar to import a .so library that contains debugging information.

- For offline import of .so libraries with symbol table information, their optimization levels (such as -O1, -O2, and -O3) must strictly match those of release-version .so libraries. You can view or configure the optimization level in the CMakeLists.txt file.
- To prevent start address mismatches from affecting the resolution accuracy, ensure that the offline-imported .so library with symbol table information uses the same compilation options as the release-version .so library.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/l_YWYpztTY2g-xwZJvnprA/en-us_image_0000002821823847.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F8E2651732914D23D94D9D0C21BC6C56EE9D89F2041255B4C7CFC99E4F283F1)

#### User Trace Query

The time analysis task based on sampling analysis is better than asynchronous scheduling in analyzing synchronization performance issues. To analyze issues such as asynchronous scheduling delays, you can add custom trace points in ArkTS code. When an app or atomic service triggers these trace points during time analysis, DevEco Profiler parses the trace data and presents it as task blocks in the User Trace lane.

You can also click **options** in the User Trace lane to open the drop-down list, and select **Task Name** or **Thread ID** to set the sub-lane display dimension.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/pOWJk9wXQqOiCAunYuLgjQ/en-us_image_0000002821823845.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D4B0F0F0DDB48F2310A096908E26B3B9D143E1D1A07503DE823F9F51CB7EDB4)

Expand the User Trace lane, then hold down the left mouse button on a sub-lane and drag to select a time range for analysis. The trace information for the selected range is retrieved.

- The Statistics tab displays the trace task statistics of the current lane within the selected time range, including the task name, number of times that the task is executed, average duration, maximum duration, and minimum duration. Based on the statistics, you can intuitively understand the execution frequency and duration deviation of trace tasks, facilitating issue location.
- The User Trace tab lists all the tasks within the selected time range, including the task ID, name, start time, end time, and duration.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/BCA-L_KOSFevteu3SuF1qw/en-us_image_0000002821743847.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE9C2B4DE9791667F04A4296E572211185E3C697250FBE775B3B6AD3F2F96C5C)

Click any task block in a User Trace sub-lane. The **Details** panel displays detailed information about the task block.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/F4jKi_pKQBOCdVcUXkEYgA/en-us_image_0000002792863942.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=A04218E070F2C6E04183397B5537DEAF38C0E53E17A9F1B48AED1F27466B391D)
