---
title: "Analyzing Native Memory"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-native-memory-analysis
fileName: bpta-native-memory-analysis
lang: en
section: "Best practices > Application Quality > Performance  > Performance Analysis > Analyzing Memory Usage Issues"
updated: "2026-11-23 13:53:04"
---
# Analyzing Native Memory

Native memory refers to the heap memory allocated using **malloc**, **new**, **realloc**, or **calloc** function in the code and the memory address space mapped through **mmap**. Native memory occupies a large proportion of the process memory and is prone to memory leakage. When analyzing native memory distribution and usage, you need some tools, tests, and analysis skills. The Allocation template of DevEco Studio Profiler can be used to record functions such as **malloc** and **free** in the basic library and capture native memory allocation and release records, including the size and stack data, to analyze the native memory usage.

#### Obtaining Logs

**Stack capturing of DevEco heap memory allocation and release**

The Allocation template of DevEco Studio Profiler helps users analyze the information about heap memory allocation and release, memory mapping, and call stack, including the released and unreleased memory. The procedure is as follows:

1. Open the IDE and choose Profiler.
2. Click Allocation.
3. Click Create Session to create a recording channel.
4. Set the filter option and choose Native Allocation.
5. Configure the stack capturing properties.
6. Click the record button and start tuning.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/HBSaOQJERBSF-ibZizCqRw/en-us_image_0000002823965493.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=88BC52F1E58051DDD4545D4019418CB40C239A300F78C8183CBBD03B464E4399)

1. Exercise caution when recording ArkTS Allocation at the same. If Native Allocation and ArkTS Allocation are recorded at the same time, performance issues may occur. You are advised to set the filter option in step 4 to filter ArkTS Allocation before recording Native Allocation.
2. [Applications not running the debug version](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#debug版本应用) cannot be recorded. Currently, only native stacks of applications running the debug version can be captured. If applications not running the debug version are captured, no stack information can be obtained.
3. Note the rocket icon next to the recording button. After the rocket icon is selected, the process will be restarted during tuning. If you need to record the native memory allocation of a process from the start, select the rocket icon before clicking the recording button.

**Stack capturing properties when the Allocation template of DevEco Studio Profiler is used**

This section describes the properties configured in step 5 of the previous section.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/K1gszJ3RRpyUemrywRuG7w/en-us_image_0000002795405508.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D278BDE873B046A9ACA12B9E48FDF41DADAFC93C21A40D03007DF35D9C130A7)

- Statistics Mode: Enabling this mode means that the same call stacks within 10 seconds will be accumulated. In this case, IDE displays only one stack, the number of occurrences, and total unreleased memory of the stack. Single call stacks are not recorded. When Statistics Mode is disabled, the occurrence time of each memory allocation stack is recorded in detail. You can enable Statistics Mode in scenarios requiring high performance.
- Sampling Interval (s): It is used only when Statistics Mode is enabled, indicating the sampling interval.
- Filter Size (Bytes): When it is enabled, memory allocation operations whose sizes are smaller than 1024 bytes are filtered and not recorded.
- Backtrace Mode: It indicates the backtrace mode. When FP is selected, the backtrace efficiency is high and the performance is good. When DWARF is enabled, stacks can be added or removed accurately in scenarios where FP cannot be selected, such as register reuse and compilation optimization.
- Record JS Stack: It determines whether to enable JS stack trace. Once it is enabled, you can capture the call chain of heap memory allocation from JS layer to Native layer.
- Backtrace Depth: It indicates backtrace depth. When Backtrace Mode is set to DWARF, this parameter indicates the total stack size. When Backtrace Mode is set to FP, this parameter indicates the native stack size.

#### Analysis

When analyzing the data in the Allocation template of DevEco Studio Profiler, you can select **All Heap** to analyze the heap memory data. **All Anonymous VM** column displays the allocated anonymous memory, which is usually the memory allocated and released through **mmap** and **munmap** functions. The memory allocation is automatically performed by the process, and developers can hardly control it.

**Memory allocation statistics**

After selecting **Statistics**, you can view the size of native memory allocated to the process during stack capturing. You can view the total memory allocated to the process in the **Total** column.

