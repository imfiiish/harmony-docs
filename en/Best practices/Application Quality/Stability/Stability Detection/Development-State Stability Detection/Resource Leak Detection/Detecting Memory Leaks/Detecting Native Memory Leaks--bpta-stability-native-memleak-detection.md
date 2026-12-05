---
title: "Detecting Native Memory Leaks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-native-memleak-detection
fileName: bpta-stability-native-memleak-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Resource Leak Detection > Detecting Memory Leaks"
updated: "2026-11-23 13:54:09"
---
# Detecting Native Memory Leaks

#### Detecting Native Memory Leaks Using Allocation

During application development, memory issues may occur due to incorrect API usage, delayed variable release, and frequent memory allocation and release.

DevEco Profiler provides Allocation for basic memory analysis. With Allocation, you can analyze the memory allocation and usage of your application/atomic service at runtime, identify and locate issues such as memory leak, jitter, and overflow, and optimize the memory usage.

After device connection is complete, perform the following steps to carry out memory analysis:

1. Add the strip field to the module-level build-profile.json5 file and set it to false. (false indicates that debugging and symbol information is attached. You are advised to set it to true for the version to be released.) This action is necessary for the collection of function stack symbols. Without it, you may not be able to collect function names.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/hn0tYKORQ6m5wog-0wl9SA/en-us_image_0000002824005309.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=375A61E9AC3CE927BF377BF3EB06DD71E346120362ECCE8249772811178043C5)
2. Create an Allocation analysis task, and capture related data. For details, see In-depth Capture for Problem Locating. Alternatively, click Open File in the session area and import historical data.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/nIngWtsARE-Pye4k8HDPUQ/en-us_image_0000002795565254.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA2CF9C874C3A6D10E913A87E0E8ED517BF3B3654FF1BB98F7E8A99A80906FBB)
  - In the task analysis window, you can zoom the timeline in or out by holding Ctrl and scrolling the mouse wheel, and pan it left or right by holding Shift and scrolling the mouse wheel. Alternatively, you can zoom the timeline in or out by pressing W or S, and pan it left or right by pressing A or D.
  - You can hover the pointer over any position in the lane and press M to add a single-point marker.
  - You can rectangle select a time period and press Shift+M to add a time period marker.
  - In the task analysis window, you can press Ctrl+, to select a single-point marker forward, and press Ctrl+. to select a single-point marker backward.
  - In the task analysis window, you can press Ctrl+[ to select a time period marker forward, and press Ctrl+] to select a time period marker backward.
  - Allocation analysis supports offline symbol parsing. For details, see Offline Symbol Parsing.
  Before starting capture in the allocation analysis task, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/sVWwtjG5QYuG2AaikwlsJA/en-us_image_0000002823965315.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E977A378713C7832E24CC4A14B4A23ED03E8972FC37415FB05A9269B65428C1) to specify the lane to capture.
  - Memory: displays the physical memory usage of the current process. The following memory types are provided:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/_Vk7lKFdSrGpYTg5Miev6w/en-us_image_0000002823965311.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=61E3803FD1B836B320E0AE02FE43A685C78EBC503463D93248DBB6EBCA08A036) PSS: sum of the memory exclusively occupied by a process and the proportionally allocated memory occupied by shared libraries.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/D6Cw6OPgQl6YS0Ij12iusA/en-us_image_0000002795565250.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EDECA9F5ED687F5BEC37C0CBF215DA5159B6CAD13AE4BC596991F1EC3DE0DE7) RSS: sum of the memory exclusively occupied by a process and the memory occupied by related shared libraries.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/d2lt4xLqQbOtB_JRCEVEvw/en-us_image_0000002795405314.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD34C3629F9B8536616DE814A00339B0D0BCC948DC73A89CEBFF1B050F0A6428) USS: memory exclusively occupied by a process.
  By default, only PSS statistics are displayed. To view USS or RSS statistics, select the related data type in the upper-right corner of the Memory lane.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/rYW0UOrMRFy62HhcAc8JFw/en-us_image_0000002823965317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=85B785A9704BBED36CD5DC3CC5F6419F41E511A2A19387BA984CAAC703824456) Expand the Memory lane. The sub-lane displays the memory information of each dimension based on the memory type. The dimensions include ArkTS Heap, Native Heap, GL, Graph, Guard, AnonPage Other, FilePage Other, Dev, Stack, .hap, .so, and .ttf. By default, five sub-lanes are displayed. To display other sub-lanes, click **options** in the main lane and select them.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/AEoGeYYtSfOdVn1hsmd_NQ/en-us_image_0000002824005301.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=54AB260E18E4308644EDF780C908190006B942EE943CE4BFB07BBE65C67A0077)
  - ArkTS Heap: memory usage of the ArkTS heap.
  - Native Heap: heap memory allocated using new/malloc and used by the native layer (mainly C/C++ code of the .so libraries on which the app depends).
  - GL: texture memory used by the app; RS: texture memory plus graphics rendering memory.
  - Graph: DMA memory usage of the process, including DMA buffers directly allocated through APIs and those allocated through allocator_host, counted according to deduplication rules.
  - Guard: memory occupied by the protection section.
  - AnonPage Other: memory occupied by other anonymous pages (not starting with heap, anon:native_heap, or anon:ArkTS heap).
  - FilePage Other: memory occupied by pages that are not mapped to the .so, .db, or .ttf files, for example, ashmem memory.
  - Dev: memory occupied by the files that are named with the /dev prefix and loaded by processes.
  - Stack: stack memory.
  - .hap: memory occupied by the .hap files loaded by processes.
  - .so: memory occupied by the .so dynamic libraries loaded by processes.
  - .ttf: memory occupied by the .ttf font files loaded by processes.
  - ArkTS Allocation: displays memory allocation information of ARK VMs. The lane is not displayed by default. To record the lane data, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/IMjCbbAqQdKZArPt7yQphw/en-us_image_0000002823965303.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=100046AC7E3A0034056EE47F21E42C5C794F90AD1970300D27E858D0286C4934) in the upper-left corner and select ArkTS Allocation. Due to privacy and security policies, this lane is not available for apps that have been released on AppGallery.
  To prevent stuttering or freezing caused by high performance overhead, the ArkTS Allocation and Native Allocation lanes must be recorded separately in this version.
  - Native Allocation: displays native memory allocation information, including static statistics, allocated stacks, and native memory consumed by function stacks at each layer. Due to privacy and security policies, this lane is not available for apps that have been released on AppGallery.
  Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/S-4vHmEXQQ6npV_wey4p2A/en-us_image_0000002824005285.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5CB47864408641F8CFF2788C0627C70EE5B7B007FC2EE2E019851FB208E16FF) in the toolbar to configure various settings related to memory allocation tracking. By default, the statistics mode is used. The statistics interval is only applicable in statistics mode; it can be set to any value in the 1s to 3600s range, with the default value being 10s. The default minimum trace memory is 1024 bytes. In FP mode, you need to set the JS backtrace depth (value range: 0 to 128; default value: 10) and native backtrace depth (default value: 10). In DWARF mode, you only need to set the backtrace depth. Once configured, memory allocations smaller than the set threshold will be ignored during capture, and the backtrace depth will be limited to the configured value.
  - The smaller the minimum trace memory and the larger the backtrace depth, the greater the impact on the app analysis, which may even cause frame freezing of DevEco Profiler. Therefore, set them based on your project requirements.
  - Statistics mode is designed for scenarios where individual memory allocations are not of primary interest, and its focus is on monitoring the app's memory usage changes over an extended period. It merges and aggregates data within a specified sampling interval to reduce the amount of data processed, thereby increasing recording efficiency and duration. The configured Sampling Interval is an approximate value, meaning that statistics will be aggregated as close as possible to this interval with a deviation of no more than one second, which does not affect the accuracy of memory allocation statistics.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/AhfC7l-TTGeZscbLsBiCQA/en-us_image_0000002795405328.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3ED0D64D3AF3705C206037D4C74CA38EF015E0FBB66B788A71A969FC62674AC)
  - During capture, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/R55irGR4SIWjFH8-C9QNCQ/en-us_image_0000002824005291.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E3EE58EC4CE11B866EF05CB4D43191029DF760876DB9C0C4F87E802AB86ED38) in the upper-left corner of the analysis task window to start memory reclamation.
  - When the garbage collector determines that a block of memory allocated by a program or process of the ARK VM tuning target is no longer reachable, it automatically reclaims that memory. This reduces the risk of program errors and unnecessary memory consumption.
