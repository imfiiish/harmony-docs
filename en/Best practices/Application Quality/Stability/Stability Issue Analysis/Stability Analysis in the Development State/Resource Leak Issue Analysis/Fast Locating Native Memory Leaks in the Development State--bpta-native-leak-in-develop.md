---
title: "Fast Locating Native Memory Leaks in the Development State"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-native-leak-in-develop
fileName: bpta-native-leak-in-develop
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Analysis in the Development State > Resource Leak Issue Analysis"
updated: "2026-11-23 13:53:56"
---
# Fast Locating Native Memory Leaks in the Development State

#### Introduction

Native memory leaks refer to the leakage of memory allocated at the C/C++ layer (through the NDK or system bottom layer) due to improper release. This document describes high-frequency memory leak scenarios and native memory leak analysis cases to help you quickly locate native memory leak issues in your apps.

#### Common Leak Scenarios

**Leakage caused by native exceptions**

- Basic object leakage: After the heap memory is manually allocated using malloc/new, the memory cannot be reclaimed because free/delete is not called, the return is premature, or the pointer is lost.
- Cyclic reference: Multiple shared_ptr or sptr objects hold each other, forming a cycle. As a result, the reference count cannot be reduced to zero, and automatic destruction cannot be performed.
- Improper lifecycle management: After native resources (such as file handles, NativeWindow, camera sessions, and codecs) are requested through system APIs, the corresponding release APIs are not called after the resources are used. As a result, kernel or system service resource leakage occurs.
- Excessive caching: Caching is introduced to improve performance, but no upper limit is set or the eviction policy is defective. As a result, cached content keeps increasing, and memory is occupied for a long time.
- Service overdrive (delayed consumption): The producer continuously generates data, but the consumer stops consuming data due to logic errors, blocking, or insufficient processing capability. As a result, the buffer queue is stacked infinitely, and the memory usage increases sharply.
- Service overdrive (extremely high resource consumption): The service applies for an excessively large block of memory at a time or holds multiple high-consumption resources (such as high-resolution decoding and model textures) at the same time, exceeding the upper limit of available memory on the device.

**Native memory leak caused by ArkTS references**

- Cross-language leakage: ArkTS objects hold native objects through the Native API. The native objects cannot be released because the finalizer is missing, not implemented, or unreachable by the garbage collector (GC).

#### Criterion-based Troubleshooting Process

Main method for checking native memory leaks: Use Native Heap for analysis. Native Heap is suitable for detecting complex leakage patterns (such as improper lifecycle management and excessive caching). It requires analysis based on the call stack and service scenarios.

1. Reproduction and log obtaining: Use the Allocation template of DevEco Profiler to enable the statistics mode and record the memory leak scenario. Repeat the suspected memory leak scenario for multiple times to reproduce the problem.
2. Identifying the leak point: Click the Native Heap lane. On the Call Tree tab page in the lower part, select Created & Existing to view the call stacks with high memory usage.
3. Analyzing the call stack: Search for the symbol names that have high memory usage and are closely related to the service code in the call stack information. These symbol names are highlighted in the category. Analyze the related code based on the call stack (double-click to jump to the source code) and locate the cause of the memory not being released.
4. Code review: Based on the call stack, review the memory holding logic in the related code and locate the root cause of the leak.
  - If the service logic is normal, the native memory leak is caused by ArkTS references. For details, see ArkTS Memory Leak Analysis Case.
  - If the service logic is abnormal: Modify the related code.
5. Fixing and verification: After modifying the code, repeat steps 1 and 2 to ensure that the memory curve becomes stable.

The following figure shows the overall process of using Native Heap for analysis.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/Zrt-ZHPJQM6GUMehVoGCWg/en-us_image_0000002824005999.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB8EE42CC54473A0FF9173CA09A0CD24EA6E73D81221925CAF602E8B47CD95A9)

#### Native Memory Leak Analysis Case

#### Using Native Heap for Analysis

**Case Background**

**Symptom**: In this case, the problem scenario is reproduced through repeated operations. It is found that the app Native Heap memory usage keeps increasing in a stepwise manner.

