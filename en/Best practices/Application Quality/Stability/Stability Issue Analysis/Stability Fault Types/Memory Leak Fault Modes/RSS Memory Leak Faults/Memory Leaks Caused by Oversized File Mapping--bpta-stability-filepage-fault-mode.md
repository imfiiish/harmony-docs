---
title: "Memory Leaks Caused by Oversized File Mapping"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-filepage-fault-mode
fileName: bpta-stability-filepage-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > RSS Memory Leak Faults"
updated: "2026-11-23 13:54:17"
---
# Memory Leaks Caused by Oversized File Mapping

#### Introduction

Oversized file mapping is one of the level-2 root causes of RSS memory leaks. This topic describes the common root causes of memory leaks caused by file mapping and provides case studies to help you analyze problems in the development and O&M states.

#### Root Cause

The Memory-Mapped Files mechanism supports efficient file access in modern operating systems. A process directly maps the file content to its virtual address space, enabling zero-copy access to the file data. However, improper use of file mapping, especially when mapping excessively large files, can easily lead to memory leaks.

The root causes of memory leaks caused by oversized file mapping can be classified into the following three categories:

- The shared library (.so) is too large. The main causes include the dynamic library containing a large number of redundant code symbols, unstripped debugging information, and unused function implementations. Typical issues occur when dimensions clipping is not performed during third-party SDK integration, or when the debugging library is directly used in the production environment during the development phase. The solution is to enable link-time optimization (such as LTO), use the strip command to remove all symbol tables that are not necessary for running before packaging, and review the dependency tree to remove unnecessary library versions.
- The font file is too large. The main reasons include that the font package contains a complete multi-language character set or high-precision vector outline, causing the size of a single file to far exceed the actual rendering requirements. This problem often occurs when redundant fonts are pre-installed in the system or international apps directly load all font families without splitting them by language or region. The solution is to use a font subsetting tool (such as fonttools) to extract required characters on demand and provide a degraded or compressed format for high-resolution fonts to avoid mapping the entire file at once.
- The HAP file is too large, mainly because the main package aggregates too many non-code resources (such as images, audio, and embedded databases) and does not implement proper packaging or resource compression policies. Games and media apps are particularly prone to directly packaging high-definition textures or uncompressed audio and video, leading to overall dimension bloat. The solution is to strictly split Feature HAPs to implement on-demand loading, compress all resources (using methods such as WebP lossy conversion and ASTC texture compression), and migrate large static resources to the cloud for dynamic delivery.

#### Problem Analysis

#### Problem Analysis in the O&M State

Based on the [basic log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section112542151112), you can cluster smaps maintenance and debugging logs by memory category and sort the logs by total memory usage to find the memory category with the highest memory usage.

1. If the category is .so, the shared library of file mapping is too large.
2. If the category is .ttf, the font file of file mapping is too large.
3. If the category is .hap, the HAP file of file mapping is too large.

To further analyze the leak point, you can obtain the memory stack logs by referring to the [method of obtaining memory stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section18531162841113), import the logs to DevEco Studio, and analyze the call stack based on the [memory stack log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515) to locate the leak point.

#### Problem Analysis in the Development State

If an RSS memory leak occurs in your app, you can reproduce the issue based on the scenario and use the Allocation feature of the Profiler tool in DevEco Studio to locate the anonymous page memory leak issue by referring to [Analysis approach in the development state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section1663214591559).

#### Case Analysis

To clearly demonstrate how to locate memory leaks caused by oversized file mapping, the following sections describe the problem analysis process in the development and O&M states based on a negative case where memory leaks occur due to unmapped mmap resources in the app package.

#### Case: Memory Leak Caused by Unmapped mmap Resources in the App Package

In this negative case, the app requests a large amount of memory for mmap file resources but does not release the memory. After detecting an RSS memory leak in the app, the system manages and controls the app in the foreground. As a result, the application crashes.

**Analysis approach in the O&M state**