3. Hold down the left mouse button on a lane and drag the mouse to rectangle select a time period.
  The **Details** panel displays the memory analysis statistics of the specified type within the period.
  For the Memory lane:
  - The Details panel of the main lane displays the sum of the PSS of the app memory at each sampling point and the sum of the memory usage of each memory paging state in the selected period.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/tOUJ3xfcTRCanXYohV_-uw/en-us_image_0000002795565260.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=E611352A80B0D151FA30EA65F8E57A83627F2246B285495084C3AFC3884EDA06)
  - The Details panel of a sub-lane displays the sum of the PSS of the lane-specific memory at each sampling point and the actual usage of each memory paging state in the selected period.
  The **Graph** field represents the memory size used by the process under the **/proc/process_dmabuf_info** node.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/8UIS-70SSXyynZnUmF6ang/en-us_image_0000002795405326.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=87BFF8978B5E344A20A04F07E3D0BC108CD5FCDCDD7EC5E14126DA07DDBEF252)
  For the ArkTS Allocation lane, the total ArkTS memory used by the selected process is displayed. After you rectangle select the lane, the object allocation information of all ARK instances captured in the period is displayed. After you rectangle select a sub-lane, the memory usage of the running object in the period is displayed, including the level, memory size of the object, and memory size associated with the object.
  - Objects marked with ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/QsSl1JgWTGqHJgDM4LhDQQ/en-us_image_0000002795565268.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=C62CD8E466A7A216EE0AC7FA12A1F00085B337850ED306206FEE938CD2DF2795) on the Details panel can be accessed through windows. The released memory in the period is dimmed on the bar, and the unreleased memory remains green.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/HfNbypJkR7m_-F4WK7t-Cg/en-us_image_0000002824005289.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2590C56B8B00884A179F64DEF09047E8775A47060DBFAFE6CB55D98B17FB061) For the Native Allocation lane, after a sub-lane is rectangle selected, the specific memory allocation information is displayed, including static statistics and allocation stacks.
  - The Statistics tab displays the static allocation information in the selected period, including the allocation mode (Malloc or Mmap), total allocated memory size, total allocation times, size of unreleased memory, number of unreleased allocations, size of released memory, and number of released allocations.
    You can click the redirection button on an object to go to the detailed usage/allocation information about the object. Currently, redirection is not supported in statistics mode.
  - The Call Trees tab displays the memory allocation stack information of the thread, including the function address or symbol, allocated size, proportion, and function stack frame type. Click a stack frame. The More area displays the call stack with the largest memory related to the stack frame.
  - The Allocations List tab displays detailed information about memory allocation, including the start address of the memory block, timestamp, status, size, invoked library, functions of the invoked library, and event type (corresponding to the allocation mode on the Statistics tab).
  **Allocations List** is not available in statistics mode.
  You can select any object, and all libraries and callers related to the object are displayed on the right.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/cyiLMzoNS1CQ87hQPcODAQ/en-us_image_0000002823965307.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C21F739ED70CF7ACE06F79F282D03E66532EAD53B5A65B8F3BA0B9C14341E68)
