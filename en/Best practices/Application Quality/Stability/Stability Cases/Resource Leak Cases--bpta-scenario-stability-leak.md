---
title: "Resource Leak Cases"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-scenario-stability-leak
fileName: bpta-scenario-stability-leak
lang: en
section: "Best practices > Application Quality > Stability  > Stability Cases"
updated: "2026-11-23 13:53:32"
---
# Resource Leak Cases

This topic describes how to analyze and locate specific leak points based on the [resource leak analysis](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-way) process and actual cases. It provides guidance on how to analyze and locate specific leak points based on the maintenance and debugging logs. You can read [Resource Leak Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resource-leak-guidelines) to learn about the system mechanism for detecting resource leaks and the log specifications.

#### Memory Leak – JS Memory Leak Cases

#### Overview

A typical feature of this kind of issue is that the ArkTS-layer code is not standard, for example, components are not released. Continuous memory leaks will eventually cause the app to crash.

#### Symptom

The app freezes or even crashes.

#### Fault Code

The timer in the code does not have the stop logic. As a result, the component is not released, causing a memory leak.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/y1cHcWLTTAaf5xJKgxCGiw/en-us_image_0000002824005475.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=14CF173B2B53B43EB58C3E69081A58A7792F864B2A8149BFE6CB858814DA8D4D)

#### Analysis

For details, see [Fast Locating ArkTS Memory Leaks in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkts-leak-in-develop).

#### Analysis Procedure

A large number of **AppIconCalendar** objects leak, triggering OOM on the VM. After the heap dump file is opened, the objects are sorted by **RetainedSize**. It is found that the **AppIconCalendarEvent.ts18** object occupies 307.54 MB, and the object and its referenced memory occupy 81% of the total memory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/RxFJ_ERgRpOllOMo5FM1qg/en-us_image_0000002823965503.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BFFA80167FC77576D0889D99AD22F4DC7D6B80F1A86BADBD3CDC4ACA79629A6)

Code analysis shows that the two timers do not have the stop logic. As a result, the component object is not destructed.

#### Rectification Method

Call **clearTimeout** and **clearInterval** when using the timer for destruction. Otherwise, the object cannot be destructed.

#### Memory Leak – Native jemalloc Memory Leak Cases

#### Overview

A typical feature of this kind of issue is that the heap memory is not released after being allocated, causing the heap memory to continuously expand.

#### Symptom

An app process continuously reports memory leak events. If the memory leak is severe, the system will kill the process. As a result, the user experiences cold start or unexpected exit of the app.

#### Fault Code

```
void DemoCase(int length)
{
    // ...
    int bitmapLength = inShapeFromImage[0] * inShapeForImage[1];
    auto bitmapBuffer = new unsigned char[bitmapLength];
    for (int i = 0; i < length; ++i) {
        if (!CheckBuffer(bitmapBuffer)) {
            free(bitmapBuffer);
            bitmapBuffer = nullptr;
            return;
        }
    }
    // ...
    delete[] bitmapBuffer;
}
```

#### Analysis

For details, see [Fast Locating Native Memory Leaks in the Development State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-native-leak-in-develop).

#### Analysis Procedure

1. A PSS leak occurs in an app. According to the analysis of the sampling file, the peak memory usage (TopPssMemory) is about 2.9 GB, and the memory usage keeps increasing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/XY9EOtZbRheU8MmaH1scqQ/en-us_image_0000002824005479.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=91EC81D9CDF694135760785D17D6BD5C70D37F842EBD29541E86B72424807282)
2. By analyzing smaps logs, it is found that 2.6 GB (1.5 GB for Pss + 1.1 GB for SwapPss) is requested through jemalloc, accounting for more than 90% of the total memory. Therefore, heap memory leak is suspected.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/lJAeVVw5SnGmTHO2QD2H8w/en-us_image_0000002795405500.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3194CFEB2C5210515E7B6D2A2EBD43E432EB4DF1D7B1985E30E634FA917B165)
3. Continue the analysis based on the NMD and Profiler using the resource leak analysis method:
  According to the NMD information, the memory block with a size of 12,582,912 bytes occupies the most memory (it has the largest **allocated** value). Therefore, this memory block is suspected first.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/QUOOSjtpQSWQELc0lLoCsg/en-us_image_0000002795565452.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2B8016AB9BCAA417F9CAD8A009EE7D62D4DC2AA7289974C2B78A45F9D4CBB0D)
