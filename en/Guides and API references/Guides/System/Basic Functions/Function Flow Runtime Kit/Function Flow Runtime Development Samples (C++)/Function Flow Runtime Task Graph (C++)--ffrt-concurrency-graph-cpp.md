---
title: "Function Flow Runtime Task Graph (C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ffrt-concurrency-graph-cpp
fileName: ffrt-concurrency-graph-cpp
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Function Flow Runtime Kit > Function Flow Runtime Development Samples (C++)"
updated: "2026-12-02 11:53:13"
---
# Function Flow Runtime Task Graph (C++)

#### Overview

The FFRT task graph supports task dependency and data dependency. Each node in the task graph indicates a task, and each edge indicates the dependency between tasks. Task dependency is classified into input dependency (in_deps) and output dependency (out_deps).

You can use either of the following ways to build a task graph:

- Use the task dependency to build a task graph. The task handle is used to indicate a task object.
- Use the data dependency to build a task graph. The data object is abstracted as a data signature, and each data signature uniquely indicates a data object.

#### Task dependency

When a task handle appears in in_deps, the corresponding task is the previous task. When a task handle appears in out_deps, the corresponding task is the subsequent task.

Task dependency applies to scenarios where tasks have specific sequence or logical process requirements. For example:

- Tasks executed in sequence. For example, a data preprocessing task is executed before a model training task.
- Logic process control. For example, in a typical commodity transaction process, orders are placed, followed by production and then logistics transportation.
- Multi-level chain. For example, during video processing, you can perform tasks such as transcoding, generating thumbnails, adding watermarks, and releasing the final video.

#### Data Dependency

When the signature of a data object appears in in_deps of a task, the task is referred to as a consumer task that executes without modifying the original input data object.

When the signature of a data object appears in out_deps of a task, the task is referred to as a producer task that updates the output data object's content to create a new version.

Data dependency applies to scenarios where tasks are triggered by data production and consumption relationships.

A data object may have multiple versions. Each version corresponds to one producer task and zero, one, or more consumer tasks. A sequence of the data object versions and the version-specific producer task and consumer tasks are defined according to the delivery sequence of the producer task and consumer tasks.

When all producer tasks and consumer tasks of the data object of all the available versions are executed, the data dependency is removed. In this case, the task enters the ready state and can be scheduled for execution.

FFRT can dynamically build producer/consumer-based data dependencies between tasks at runtime and perform scheduling based on the task data dependency status, including:

- Producer-Consumer dependency
  A dependency formed between the producer task of a data object of a specific version and a consumer task of the data object of the same version. It is also referred to as a read-after-write dependency.
- Consumer-Producer dependency
  A dependency formed between a consumer task of a data object of a specific version and the producer task of the data object of the next version. It is also referred to as a write-after-read dependency.
- Producer-Producer dependency
  A dependency formed between the producer task of a data object of a specific version and a producer task of the data object of the next version. It is also referred to as a write-after-write dependency.

For example, the relationship between a group of tasks and data A is expressed as follows:

```
task1(OUT A);
task2(IN A);
task3(IN A);
task4(OUT A);
task5(OUT A);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/eWdo66l0TJmcwFIgtI-Zbg/en-us_image_0000002828669719.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=57671E53931353F8416D013D6D8A99081B3F5D77689E422C42A4336E2724053C)

For ease of description, circles are used to represent tasks and squares are used to represent data.

The following conclusions can be drawn:

- task1 and task2/task3 form a producer-consumer dependency. This means that task2/task3 can read data A only after task1 writes data A.
- task2/task3 and task4 form a consumer-producer dependency. This means that task4 can write data A only after task2 and task3 read data A.
- task 4 and task 5 form a producer-producer dependency. This means that task 5 can write data A only after task 4 writes data A.

#### Example: Streaming Video Processing

A user uploads a video to the platform. The processing steps include: parsing, transcoding, generating a thumbnail, adding watermark, and releasing the video. Transcoding and thumbnail generation can occur simultaneously. The following figure shows the task process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/JAZuvSW3QqGcgr2GyXrU8Q/en-us_image_0000002800269834.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=E86071DD51B5274AB4912012DF4D701A9B1D06E43D5AFF12768F69CDB4D5C049)

The graph-based concurrency paradigm provided by FFRT can describe task dependencies and parallelize the preceding video processing flow. The code is as follows:

```
#include <iostream>
#include "hilog/log.h"
#include "ffrt/ffrt.h" // From the HarmonyOS third-party library "@ppd/ffrt".

