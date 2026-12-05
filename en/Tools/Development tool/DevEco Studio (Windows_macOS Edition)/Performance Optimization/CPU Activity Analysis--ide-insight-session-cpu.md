---
title: "CPU Activity Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-cpu
fileName: ide-insight-session-cpu
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization"
updated: "2026-12-03 06:50:26"
---
# CPU Activity Analysis

#### Function Description

You can use CPU analysis tasks to monitor the real-time CPU usage and thread status while your app/atomic service is running. In this way, you can learn about the CPU resource consumption over a specified period and examine critical system trace points (including those of the graphics system and application service framework) to perform more targeted optimization.

The CPU template supports the following lanes: Energy, CPU Core, and Process. This section describes the CPU Core and Process lanes. For details about the Energy lane, see [Energy Consumption Diagnosis: Energy](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-energy).

Before analysis, create a CPU analysis task and capture related data. For details, see [In-depth Capture for Problem Locating](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording). Alternatively, click **Open File** in the [session area](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-session) and import historical data.

#### Checking CPU Usage

1. The CPU Core lane displays the CPU usage of the selected app or atomic service being profiled. Click **options** on the right side of the lane to open the drop-down list, and select the display content.
  - Slice and Frequency: Each sub-lane consists of the time slice and frequency. The time slice displays the processes and threads that occupy the CPU core.
  - Usage and Frequency: Each sub-lane consists of the CPU core usage and frequency.
  Drag to select the main lane to collect statistics on the CPU usage in the selected period. You can query process-level statistics, thread-level status statistics, thread status statistics, and status classification statistics for multiple time slices, as well as statistical data across all time slices.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/1sq9I9dhREONMgIZv6OBbw/en-us_image_0000002793023284.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7454C9668C84F33EA696C99697BF3C002B5EC639F7C5748AE2755ECE75EDAB3A)
2. Expand the main lane. The sub-lane displays the scheduling information, frequency, and usage of each CPU core.
  When you hover over a time slice, the time slices of different processes are dimmed, helping you determine the association between time slices.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/wMk_e3P5SaGDPSg6GmWeGA/en-us_image_0000002793023286.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8786265C591B3A75C1219AAC27469EB8D4215F11BD32478814C12D7215D553AD)
3. Specify a time slice and view the statistics.
  - Click a time slice to query the basic running information and scheduling delay in this time slice.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/z2XUPpQBSLeNeiLTJRXRNw/en-us_image_0000002793023292.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=D69C54D537227DF8DCF0310CBA260CE42A9C9BCD748BE181A09D8B6B3926FB2C)
  - Drag to select multiple time slices to view process statistics in these time slices and data statistics in all time slices.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/kmQZExQKQMuBiYsDHlwifQ/en-us_image_0000002792863332.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DA0E54FDD41C3FFEEE239A4E1DC8303880913725AE2E3BF1D864307F9185731)
  - When View Integrated Scheduling Chain is enabled, you can click a node in the CPU time slice lane to view the complete scheduling chain of a CPU running thread.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/k0gNPpJfT0myF9Nf0q2CwA/en-us_image_0000002821743237.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=42579D0F40F8FC93BCB5BDE127B4E25017F10BC89A50B8125AD0B744ECFF40BB)

#### Querying Process Details

You can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/HPaxN3iJTnC_0_jqAxvbMQ/en-us_image_0000002821743241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F3F0299E766DBAC757CA0FED2669B12E2EE7AAE5386B871CD4C0681D9ED2898) on the toolbar to set whether to use the lite mode. In lite mode, trace data collection is significantly reduced, focusing only on the current process, the launcher process, and the render_service process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/cetbQS2ARmGKd1oAsAnL0w/en-us_image_0000002792863322.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=294BBBEF6CE209C417A7EEE0318F78E735E12B7862465EB673DEADCDB23600EE)

The process lane displays the usage of each CPU core by the process. Expand the process lane to display the thread list and thread running status of the process.

- Click a time slice in the running status. The running details of the thread in the time slice are displayed, including the start time, duration, running status, frequency, thread priority, process to which the thread belongs, thread to which the thread belongs, previous thread's runtime status, next thread's runtime status, and the waking thread. You can navigate to the previous or next thread's runtime status and jump to the state where the thread was awakened.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/b7_jIGsFSkmdRxeeYM2Wsw/en-us_image_0000002821823241.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=12253AF2EF735DAFB4D975D39751B93F9CAF8E32E0A7167E41DF16183E4B842A)
- Drag to select multiple time slices in the Thread lane to view statistics of threads in different running states within the selected period, including the total duration, maximum duration, minimum duration, average duration, number of threads in the current state, and statistics for medium-load and heavy-load entries.
  The medium-load and heavy-load data is aggregated every 100 ms. A running duration between 24 ms and 48 ms (inclusive) is recorded as medium load, while a running duration greater than 48 ms is recorded as high load.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/-ZjtJtz5TJKfmd74DX7kDQ/en-us_image_0000002821823233.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7A9B012E522EFA2707B30F3A471E8176E0CE30EF7B7E8E1E981F83DFA697268)
- Drag to select the main lane to view statistical information about the parallelism of the threads under this process within the selected time period. The parallelism data is aggregated every 100 ms. You can inspect the total number of threads running within that 100 ms interval, the total time each thread is in parallel, and the degree of parallelism. Click a row to view the corresponding thread ID and the time period during which the thread runs.
  The value range of **Parallelism** is [1, number of CPU cores]. A smaller value indicates a lower degree of parallelism.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/p1zHjmPyRcmr1ErA_lcMpA/en-us_image_0000002793023288.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=73F8B813CBC193DDB9EECBB7F9FE7470129E7DCE9DE697638F761ABABB16FEAE)

#### Viewing Trace Details

If a trace task exists, you can view the overlay of the trace task triggered by the current thread in the corresponding thread lane. Select a trace.

- Click a trace in the lane to view its details, including the name, process, thread, start time, duration, and depth.
  - If you have customized traces for a thread, you can also view the user trace information.
  - You can identify the trace type based on the thread name. The thread name corresponding to a system trace is in the format of thread name + thread number, and the thread name corresponding to a user trace is in the format of trace task name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/2ihfpfYlRcapl1OIOzsuKw/en-us_image_0000002821823231.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E47596D2906CD1E5257F17D32962E822F45882042199ACE61C77408A9B284F2)
- Drag to select multiple traces to view the trace statistics list, including the trace names, total duration of this type of trace, average duration of a single trace, and number of times that this type of trace is triggered within the period.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/fJ7nYfbHSuyCpxWGRN5AaQ/en-us_image_0000002821743245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=56FB167370D3E232654F06C7462C4107A651D064A02B49EA48699BA9EB688162)