4. Analyze profiler logs.
  - Method 1: Import the obtained profiler file to the DevEco Studio Profiler plugin for analysis. Select All Heap in the profile box, parse the profiler data, and filter by Created & Existing. The memory blocks are sorted by usage ratio. In the expanded stack, a memory usage ratio of 98% is detected, and operator new(unsigned long) has been allocated 89 times, accounting for the biggest proportion of memory usage. In this case, multiply the size of the memory block (12,582,912 bytes) found by NMD in step 3 by 89 and round it to a number in GB. The size is approximately 1.04 GB, which helps identify the actual memory leak point of the process.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/GFewV1YpSjqFxa1troysjQ/en-us_image_0000002823965497.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5F28B597371533FA28DE3C7D134E9A30B68FAC4FAD1BF9EC213F7C7098CAEEB)
  - Method 2: Set up a local Smartperf environment and import the profiler log for parsing. Select All Heap, parse the profiler data, and filter by Created & Existing. In the input filter, enter 12582912, and view the call stack to identify the leak point.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/vaC59gA-TRqmXgLQFkCSvg/en-us_image_0000002824005477.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=869460D7CB56DDFED8D354B67F14DF791CDDDBC8F0DF30A8BF1B88A18FCA7485)
5. Code analysis: After new bitmapBuffer is executed, the memory is released only in the exception branch, not in the main branch.

#### Rectification Method

The memory allocated using methods such as **new** must be released in a timely manner after being used.

#### Memory Leak – Kernel Memory Leak Cases

#### Overview

A typical feature of this issue is that kernel memory, such as ashmem, ION, and GPU, is allocated but not released, causing memory bloat.

#### Symptom

Minor leaks may not affect user experience. However, if a severe leak occurs, the overall memory of the device may become low, which can lead to stability issues.

#### Analysis

For details, see [DMA(ION) Leak](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-way#section5493141412410).

#### Analysis Procedure

1. Analyze the sample file. It can be confirmed that the ION memory of the device fluctuated significantly from 16:37 to 16:52.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/C8UBK1L9Rpy9ngaQ_ZXi0Q/en-us_image_0000002823965491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BB7B214D2CA3A725589564B621F199B78558F5C4EEB14457C7F844F1E498252)
2. According to the ION node information in memleak-kernel-[module]-0-[timestamp].txt, the ION memory usage of process7 is 3.3 GB. It can be determined that the memory growth period in step 1 is the memory leak period of process7.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/CZc1QFLCQ6i7ZvF1ABv61g/en-us_image_0000002823965505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0403D46C2DB1E35992D4C5609984B290D70EE8E488A5F2AFC1F3DA65E990DAA)
3. Further check the detailed ION memory information of process7. It is found that the memory is mainly occupied by blocks with sizes of 192,512,000 and 48,128,000 bytes Based on the logs generated during the memory growth period and the fact that pixelmap names are set for these buffers, it can be confirmed that the ION leak occurs in ImageEditorCallback.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/jtut_2qlSNmmElJjibEZHg/en-us_image_0000002824005491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C728165C096748AAB57B53E6B565559CA8C5B1A680840CD9F239E25A72B4E18)
4. Determine the location where the pixel map is created based on the pixel map name. Since the capability has been integrated through the setMemoryNameSync API, the location where the pixelmap is created can be quickly located. Check the code to identify the root cause: The handle is not closed after the pixel map is created.

#### Rectification Method