4. (Optional) Based on the analysis result, double-click the call stack that may be defective to go to the related code, and modify the code accordingly.
  Currently, DevEco Profiler supports redirection to the native code on the user side only for applications running the debug version.

#### Filtering Analysis Data

Multiple data filtering methods are provided during allocation task analysis, helping you narrow down the analysis scope and accurately locate performance issues.

#### Filtering by Memory Status

During allocation task analysis, you can filter the memory status information of the Native Allocation lane.

In the drop-down list box in the lower-left corner of the details panel of the Native Allocation lane, you can select the memory status to be filtered.

- All Allocations: The details panel displays all the memory allocation information in the selected period.
- Created & Existing: The details panel displays the memory that is allocated but not released in the selected period.
- Created & Released: The details panel displays the memory that has been released in the selected period.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/leosydqFSxq5p_GkwGuVxA/en-us_image_0000002795405324.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=00DA3E714604108DE661EDB29266C9F2F0380A494AA80E261F216523C4512EBE)

#### Filtering by Statistical Dimension

On the **Statistics** tab of the Native Allocation lane, you can click **Native Size** to select a statistical dimension.

- Native Size: The details are displayed based on the native memory of the object.
- Native Library: The details are displayed based on the .so library of the object.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/6AvQSCFqQGCbo0Fnf4vE1A/en-us_image_0000002823965309.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=66AC42B0E64CD0384871CEC21C688DC6030CC7D4EDCF42C4C68C4AB689E3544B)