**Preliminary judgment**: Use the Allocation profiling mode to record the memory usage increase process and observe the Native Heap curve in the memory lane. The curve shows a typical stepwise increase, indicating that native memory leakage occurs.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/47_SboMlQaWQjFaeOmkzqA/en-us_image_0000002795404626.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=063D7EBBA8BD3BD61B8DC5332FEF2B42B7C1AE4916C07326FA1438C62318BA7F)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/HTFOyaoWQaKdl-5Ef3btEQ/en-us_image_0000002823964619.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA72CBD772AAA47B98A0FDF29594ED95780F7372EC2AF0C8D1D0979831B73A7E)

**Analysis process**

**Step 1: Record leak scenarios using Allocation.**

1. Use the Allocation template of DevEco Studio Profiler to analyze the information about heap memory allocation and release, memory mapping, and call stacks. The information includes deallocated memory and memory that has not been deallocated. The procedure is as follows: Start the app process, select the **Profiler** tool, select the device and app process, select the Allocation template, create a session, and configure recording options.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/i2gPdJ8QTU6f35NcRHYBZA/en-us_image_0000002824004595.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F8C2C874461CA31138A3748EDD1EB8F20FB789864AF1D649CF09C0E87CDC203)

2. Enable the statistics mode and enable asynchronous stack recording (to facilitate tracing to the service code).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/pYrNkEb1RXyM8BUy_Qu8Ew/en-us_image_0000002824004591.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=C179FAD4EA90AB3BB48E0A3E44740C165D2AB615B29B8AFE6119BA5A785C3349)

3. Click the button to start recording and reproduce the problem scenario.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/HqxF8DvnRducPJXId-4gSA/en-us_image_0000002823964615.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA047DFAF71BA659C169A4F90F83521D9976050398159D87B7BD65DA391444AE)

**Step 2: View the memory allocation stack.**

1. Select the Native Heap sub-lane in All Heap.
2. On the Statistics tab page in the details area, select Created & Existing.
  - All Allocations: indicates all memory allocation information within the selected time range.
  - Created & Existing: indicates the memory data that is allocated after the start point of the selected range and is not released before the end point of the selected range. This option is selected by default.
  - Created & Released: indicates the memory that is allocated after the start of the selected range and released before the end of the selected range.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/23Uhp6UdQL-ExX5XwcbUxg/en-us_image_0000002795404630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCBDC32F51CB5458BF2ECEC64DE6A1B5B24077E7CBF0A189C793CF6348B07399)

3. Switch to the **Call Trees** tab page. This tab page displays detailed information about the memory allocation stack.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/LlFcJgZfTGCWIAl9bCZnVg/en-us_image_0000002795404618.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D9BFDBD40D78971DC8119D4E9312E1F74FB633456765C72A6993EB4C1545DD5)

**Step 3: Analyze the memory allocation stack.**

Search for the symbol names that have high memory usage and are closely related to the service code in the memory allocation stack information. These symbol names are highlighted in the category. Analyze the related code based on the call stack (double-click to jump to the source code) and locate the cause of the memory not being released. It can be seen that the service code malloc performs caching operations, but the free method deallocate memory is not added.

- In the category, the highlighted parts represent the developer call stack. Green indicates the ArkTS stack frame, orange indicates the native stack frame, and gray indicates the system call stack.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/z6nWDxgfT8GKKQsLHGTPZQ/en-us_image_0000002795564560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=746BE9D0BBD3D7268B40079591F8969C46E463DB40106A94850231A507223DAC)

#### Optimization and Rectification

1. Modify the code to add the free method deallocate memory.
2. Run the app again and use Allocation to record the memory allocation stack.
3. Repeat the memory leak scenario multiple times.
4. Verification result:
  - The memory curve does not increase significantly.
  - The memory leak issue has been resolved.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/7kosRNmQSFKwL_wi-ewb_g/en-us_image_0000002824004607.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C95074C2CDC3FC8DC71F7D0D8124533AEBBBA3C33E6A51B1A718406F5844FDC)