1. When using components such as Image to request the memory for the pixmap, strictly follow the object lifecycle. After the pixmap is no longer needed, directly use APIs such as release or destroy to release it, instead of relying on GC for reclaiming.
2. Preferentially use thumbnails for loading instead of the original images.

#### Suggestions and Summary

For details, see [Optimization Suggestions for ashmem/ION Leaks](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-opt#section12687113513352).

#### Handle Leak – File Handle Leak

#### Overview

In this issue, a typical issue is that a large number of file handles are opened but not closed.

#### Symptom

A handle leak event is reported, which does not affect user experience.

#### Analysis

For details, see [Analyzing Handle Leaks](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-way#section9594173320417).

#### Analysis Procedure

A handle leak is reported for a service. The number of handles of the .so file occupied by **/system/lib** exceeds 5000.

```
time: 2024/07/09 08:32:16
pid: 1386
process: XXX
leaked fd nums: 5022
FdCount	FileDescriptor
*****************************
Leaked fd Top 10:
179	/system/lib64/libinsightintent_common.z.so
179	/system/lib64/platformsdk/libzuri.z.so
179	/system/lib64/platformsdk/libpdfinner.z.so
179	/system/lib64/platformsdk/libwant.z.so
179	/system/lib64/platformsdk/libtokenid_sdk.z.so
179	/system/lib64/chipset-pub-sdk/libcrypto_openssl.z.so
179	/system/lib64/chipset-pub-sdk/libjsoncpp.z.so
179	/system/lib64/libai_datasync_innerapi.z.so
179	/system/lib64/libai_framework_innerapi.z.so
179	/system/lib64/libai_label_detect_innerapi.z.so
Top Dir Type 10:
5012	/system/lib
3	/dev/null
1	/dev/binder
1	/dev/kmsg
1	/dev/tty
1	/sys/kernel/debug/tracing/trace_marker
*****************************
LOGGER_MEMCHECK_FD_STACK_INFO
pid: 1386
get stack time: 2024/07/09 08:42:22
==============================FdTrack Stack==============================
Generated by HiviewDFX @OpenHarmony
==============================Sorted by num==============================
num 1134 bt [/system/lib64/libfdleak_tracker.so+0x20248] [/system/lib/ld-musl-aarch64.so.1+0x144dfc] [/system/lib/ld-musl-aarch64.so.1+0xba5b0] [/system/lib/ld-musl-aarch64.so.1+0xd1ac] [/system/lib/ld-musl-aarch64.so.1+0x7c30] [/system/lib/ld-musl-aarch64.so.1+0x48e8] [/system/lib/ld-musl-aarch64.so.1+0x62bc] [/system/lib64/platformsdk/libsamgr_common.z.so+0xdb88] [/system/lib64/platformsdk/libsamgr_common.z.so+0xde58] 
num 42 bt [/system/lib64/libfdleak_tracker.so+0x20248] [/system/lib/ld-musl-aarch64.so.1+0x144dfc] [/system/lib/ld-musl-aarch64.so.1+0xba5b0] [/system/lib/ld-musl-aarch64.so.1+0xd1ac] [/system/lib/ld-musl-aarch64.so.1+0x7c30] [/system/lib/ld-musl-aarch64.so.1+0x6250] [/system/lib64/platformsdk/libsamgr_common.z.so+0xdb88] [/system/lib64/platformsdk/libsamgr_common.z.so+0xde58] [/system/lib64/platformsdk/libsystem_ability_fwk.z.so+0x127d0] 
num 1 bt [/system/lib64/libfdleak_tracker.so+0x20248] [/system/lib/ld-musl-aarch64.so.1+0x144dfc] [/system/lib64/platformsdk/libfwmark_client.z.so+0x4208] [/system/lib64/chipset-pub-sdk/libhisysevent.z.so+0x13abc] [/system/lib64/chipset-pub-sdk/libhisysevent.z.so+0x13eec] [/system/lib64/chipset-pub-sdk/libhisysevent.z.so+0x7b08] [/system/lib64/platformsdk/libsamgr_common.z.so+0x26c38] [/system/lib64/platformsdk/libsamgr_common.z.so+0x26998] [/system/lib64/platformsdk/libsamgr_common.z.so+0x294ec] 
END
```

Analysis:

1. The number of /system/lib handles exceeds 5000, and the Leaked fd Top 10 shows that all of them are handles of the .so file. Therefore, the possible cause is that the handles obtained by dlopen are not released.
2. According to the call stacks obtained in LOGGER_MEMCHECK_FD_STACK_INFO, during the 10 minutes when the system calls, such as open(), are hooked, the first stack requests the handle for 1134 times. Therefore, the leak is very likely to be caused by this stack.
3. Obtain the symbol table of these .so files (libfdleak_tracker.so is used for maintenance and test and can be ignored) and obtain the call stack using addr2line.
4. The corresponding code invoking sequence is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/4AKQbTPuQMit1HEd3zK3bg/en-us_image_0000002795405506.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=D444B988C9DE2198A0D071F20EBEAB525621C6B9F2517C5C2213F5FB2EF5D2A8)
  The following shows the position of the handle obtained by **dlopen**. The FD has a **saProfile**, and you need to check the time when **saProfile** is released.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/VC4PpgABRGeeODyACS4SDQ/en-us_image_0000002795565446.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BEB746CD2CA3F6724EED151E4455E0CAD331FB4F70281C07663E20599CC54D3)
  Search for the release position of **saProfile**. It is found that FD is released only when the **ParseUtil** object is destructed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/9nISC1Q6Q4ef-k2zhKm7xg/en-us_image_0000002795405512.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A0B2D0D2AD87C97B864576B4B9E338F4D097152688D6AEFF5C342407EE7AADD)
  Locate the caller. It is found that a private variable in a class is defined, but the object of this class is not destructed. As a result, **profileParser_** is not destructed, and FD is not released.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/gAoFCxw_TpyRo6I2lioJTQ/en-us_image_0000002824005485.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=17B20507A7DBE615C85E221B30883163441C2FB542447B32E0085FAA30EE59E0)