#### Filtering by .so Library

On the **Allocations List** tab of the Native Allocation lane, you can click **Click to choose** and select a .so library to filter data related to that library.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/XGB0yASUTQKY8wQn96561g/en-us_image_0000002795405332.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3033A04B1BDC25097E155960FDC9DD7FA865F2E4CEFE33E53916505A34BFA79)

#### Filtering by Search

On any tab of the Native Allocation lane, enter the item to search to locate the related content. You can press **<** or **>** in the search box to view the details of the search result.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/YagBJ-C5T3WgsiRDtSWeWQ/en-us_image_0000002795565274.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=6451ECDD1F9ADD122F64194B0E22561B2F4970801C214330BCCBF7C0BC3FEF06)

#### Filtering by Stack

On the **Call Trees** tab of the Native Allocation lane, you can click **Call Trees** and **Constraints** at the bottom to filter stacks used for memory allocation.

The **Call Trees** selection box provides the following filter criteria:

- Separate by Allocated Size: separates the stacks based on the allocated memory size when the stacks are the same.
- Hide System Libraries: hides system stacks in memory allocation stacks.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/BPD27GNGQoG4nTvmGUIsOg/en-us_image_0000002824005295.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=F670BB963520C79129402B28AF96E3E2D272CF1F3AAC9B7DEA93BE3F458DA1F2)

The **Constraints** selection box provides the following filter criteria:

- Count: filters the stack information based on the specified number of memory requests.
- Bytes: filters the stack information based on the specified memory size requested.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/KmFGUVdTQv-HFYe0DbMKpQ/en-us_image_0000002795565256.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=26A130F8C0DA73ECDF6F254AAD4D3484849DAD5CD7B263F1839BF5BDF4013498)

In the **More** area on the **Call Trees** tab, you can click the hide button next to **Heaviest Stack** to determine whether to display the system stack in the maximum memory allocation stack in the **More** area.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/92tB9n5BRH6CCyfbrN83nw/en-us_image_0000002824005307.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4F37D3D67650EFFBB9E8303F631C574F8BEC15B6620F058B1E3FAE33CA245E2)

On the **Call Trees** tab, you can click **Flame Chart** at the bottom to switch to the flame chart view.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/VbbXXOeOS3uY6MdAAM7lAA/en-us_image_0000002795565276.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=20F545A67B0645B277C09E6147C8BA4BE9CBE3257D10E0AE2DEBDB553A93B44C)

#### Analyzing the Startup Memory

The memory usage of applications/atomic services during startup is a concern for profiling. To optimize the memory usage during the startup, you can use the allocation analysis task.

The way DevEco Profiler handles an analysis task depends on whether the application is already running:

- If you select an application that is not started yet, DevEco Profiler automatically starts the application to capture data when the task starts. After the capture is complete, the task enters the parsing phase.
- If the application is running, DevEco Profiler stops it first when the analysis task starts, and then starts it again to capture data. Once data capture is complete, the task enters the parsing phase.

To start an allocation analysis task, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/z-4_Q0rsT9CjK3SoiUJ5DA/en-us_image_0000002795405320.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E86F9F63749EA55F88BE089EF0EB6D9F29DCDD392B16B5EA0FB0A5D26FF27A1) next to the task in the task list.

After the analysis is complete, the data types displayed and processing methods used are consistent, regardless of the application's initial state (running or not).