You can view the total memory that is allocated but not released by the process in the **Persistent** column. In addition, you can view the size clustering information of memory allocation and sort the information as required.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/RJ_GDBUmQhu908Hg7clNUg/en-us_image_0000002795565454.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=2554DDCE9D69100E734889840020709F10AEF9E70720B035113DFC07A039676D)

**Call stack information**

After selecting **Call Trees**, you can expand the stack to be analyzed. The stack is in the sequence of call chains from top to bottom. The bottom of the stack is usually the **operator new** function. The green part in the following figure is the ArkTS stack, which can be captured after **Record JS Stack** is enabled. You can choose to view the released or unreleased memory as required and search for the symbols to be filtered.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/thdvMbNgRWSw6YMH8TTrrA/en-us_image_0000002795565442.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCE977C9F94AD889D4CFC767495A9D5EDF6F715A724342C5E26F8D92FE8EDD73)

**Statistics mode information**

When **Statistics Mode** is selected, the captured information is simplified. The specific time of each call stack is not displayed. Instead, the information is displayed periodically in cluster mode. Therefore, the native memory allocation changes in a period are not displayed. You can view the total number of stack occurrences and the total size in the **Count** column, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/3FfLS1A2RymnEs0oPuf8Mg/en-us_image_0000002824005481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=216E1FAC197DBDADD102DEA25D5DAE23B944AD09A89FBC8ECED0820E4FE03EE9)

#### Analysis Procedure

After capturing a trace using the Allocation template, you can analyze the trace as follows:

1. Analyzing top threads with memory allocation: Select Created & Existing. In the Call Trees column, you can view the memory that is not released in different threads and analyze the threads with more memory leaks first. In the Allocation List column, you can search for thread names to further analyze the call stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/msctNHCPQZeVpDT-oIkdyQ/en-us_image_0000002824005487.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=18D27C9145DB2F8579E9A035658856162DCCB15A783E136161BCF5E3327DB0C2)
  When the ArkTS/JS code logic on the application triggers an NAPI call and the native layer is allocated with memory, the ArkTS/JS stack is transmitted to the Profiler and native stack for stitching, showing a complete call chain. Therefore, the Profiler can be used to analyze not only memory leakage issues, but also service logic and calling relationships.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/L_T8HkNoREKvqjH6DfWRgA/en-us_image_0000002795405514.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9ED79A72A5FDBE0A3571995B574DC5B4A9D984899E0027E951C990A68C902BB)
2. Analyzing top call stacks for memory allocation: When capturing stacks using non-statistical mode, you can sort the memory allocation size of all call stacks in the Allocations List column and focus on the stacks with a large amount of memory allocated. If some frames in the call stack contain only addresses but not symbols, you need to import .elf files with symbols and then parse the files again. The import button is next to the filter option.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/hJMqU5ddQaSyiVA9oqKGtA/en-us_image_0000002823965499.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=9086F5DF06FC8CFE1434A25F21AAA735A96A0965F62614636A58C73FFFAD3356)
3. Analyzing the specific call chain: After finding the call stack to be analyzed in Call Trees or Allocations List, find the call stacks to be analyzed. You can clearly see the specific call chain in Heaviest Stack on the right. The call chain displays the call logic from top to bottom.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/dQfwy1jaQ6mMWi1W0uq9QQ/en-us_image_0000002795565448.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC2C57CA79438CF8D87FC4FBDDD95186F51EEF68297F3EC1F1DEB02D0D01FEA1)

#### FAQs

Question: Why is it not unavailable to capture data of [applications not running the debug version](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#debug版本应用)?

Answer: Due to security restrictions, the Profiler does not support capturing data of applications not running the debug version.

Question: Why is the heap memory size captured by the Allocation template smaller than the native heap value in the **hidumper** command output?

Answer: The Allocation template collects stacks of the user mode memory allocated using **malloc**, **mmap**, and other heap memory allocation functions in the target process. The memory that is not released in time and thread cache are not counted, but are included in the native heap of smaps.

Question: Why is the data captured by selecting **FP** in the Allocation template abnormal on the devices not using the AArch64 architecture?

Answer: After **FP** is selected in the Allocation template, the tuning of devices not using the AArch64 architecture is not supported.
