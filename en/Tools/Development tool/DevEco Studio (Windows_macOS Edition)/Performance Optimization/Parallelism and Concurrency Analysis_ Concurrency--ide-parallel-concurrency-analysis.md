---
title: "Parallelism and Concurrency Analysis: Concurrency"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-parallel-concurrency-analysis
fileName: ide-parallel-concurrency-analysis
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization"
updated: "2026-12-03 06:50:25"
---
# Parallelism and Concurrency Analysis: Concurrency

#### Function Description

[TaskPool](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool) provides a multithreaded environment that helps reduce resource consumption and improve system performance. It eliminates the need for manually managing the lifecycle of thread instances. You can use TaskPool APIs to create background tasks and perform operations on them, for example, executing or canceling a task.

With the Concurrency analysis feature provided by DevEco Profiler, you can record key data for parallelism and concurrency, and analyze performance issues such as the lifecycle, throughput, and latency of tasks. The Concurrency template displays information about ArkTS asynchronous APIs, asynchronous Node-APIs, TaskPool, and FFRT concurrency models.

The Concurrency template supports the following lanes: FFRT, TaskPool, Async NAPI, Async ArkTS, ArkTS Callstack, Callstack, and Process. This section describes the FFRT, TaskPool, Async NAPI, and Async ArkTS lanes. For details about other lanes, see the corresponding template.

- For details about the ArkTS Callstack and Callstack lanes, see Basic Time Analysis: Time.
- For details about the Process lane, see CPU Activity Analysis.

Before analysis, create a Concurrency analysis task and capture related data. For details, see [In-depth Capture for Problem Locating](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/deep-recording). Alternatively, click **Open File** in the [session area](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-session) and import historical data.

#### Viewing Task Statistics

1. Select a specific lane, and use the **options** drop-down list box to filter different processes.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/wmLkfuOwTzuNSYQHKRX4uA/en-us_image_0000002821823699.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=4659E86345A23C5420441C0AD88972523AA0E1FFE6DA7ADBA1382412590257E2)
2. Select a time range within the sub-lane, and the **Details** panel will display the statistics of parallel and concurrent tasks in the corresponding execution state for that time range.
3. Click the redirection button next to a task name to jump to the corresponding task lane.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/JN7I8cr0SdGH7yWCj9jIZw/en-us_image_0000002793023746.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2ACF23A3FFED43F99CABAB317DDA1CDC6B51EC7230F192AA18602797B27B810)

#### Viewing All States of a Task

1. Select a specific lane, and use the **options** drop-down list box to filter different processes.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/g2wvciDVTmCMex2waTdBPg/en-us_image_0000002793023742.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=7001866F808D04820FC951A2CC1664CA392E7ADA42549A12A876F3E6B2698997)
2. Select a time range in the sub-lane to view the task status within the selected time range.
3. Click the redirection button next to the task name to jump to the corresponding thread lane, where you can view the trace file's markers within the execution time range of the task, reflecting the function execution of the thread during that period.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/35-OXuQOSI2JVpMlA4oNUA/en-us_image_0000002821743687.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1074D2437FC867B196E49B40A82DD3CD87C07B03D371C4E0903CD2B948441506)
4. Expand the Async ArkTS lane to view details of ArkTS asynchronous call tasks individually.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/1E2me4MZTGicdsjSWjbY9Q/en-us_image_0000002793023748.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BFCB5196139791C44EDA1C929576B4AF00B8D20B3D1196D9AA7F9FA6E151A97)
5. Expand the Async NAPI lane to view details of Node-API asynchronous call tasks individually.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/cSoz9R3QQgajLImIgfTkhQ/en-us_image_0000002821823697.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=236D63BD6AB1BCD225C97EED6B042B04E2F1080AC3F0BB471D0CC9056CCFF8B7)

#### Viewing a Specific State of a Task

Click an execution node in the Task sub-lane, and the **Details** panel will display detailed information about the task in that specific state.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/bqbxXHVTReKIM0l4JFfItg/en-us_image_0000002821823695.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F2A8F5A6EBAEB25034EF7316AE8A187400A96235487FD08CA446A68ADF717CD)