If you encounter this issue in the O&M state, perform the following steps for analysis:

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), you can receive the fault log **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXX.log** in the sandbox.
2. Find the keyword **LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO** in the fault log and read the data as follows:
  ```
  LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO
         Size         Rss        Swap                Category      Counts    Name
          512           0          52       arkts-static heap           2    [anon:ArkTs Static Object Space]
      1048576       99832           0                    .hap           1    /data/storage/el2/base/files/huge_async_XXXXXX1
      1048576       99832           0                    .hap           1    /data/storage/el2/base/files/huge_async_XXXXXX2
      1048576       99832           0                    .hap           1    /data/storage/el2/base/files/huge_async_XXXXXX3
      1048576       99832           0                    .hap           1    /data/storage/el2/base/files/huge_async_XXXXXX4
  ......
  ```
3. Analyze the smaps maintenance and debugging logs, cluster the logs by category, and sum up the values in the **RSS** and **Swap** columns of each type to obtain the total memory requested by each type. The sorting result shows that the **.hap** type occupies the largest memory.
  ```
         Size         Rss        Swap                Category      Counts    Name
      1048576       99832           0                    .hap           1    /data/storage/el2/base/files/huge_async_XXXXXX1
      1048576       99832           0                    .hap           1    /data/storage/el2/base/files/huge_async_XXXXXX2
      1048576       99832           0                    .hap           1    /data/storage/el2/base/files/huge_async_XXXXXX3
      1048576       99832           0                    .hap           1    /data/storage/el2/base/files/huge_async_XXXXXX4
  ......
  ```
4. Based on the preceding information, it can be preliminarily determined that the RSS memory leak is caused by the oversized HAP file mapping.
5. After obtaining the memory stack log by referring to [the method of obtaining the memory stack log](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section18531162841113), import the log to DevEco Studio. Select All **Anonymous VM** lane by referring to [the method of analyzing memory stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515), and sort the memory by Bytes in descending order to find the abnormal memory allocation and its call stack, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/GbZMJbPLQzOsKTGoo9PXTQ/en-us_image_0000002824004961.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E0A46AC4F2D1A5604702018D5171D89E85E8EB6CB188000ECBC1A17CBE28B10)
6. Analyze the code snippet pointed to by the memory call stack. It is found that the app repeatedly calls **mmap()** in the **CreateMultipleSmallMappingsLeak()** function and does not unmap the memory. The code snippet pointed to by the memory call stack is shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/MQRmKH1TROKv99CPKb4IvQ/en-us_image_0000002824004959.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD6DA930D46D04BD3F82F54286B84654B15C994DAEE3C7F1961EC3448FD96018)

**Analysis approach in the development state**

If an app crashes during debugging, you can refer to the [analysis approach in the development state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section1663214591559) to find the log component in DevEco Studio. If the cause is **"RssThresholdKiller"**, it indicates that an RSS memory leak occurs during the debugging of the app. You can use the Allocation feature of the Profiler tool in DevEco Studio for analysis. For details, see [Memory Analysis: Allocation](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations). The analysis procedure is as follows:

1. After the recording is started, traverse suspicious leak scenarios to reproduce the RSS memory leak issue.
2. As shown in the following figure, click the **All Anonymous VM** lane in position 1, click **Call Trees** in position 2 to view the memory allocation call stack, and find the point where the memory usage increases abnormally and the corresponding call stack in position 3.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/lWDlJjg1RleFpmJuyn4PTg/en-us_image_0000002795564922.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1CA5F283BAF274AC12D4B97523E7A9D2AB46733103BC494661C1A5979BE4ABA)
3. Analyze the code snippet pointed to by the memory call stack. It is found that the app repeatedly calls **mmap()** in the **CreateMultipleSmallMappingsLeak()** function and does not unmap the memory. The code snippet pointed to by the memory call stack is shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/FFvh7iMJTCCIXcpwrtIMRA/en-us_image_0000002795564924.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CD7EB26EA116F880CB7EE9E34D855FAA799E4E5543832A26F8AA0A1F389302E)

**Rectification suggestions**

Short-term measures:

1. Implement an on-demand resource loading and usage monitoring mechanism to ensure that resources are released in a timely manner after being used.
2. Compress and optimize resource files to reduce the file dimensions.

Long-term optimization:

1. Dynamic loading: Implement dynamic download and update of runtime resources.
2. Memory warning: Establish a memory usage warning and automatic downgrade mechanism.
