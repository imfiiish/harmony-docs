---
title: "OOM Faults Caused by Ultra-Large Object Allocation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-memleak-arkts-huge-mode
fileName: bpta-stability-memleak-arkts-huge-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > ArkTS Memory Leak Faults"
updated: "2026-11-23 13:54:17"
---
# OOM Faults Caused by Ultra-Large Object Allocation

#### Overview

This topic describes how to locate ArkTS out of memory (OOM) faults caused by a single request for an ultra-large object. You can determine the cause by viewing the error message in the crash log. If the error message indicates that the memory allocated for an object at a time is too large, OOM is caused by excessive ArkTS memory allocation.

#### Root Cause

The app code requests an ultra-large memory at a time. As a result, the ArkTS memory exceeds the remaining available heap memory of the VM, triggering an ArkTS OOM fault.

There is no fixed threshold to determine whether the root cause of an OOM fault is that the memory allocated for an object at a time is too large. It depends on the remaining memory of the app. If the remaining memory is sufficient, large memory objects can be allocated. If the remaining memory is insufficient, an ArkTS OOM fault is likely to occur.

#### OOM Analysis for Ultra-Large Object Allocation

#### Analysis Procedure

1. You need to obtain the JS crash log generated when an OOM fault occurs. In the O&M state, you can obtain the log by [subscribing to the crash event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-crash-events-arkts). In the development state, you can obtain the log from **DevEco Studio** > **log** > **FaultLog**.
2. Check the error message in the JS crash log. If a large amount of memory is allocated at a time, it can be the cause of OOM.
3. Check the ArkTS crash stack in **Stacktrace** of the crash log to locate the code that allocates memory. The following figure shows an example of a crash log.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/8gU8UGc8SLaQsHwLXvL2sA/en-us_image_0000002823964617.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0788DE6FCE94F31B7C933712F0420AE929565B3F8005FA9DA8690FDFC9D8848)
4. Optimize the code for memory allocation to avoid allocating an excessively large amount of memory at a time.

#### Keywords

**Error message**: displays the error information in the crash log. If the **Error message** contains the **OutOfMemory** and **AllocateHugeObject** fields and the allocated memory size is excessively large, OOM is caused by the allocation of an excessively large object.

#### Fault Case Analysis

#### OOM Caused by Allocating an Excessively Large Object at a Time

**Symptom**

Click the **Allocate huge_obj button** button of the app to apply for an excessively large memory, triggering the app process to crash. The system generates a JS crash log and a .rawheap binary snapshot file.

**Sample Code**

In the **Index.ets** file, the front-end button calls the **HugeObj()** function, which allocates 500 MB memory at a time, triggering an OOM fault in the app process. The problematic code is shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/18vTN7pjTmOSqCtU-EHCWA/en-us_image_0000002795564564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=80FC61560015AA1EB62A126097A9520DF2B52DDA98F6AD41E16735C728D1B0E5)

**Problem analysis**

1. After the app crashes, obtain the crash log by [subscribing to OOM fault events](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section844818101813). The following figure shows the crash log.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/Efpga9tjShaW-EETjuQ0yQ/en-us_image_0000002795564562.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=6908D92AF3462806B4C9EB205A23954E0012967483F25C607C381BCBF66F4DD7)

2. Check the **Reason** field in the crash log. If its value is **OutOfMemory**, it indicates that the app process crash is caused by an OOM fault.

3. Check the size of the memory applied for in the error message. It is found that the app applied for about 500 MB ultra-large memory at a time, which reaches the upper limit of the heap memory.

4. Analyze the crash stack information in **Stacktrace** to locate the ArkTS code that applies for the memory. It is found that the memory applied for in line 11 of the **Index.ets** file triggers the OOM.

**Conclusion and summary**

The app crash is caused by the application of 500 MB ultra-large memory at a time. The ArkTS memory of the app exceeds the upper limit of the VM heap memory, triggering the ArkTS OOM fault. By analyzing the crash stack in **Stacktrace**, you can locate the code that applied for the memory in line 11 of the **Index.ets** file.

**Suggestion**

Optimize the memory application logic to avoid requesting an ultra-large memory block at a time. You can try to request a part of the memory first, and continue to request more memory after the previous memory is used up and released. The upper limit of the ArkTS memory heap is low. If you need to record a large amount of information in your app for a long time, you can record the information in other types of memory such as [Ashmem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#ashmem8).