#### Rectification Method

Release the **ParseUtil** object in a timely manner or change the private variable to a local variable for release.

#### Suggestions and Summary

For details, see [Optimization Suggestions for Handle Leaks](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-opt#section7375193133214).

#### Thread Leak Case

#### Overview

A typical feature of this kind of issue is that boundary scenarios are not considered. As a result, threads are frequently created.

#### Symptom

A thread leak event is reported, and the app freezes or stops responding.

#### Analysis

For details, see [Analyzing Thread Leaks](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-way#section282262074411).

#### Analysis Procedure

The **network** and **Network File Thread** threads of an app are leaked. The following figure shows the logs captured by the detection mechanism in the O&M state.

```
process: an app
summary: 826
 
Top 10 Thread Name:
309  network
309  Network File Th
......
=================================
```

1. Process/Fault Log Analysis
  According to the fault logs, both **network** and **Network File Thread** occupy 309 threads. The process logs show that the network is disconnected and reconnected repeatedly.
2. Service Code Analysis
  According to the code, each HTTP client creates an independent thread. The process logs track the request and release of the thread.
3. API Call Mismatch
  It is found that the service needs to proactively call **releaseHttpClient** to release the thread, which is not detected by the domain.

#### Rectification Method

When importing an app that uses the URL request capability of **@ohos.net.http**, ensure that the thread is released.

1. The HttpClient.getRequestSize() API checks whether there are any unfinished requests.
2. The HttpClient.releaseHttpClient() API releases the thread.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/m2SLtIkoT5GFvntA3Kz3DA/en-us_image_0000002795405502.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=06A01F2018B5921E82A3566D92E32839DFB11DCBE7E6071045EC80864A2C4946)

#### Suggestions and Summary

For details, see [Optimization Suggestions for Thread Leaks](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-opt#section10137113593613).
