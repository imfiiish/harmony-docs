---
title: "ASHMEM Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ashmemleak-fault-mode1
fileName: bpta-stability-ashmemleak-fault-mode1
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > ASHMEM Memory Leak Faults"
updated: "2026-11-23 13:54:11"
---
# ASHMEM Memory Leak Faults

#### Introduction

ASHMEM is used in scenarios such as IPC data transmission, image sharing, and media buffering. If the memory is not released in a timely manner, the ASHMEM usage will exceed the system control threshold. In this case, the system will proactively manage the leaking app, and users may experience abnormal behavior such as the app crashing in the foreground or the system clearing the app from the background. This topic describes the common root causes of ASHMEM memory leaks and provides guidance for analyzing such issues in the development and O&M states based on cases.

#### Root Cause

ASHMEM memory leak occurs when an app creates ASHMEM memory using the Ashmem.[create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#create9-1) or [OH_DDK_CreateAshmem()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ddk-api-h#oh_ddk_createashmem) API but does not release the ASHMEM memory using methods such as [unmapAshmem()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#unmapashmem8) and [closeAshmem()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#closeashmem8). As a result, the memory region continuously occupies physical memory and cannot be reclaimed by the system. If ASHMEM memory continuously accumulates, it will occupy the available system memory and may trigger proactive system control. As a result, faults such as unexpected app exit in the foreground may occur.

The common causes of ASHMEM memory leaks are as follows:

1. No release after creation:
  - The app creates ASHMEM memory using the Ashmem.create() API at the ArkTS layer but does not use the unmapAshmem() or closeAshmem() method to release the ASHMEM memory.
  - The app creates ASHMEM memory using the OH_DDK_CreateAshmem() API at the native layer but does not use the OH_DDK_DestroyAshmem() API to destroy the ASHMEM memory that is no longer used.
2. Improper cross-process reference management:
  - ASHMEM supports sharing among multiple processes. However, the app does not correctly manage the reference count. As a result, ASHMEM destruction is not triggered when all reference parties no longer use the ASHMEM.
  - After the ASHMEM file descriptor is transferred during Binder IPC communication, the receiver does not close the file descriptor and release the ASHMEM memory after the processing is complete.

#### Problem Analysis

#### Problem Analysis in the O&M State

You can analyze the ASHMEM memory maintenance and debugging information in the logs based on the [problem analysis in the O&M state](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ashmemleak-fault-mode-overreview#section10889164472315).

#### Problem Analysis in the Development State

If an ASHMEM memory leak is confirmed through [fault detection](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ashmemleak-fault-mode-overreview#section1029574111613), you can use the Profiler tool of DevEco Studio to monitor the memory usage and distribution by referring to [Problem Analysis in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ashmemleak-fault-mode-overreview#section796854014215), capture the ASHMEM memory creation call stack, and locate the leak point.

#### Case Analysis

To intuitively demonstrate the method for locating ASHMEM memory leaks, the following describes the problem analysis process in the development and O&M states based on a negative case where ASHMEM memory leaks occur due to cyclic ASHMEM creation.

#### Case: Memory Leak Caused by Cyclic ASHMEM Creation

In this negative case, an app cyclically creates ASHMEM memory but does not deallocate the memory reference. After detecting an ASHMEM memory leak in the app, the system controls the app in the foreground. As a result, the app crashes.

**Analysis approach in the O&M state**

If you encounter this issue in the O&M state, perform the following steps for analysis:

1. By subscribing to [resource leak events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-events), you can detect ASHMEM fault events and obtain the fault log **/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXX.log** from the sandbox.
2. Find the keyword **LOGGER_MEMCHECK_PROC_INFO** in the fault log and read the data as follows:
  ```
  *****************************
  LOGGER_MEMCHECK_PROC_INFO
  ASHMEM_PROCESS_INFO
  ---------------------------------------------------------------------------------
  ---------------------------------------------------------------------------------
  Process_name    Process_ID      Fd      Cnode_idx       Applicant_Pid   Ashmem_name                                 Virtual_size    Physical_size   magic
  rftest.memtest1 64575           51      328459          1777            dev/ashmem/com.hmos.perftest.memtest1       307200          16384           27894
  rftest.memtest1 64575           62      328459          64575           dev/ashmem/gralloc_shared_attr              4096            4096            36654
  rftest.memtest1 64575           63      328459          64575           dev/ashmem/ashmem_leak_1786383144926_0      20971520        20971523        6698
  rftest.memtest1 64575           64      328459          64575           dev/ashmem/ashmem_leak_1786383145725_1      20971520        20971523        6702
  rftest.memtest1 64575           65      328459          64575           dev/ashmem/ashmem_leak_1786383146521_2      20971520        20971523        6704
  rftest.memtest1 64575           66      328459          64575           dev/ashmem/ashmem_leak_1786383147320_3      20971520        20971523        6705
  rftest.memtest1 64575           67      328459          64575           dev/ashmem/ashmem_leak_1786383148116_4      20971520        20971523        6709
  rftest.memtest1 64575           68      328459          64575           dev/ashmem/ashmem_leak_1786383150249_0      20971520        20971523        6714
  rftest.memtest1 64575           69      328459          64575           dev/ashmem/ashmem_leak_1786383151046_1      20971520        20971523        6717
  rftest.memtest1 64575           70      328459          64575           dev/ashmem/ashmem_leak_1786383151843_2      20971520        20971523        6719
  rftest.memtest1 64575           71      328459          64575           dev/ashmem/ashmem_leak_1786383152640_3      20971520        20971523        6721
  rftest.memtest1 64575           72      328459          64575           dev/ashmem/ashmem_leak_1786383153437_4      20971520        20971523        6724
  rftest.memtest1 64575           73      328459          64575           dev/ashmem/ashmem_leak_1786383155241_10     104857600       104857600       36726
  rftest.memtest1 64575           74      328459          64575           dev/ashmem/ashmem_leak_1786383169301_11     104857600       104857600       36744
  ......
  ---------------------------------------------------------------------------------
  ```
3. Check the ASHMEM memory with a large **Physical_size** or a large number of duplicate **Physical_size** values, and find the suspicious memory block whose **Ashmem_name** is **dev/ashmem/ashmem_leak**. You can search for related services in the code based on the ASHMEM memory tag and analyze whether the release API is called and whether the exception branch reach the release program.
4. If the specific memory leak service cannot be located based on the ASHMEM memory tag, obtain the ASHMEM memory stack log by referring to the [method of obtaining memory stack logs](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ashmemleak-fault-mode-overreview#section2689241446), import the memory stack log to DevEco Studio, and locate the call stack for ASHMEM memory allocation by referring to the [memory stack log analysis method](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ashmemleak-fault-mode-overreview#section94641340515). The call stack is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/3819nj9bT-OIFq3BQB44SQ/en-us_image_0000002795405248.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C83ACE56ABCAD7EC389ECD4E2E239EAC9B29ECFE5512B160619A8210C84132C5)
5. Analyze the code snippet pointed to by the memory stack. It is found that the app creates an ASHMEM memory block in the **StartInjectAshmem()** function using the **Ashmem.create()** method and names the ASHMEM memory block using **ashmem_leak_XXX_X** as the tag. After the creation is complete, the app does not call the **unmapAshmem()** and **closeAshmem()** methods to release the ASHMEM memory. The code of the leak point is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/elrlGHUQTJGzOwBfABK6Fw/en-us_image_0000002824005225.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=2997758AD3B2362D7082F7DD67E1DE5A97D9CF1DF1B782B6594B1E0B2613CC5C)

**Analysis approach in the development state**

If the problem occurs in the development state, you can roughly infer the test scenario where the ASHMEM memory leak occurs. In this case, you can try to reproduce the scenario and use the Allocation feature of the Profiler tool in DevEco Studio to capture the point where the memory usage increases abnormally. The analysis procedure is as follows:

1. After the recording is started, traverse suspicious leak scenarios to reproduce the ASHMEM memory leak issue.
2. After the recording is complete, click the **options** button of **Memory** (position 1 in the following figure) and select the **FilePage Other** check box (position 2). Observe the **FilePage Other** memory usage (position 3). If the **FilePage Other** memory usage increases significantly, the ASHMEM memory leak point may have been captured.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/Gh96jDqLS4uDXaC8K6UGIw/en-us_image_0000002823965235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A3D42C41E143962753B6245571152F2D742681EC41E2F8E4F50D84298124B7F)
3. Select the **VM:ASHMem** lane (position 2 in the following figure) under **ALL Anonymous VM** (position 1). Click **Call Trees** (position 3) to view the memory allocation call stack. Then, click **Filter Created & Existing** (position 4) to find the memory allocation call stack at the memory growth point. The memory allocation call stack is shown in the boxes in 5 and 6 in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/JDccc6luQLqmRd-vl9aghg/en-us_image_0000002795565186.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=76FC664ACA46C38D924E6A252F6017DD2A5A57E8DDEAFB13CC2B3EC578E5C8E2)
4. The specific code line can be found based on the call stack. By analyzing the service code, the following ASHMEM memory creation service can be found: The app creates an ASHMEM memory block in the **StartInjectAshmem()** function using the **Ashmem.create()** method and names the ASHMEM memory block using **ashmem_leak_XXX_X** as the tag. After the creation is complete, the **unmapAshmem()** and **closeAshmem()** methods are not executed to release the ASHMEM memory.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/oMjeWowgRiiyCKB_UBRqug/en-us_image_0000002824005219.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=F95A46349849BDB52A840F28E6C97E4F0EA08FF4B93EA143E71E696A0B403DF7)

#### Handling Suggestions

1. Ensure that the ASHMEM region is correctly closed.
  - Each ASHMEM memory creation method call must have only one corresponding ASHMEM memory closing method call in the same logical module or clear responsibility chain.
  - Each mmap() call must be paired with a munmap() call for unmapping, and munmap() must be executed before close().
2. Use the RAII mode to manage ASHMEM resources.
  - Encapsulate operations on ASHMEM in the RAII class. Bind the resource lifecycle to the object scope to ensure that resources can be automatically released in branch paths such as abnormal exit and early return.
  - Avoid missing the munmap() and close() operations in multiple return paths.
3. Implement a proper cache eviction policy for image and media ASHMEM memory.
  - Set an upper limit for the total size of the ASHMEM memory in the image cache. When the upper limit is reached, the cache is evicted based on policies such as least recently used (LRU).
  - Bind the ASHMEM memory lifecycle to the component lifecycle so that the associated ASHMEM memory is automatically released when the component is destroyed.
  - Avoid static or long-lived objects from holding PixelMap/Image references. The use of ASHMEM memory should follow the principle of minimizing object lifecycles.