#undef LOG_TAG
#define LOG_TAG "ParallelCppTag"
```

```
const int FIB_NUM = 5;

int DependenceCppExec()
{
    // Submit a task.
    auto handle_A = ffrt::submit_h([] () { OH_LOG_INFO(LOG_APP, "Video parsing"); });
    auto handle_B = ffrt::submit_h([] () { OH_LOG_INFO(LOG_APP, "Video transcoding"); }, {handle_A});
    auto handle_C = ffrt::submit_h([] () { OH_LOG_INFO(LOG_APP, "Video thumbnail generation"); }, {handle_A});
    auto handle_D = ffrt::submit_h([] () { OH_LOG_INFO(LOG_APP, "Video watermarking"); }, {handle_B, handle_C});
    ffrt::submit([] () { OH_LOG_INFO(LOG_APP, "Video publishing"); }, {handle_D});

    // Wait until all tasks are complete.
    ffrt::wait();
    return 0;
}
```

The expected output may be as follows:

```
Video parsing
Video transcoding
Thumbnails generation
Watermark adding
Video release
```

#### Example: Fibonacci Sequence

Each number in the Fibonacci sequence is the sum of the two preceding numbers. The process of calculating the Fibonacci number can well express the task dependency through the data object. The code for calculating the Fibonacci number using the FFRT framework is as follows:

```
#include <iostream>
#include "hilog/log.h"
#include "ffrt/ffrt.h" // From the HarmonyOS third-party library "@ppd/ffrt".

#undef LOG_TAG
#define LOG_TAG "ParallelCppTag"
```

```
void Fib(int x, int& y)
{
    if (x <= 1) {
        y = x;
    } else {
        int y1;
        int y2;

        // Submit the task and build data dependencies.
        ffrt::submit([&]() { Fib(x - 1, y1); }, {&x}, {&y1});
        // Recursion required for Fibonacci sequence - 2
        ffrt::submit([&]() { Fib(x - 2, y2); }, {&x}, {&y2});

        // Wait until the task is complete.
        ffrt::wait({&y1, &y2});
        y = y1 + y2;
    }
}

int FibCppExec()
{
    int y;
    Fib(FIB_NUM, y);
    std::cout << "Fibonacci(5) is " << y << std::endl;
    OH_LOG_INFO(LOG_APP, "Fibonacci(5) is %{public}d", y);
    return y;
}
```

Expected output:

```
Fibonacci(5) is 5
```

In the example, fibonacci(x-1) and fibonacci(x-2) are submitted to FFRT as two tasks. After the two tasks are complete, the results are accumulated. Although a single task is split into two subtasks, the subtasks can be further split. Therefore, the concurrency of the entire computational graph is very high.

The tasks form a call tree within FFRT.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/U8raDI2mS6KYH3aVw_ow6Q/en-us_image_0000002800109898.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=74BE9B24C44EAEEC27515BBAC210120443B924A7905C48B8B2B5F1E049C704B1)

#### Available APIs

The main FFRT APIs involved in the preceding example are as follows:

| Name | Description |
| --- | --- |
| [submit](https://gitcode.com/openharmony/resourceschedule_ffrt/blob/master/docs/ffrt-api-guideline-cpp.md#submit) | Submits a task. |
| [submit_h](https://gitcode.com/openharmony/resourceschedule_ffrt/blob/master/docs/ffrt-api-guideline-cpp.md#submit_h) | Submits a task, and obtains the task handle. |
| [wait](https://gitcode.com/openharmony/resourceschedule_ffrt/blob/master/docs/ffrt-api-guideline-cpp.md#wait) | Waits until all tasks in the context are complete. |

- For details about how to use FFRT C++ APIs, see Using FFRT C++ APIs.
- When using FFRT C or C++ APIs, you can use the FFRT C++ API third-party library to simplify header file inclusion, that is, use the #include "ffrt/ffrt.h" header file inclusion statement.

#### Constraints

- For submit, the total number of input dependencies and output dependencies of each task cannot exceed 8.
- For submit_h, the total number of input dependencies and output dependencies of each task cannot exceed 7.
- When a parameter is used as both an input dependency and an output dependency, it is counted as one dependency. For example, if the input dependency is {&x} and the output dependency is also {&x}, then the number of dependencies is 1.
