---
title: "Overview of ArkTS Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview
fileName: bpta-overview-of-arkts-memory-leaks-overview
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > ArkTS Memory Leak Faults"
updated: "2026-11-23 13:54:06"
---
# Overview of ArkTS Memory Leak Faults

#### Overview

This topic systematically introduces the out of memory (OOM) scenarios and memory leak analysis methods in ArkTS app development, covering core concepts, principles of memory snapshot tools, and usage tips. This topic provides approaches for analyzing and locating ArkTS OOM problems. It aims to systematically sort out typical fault scenarios and analysis methods, and guide you to establish good memory usage habits during coding. The following describes the details:

- Global Handle Memory Leak Faults: ArkTS allows you to manage ArkTS objects on the native side by using GlobalHandle references such as napi_ref. You need to properly use GlobalHandle references to avoid memory leaks caused by lifecycle management errors. This topic lists five scenarios of GlobalHandle root node leaks, describes the analysis procedure, and provides corresponding cases.
- Local Handle Memory Leak Faults: ArkTS allows you to manage ArkTS objects through the LocalHandle scope created by calling napi_open_handle_scope() on the native side and access objects through napi_value. You need to properly use napi_open_handle_scope() and napi_close_handle_scope() to manage the object lifecycle to avoid leaks caused by management errors. This topic describes four common methods for creating LocalHandle objects, the analysis procedure, and provides corresponding cases.
- VMRoot Memory Leak Faults: The ArkTS side creates VMRoot objects such as SourceTextModule or GlobalEnv in the VM memory heap for object management. This topic describes memory leaks of module-level objects managed by SourceTextModule and global objects managed by GlobalEnv, the analysis procedure, and corresponding cases.
- OOM Faults Caused by Ultra-Large Object Allocation: If you request an ultra-large memory object at a time, memory overflow may still occur even if the lifecycle management is proper because the memory heap upper limit is exceeded. This topic describes the scenario where an ArkTS OOM fault occurs due to a one-time request for ultra-large memory, the analysis procedure, and corresponding cases.

#### ArkTS Memory Concepts

In a HarmonyOS app process, a shared heap and multiple local heaps form a memory heap. Each ArkTS thread has an independent local heap for storing private objects of the thread. All ArkTS threads have a shared heap for storing public data that is accessed across threads. This design ensures thread isolation while improving memory utilization.

ArkVM uses the mark-sweep/compression algorithm for [garbage collection (GC)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gc-introduction), efficiently reclaiming memory that is no longer in use. The marking phase of GC is based on the reachability analysis algorithm. It starts from the GC root (the node whose **distance** is **1** in the snapshot memory) and marks all objects that are reachable from the GC root as alive. In the cleanup phase, the GC scans the entire memory heap, considers objects that are not marked as alive as eligible for reclamation, and releases the memory space occupied by these objects. Through this mechanism, the VM can automatically manage the lifecycle of ArkTS objects.

In actual development, the allocated ArkTS memory cannot be properly freed after the service ends, which is known as memory leaks. The memory space is continuously occupied due to memory leaks, causing the remaining memory to decrease. As a result, subsequent service allocation requirements cannot be met, and ArkTS OOM may be triggered. OOM refers to the abnormal state where an app process cannot run properly due to heap memory shortage, often resulting in unexpected crashes triggered by heap exhaustion during runtime.

Understanding these concepts is the prerequisite for locating and resolving memory issues. You need to master the memory heap structure, GC working principles, and the causal relationship between memory leaks and OOM. This knowledge enables you to effectively prevent and troubleshoot memory errors during actual development, ensuring smooth and stable app performance.

#### ArkTS Root Node Types

ArkTS supports multiple GC root types. By analyzing the root types, you can determine why the VM cannot reclaim objects, facilitating memory analysis and optimization. The main GC root types are as follows:

1. VMRoot: module-level root node created by the VM, including SourceTextModule and GlobalEnv. This type of root node is managed by the VM and does not need to be manually released. However, the objects referenced by this type of root node need to be released through the disconnect reference chain.
2. LocalHandleRoot/GlobalHandleRoot: A handle is essentially a strong reference of the native code to an ArkTS object, which prevents the GC from reclaiming the ArkTS object in advance. This type of root node is involved only when the code involves native interaction. Handles are classified into local handles (LocalHandle) and global handles (GlobalHandle):
  - LocalHandle (napi_value): a reference created during native code execution that has a limited scope and is managed by napi_handle_scope.
  - GlobalHandle (napi_ref): a strong reference with a lifecycle managed by the developer. This lifecycle is persistent. If a memory leak occurs, check whether the app releases napi_ref in a timely manner through the corresponding API.
  For details about scope and lifecycle management, see [Performing Lifecycle Management Using Node-API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-life-cycle).
3. FrameRoot: the root node of the stack frame, indicating that the object is created on the stack or held by related objects on the stack. When a function is called and its scope is not exited, both the local variables and the function input parameters are considered as root nodes of the FrameRoot type. You do not need to pay special attention to this type of nodes because they are marked as unreachable when the stack is expanded. The GC reclaims the nodes and the memory will be freed.

For details about the ArkTS VM memory heap model and GC process, see [Analyzing ArkTS/JS Memory](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkts-js-memory-analysis).

#### ArkTS Memory Heap OOM Concepts

Based on the ArkTS VM memory heap model, each heap and space have an independent memory upper limit. During the running of HarmonyOS apps, if the ArkTS object fails to be allocated due to insufficient ArkTS memory, the app process triggers GC. After GC, if the ArkTS object still cannot be allocated due to insufficient remaining memory, OOM occurs, causing the process to crash. Therefore, you need to pay attention to the memory upper limits of each memory heap and its internal space.

#### Upper Limit of the VM Memory Heap Size

| Memory Heap | Memory Upper Limit |
| --- | --- |
| LocalHeap | 448 MB for the main thread and 768 MB for child threads (worker/taskpool) |
| SharedHeap | 778 MB |
| TotalHeap | 1.5 GB |

#### Upper Limit of the Internal Space Size of the Memory Heap

**Local heap**: By default, when an OOM occurs, the local heap of the thread triggering OOM is captured. The following table lists the upper limit of the space memory of the local heap.

| Memory Heap | Memory Space | Memory Upper Limit |
| --- | --- | --- |
| Main thread LocalHeap | OldSpace+HugeSpace | About 350 MB |
| NonMovableSpace | About 64 MB |  |
| Child thread LocalHeap | OldSpace+HugeSpace | About 687 MB |
| NonMovableSpace | About 64 MB |  |

**Shared heap**: By default, when an OOM error is triggered, the shared heap objects of the thread causing the OOM are sampled. Developers must configure the process-level heap snapshots as needed. The following table lists the upper limit of the space memory of the shared heap.

| Memory Heap | Memory Space | Memory Upper Limit |
| --- | --- | --- |
| SharedHeap | SharedOldSpace | About 350 MB |
| SharedHugeSpace | About 350 MB |  |
| SharedNonMovableSpace | About 64 MB |  |

When the usage of **SharedOldSpace** reaches its upper limit and the remaining space of **SharedHugeSpace** is greater than 100 MB, **SharedOldSpace** can borrow memory from **SharedHugeSpace**. In extreme cases, the upper limit of **SharedOldSpace** can reach 600 MB.

For details about the internal structure of the [local heap structure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gc-introduction#localheap-structure) and [shared heap structure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gc-introduction#shared-heap-structure).

The snapshot shows that the SharedHeap stores various object types, including **string**, **method**, **JSSharedObject**, **SharedArray**, **SharedMap**, **SharedSet**, **SharedArrayBuffer**, and the service objects created using **sendable** in the code. If an object's prototype is one of the preceding basic types, the object is stored in the SharedHeap.

#### Principles of Snapshot Memory Detection

When the Ark VM is running, it exports all ArkTS objects stored in the VM's memory heap and generates a structured data file. This structured data file is snapshot. Currently, the system supports thread-level and process-level memory snapshots.

#### Memory Snapshot Types

**Thread-level memory snapshot**: includes all ArkTS objects associated with the thread that triggered the OOM, encompassing both the LocalHeap objects of the thread and any objects in the SharedHeap that have reference relationships with it.

When the SharedHeap overflows, the thread that triggers the OOM may not be the one with the most severe memory leak, and the SharedHeap object information in the thread-level snapshot may be incomplete. In such scenarios, you need to capture a process-level snapshot.

**Process-level memory snapshot**: includes all ArkTS objects of the entire process. For details about how to export a process-level snapshot, see [Obtaining a Memory Snapshot in the Development State](#section9836115155612).

#### Memory Snapshot Formats

**heapsnapshot**: JS heap memory snapshot format of the industry standard. It can be directly imported to DevEco Studio for visualized analysis.

**rawheap**: introduced by HarmonyOS to address the issue that it takes a long time to export a heapsnapshot file. When an ArkTS memory OOM occurs in an app, a .rawheap binary file is automatically generated. You can use the [rawheap-translator tool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/rawheap-translator) to parse the file into a heapsnapshot file. DevEco Studio also allows you to directly import a rawheap file.

#### Obtaining a Memory Snapshot in the Development State

**1. Obtaining a snapshot upon an OOM error.**

In the case of an ArkTS OOM error, the system automatically generates a .rawheap snapshot file. In the development state, you can run the hdc command to obtain the snapshot from the device. In the O&M state, see [OOM Fault Event Subscription Methods](#section844818101813).

**2. Obtain a snapshot using DevEco Studio.**

You can use the Profiler-Snapshot function in DevEco Studio to generate a memory snapshot file. For details, see [Basic Operations with Memory Snapshot Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-snapshot-basic-operations).

**3. Obtain a snapshot using the hidumper command line tool.**

You can [query the VM heap memory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidumper#querying-vm-heap-memory) and run the **hidumper --mem-jsheap pid [-T tid] [--raw]** command to export the memory snapshot. In the command, **--mem-jsheap** indicates that the ArkTS heap dump is performed, **pid** indicates the app process ID, **-T tid** specifies the thread in the process, and **--raw** indicates that the .rawheap file is exported.

**4. Obtain a process-level snapshot.**

Run the **hidumper --mem-jsheap pid --raw --single** command to obtain the process-level .rawheap snapshot file of the specified process.

#### Obtaining a Memory Snapshot in the O&M State

**1. Obtain a snapshot using the hidebug API.**

You can call the [hidebug.dumpJsHeapData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug#hidebugdumpjsheapdata9) API to export the heap snapshot file or call the [hidebug.dumpJsRawHeapData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug#hidebugdumpjsrawheapdata24) API to export the .rawheap file.

**2. Obtain a snapshot using the jsLeakWatcher API.**

You can call the [ohos.hiviewdfx.jsLeakWatcher()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-jsleakwatcher) API to export the heap snapshot or .rawheap file.

**3. Obtain a snapshot by subscribing to fault events.**

You can obtain the crash log or .rawheap file by [OOM Fault Event Subscription Methods](#section844818101813).

**4. Obtain a process-level snapshot.**

You can call the [hidebug.setProcDumpInSharedOOM()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug#hidebugsetprocdumpinsharedoom24) API to enable the process-level snapshot function. After the function is enabled, the process-level .rawheap snapshot file is automatically generated upon shared heap OOM.

#### Analyzing Memory Leaks in the Development State

#### Recording Tools in the Development State

When memory optimization is required or suspected memory leaks need to be checked, you can use DevEco Studio and the hidumper command line tool to [query the VM heap memory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidumper#querying-vm-heap-memory) and export memory snapshots for analysis.

#### Memory Leak Analysis Methods in the Development State

**1. Verify the leaked objects.**

Open the memory snapshot file in DevEco Studio, sort the memory objects by retained size in descending order, and pay attention the service objects that occupy a large amount of memory. You can use the clustering function to identify the main leaked objects. In addition, you can capture two snapshots for the same app process in the same scenario and compare them to accurately locate memory changes.

**2. Identify the fault pattern of the leaked objects.**

Locate the reference root node (whose **distance** is **1**) of the leaked object and check its root type to determine the fault pattern.

**How to view the GC root types in a memory snapshot**

In the memory snapshot, the virtual node handle contains information about four types of **RootType** virtual nodes, which correspond to four types of [ArkTS root nodes](#section14558183832315). The **RootType** virtual nodes represent only the root nodes. The **RootType** virtual node that holds the root node represents the root type. Among the four types of **RootType** virtual nodes, **LocalHandleRoot** and **GlobalHandleRoot** can be checked in memory snapshots of API version 24 and later, while **VMRoot** and **FrameRoot** can be checked in memory snapshots of API version 26 and later. The following figure shows the four types of RootType virtual nodes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/ZMXiCS_IR7aByfx94YMvlA/en-us_image_0000002823964365.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=619D9C67E826E22A7175291C62C9CCBB522893013FDA780E3CDE87DDF5B220A7)

**3. Further confirm the root cause or the call stack of the leak.**

If the root node of the leaked object is of the VMRoot type, check whether the object in the reference chain is repeatedly created. You can release the leaked object by disconnecting the reference chain based on the service. For details, see [ArkTS Memory Leakage Cases and FAQs](https://developer.huawei.com/consumer/en/forum/topic/0208195932431565320?fid=0109140870620153026).

If the root node type of the leaked object is **LocalHandleRoot** or **GlobalHandleRoot**, you can use the **HandleRoot** leak detection tool to confirm the hybrid stack that holds the leaked object.

#### How to Use the Handle Leak Detection Tool

1. In DevEco Studio, you can use the handle leak detection tool in the **Allocation** template of **Profiler**. By recording a leak scenario, you can obtain the call stack information corresponding to the leaked snapshot object, which helps accurately locate the call relationship of the leaked object in the code. To configure the leak detection tool, perform the following steps:

1. Open the **Profiler** component in DevEco Studio and create an **Allocation** template, as shown in area 1 in the following figure.
2. In the filter lane, add the ArkTS snapshot lane shown in area 2.
3. Click area 3 to set the recording configuration items.
4. In the settings, disable the statistics mode, enable the asynchronous stack recording, and select a local handle or global handle, as shown in area 4.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/H_3dxXpoTJeFopdTto4fYw/en-us_image_0000002795404376.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF62570BE1DB4AF18951ED313179A66EB9A01B9E88D1183F0C620C5768B3964E)

2. Start recording the allocation session and perform operations on the app in the memory leak scenario.

3. When the app operation is complete, stop the recording. Upon completion of the allocation recording, the memory snapshot will be captured simultaneously. To analyze handle leaks using the tool, perform the following steps:

1. Click area 1 to view the ArkTS snapshot lane.
2. Analyze the memory snapshot result using [the memory leak analysis method in the development state](#section12155162055917), and click the root node of the leaked object, as shown in area 2.
3. Click **Native List** in area 3 to view the call stack for ArkTS object memory allocation. Double-click a call stack in **Native List** to go to the corresponding complete call stack in area 4.
4. In area 4, **Category** indicates the call stack type. The global handle is marked with **Native(G)**, and the local handle is marked with **Native(L)**.
5. Select **ArkTS Object List** in area 5 to view the ArkTS objects allocated by the call stack. Click the corresponding button to go to the corresponding ArkTS object in the memory snapshot in area 2.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/xhYbdYC0T525ii8Kc0qZvg/en-us_image_0000002823964363.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2D8BC8927B11016381972B69E6676B91D1DC5DA91AAF3C306D57DE21AEEAB86)

#### Analyzing Memory Leaks in the O&M State

#### OOM Fault Event Subscription Methods

1. Subscribing to Crash Events: Registers a callback for the hiAppEvent.event.APP_CRASH event. This callback cannot directly determine whether an OOM error occurs. You need to parse the external_log file to obtain the jscrash log and determine the cause of the process crash.
2. Subscribing to Resource Leak Events: Registers a callback for the hiAppEvent.event.RESOURCE_OVERLIMIT event. If the value of the resource_type field is js_heap, an OOM error occurs. You can obtain the OOM snapshot (.rawheap file) from the external_log file.

#### OOM Fault Log Specifications

**jscrash Logs**

Crash logs are generated upon an OOM error. Pay attention to the key fields in the [log specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jscrash-guidelines#log-specifications). In the log, **Error name** displays the fault type. If the fault type is OOM, **Error name** is **OutOfMemoryError**. **Error message** displays the error information, including the size of the memory that caused the crash and the type of the heap that caused the crash. **Stacktrace** indicates the fault stack information that caused the crash. The following figure shows an example of a crash log.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/6sFmhW8SQJ-yyXWxVGneQA/en-us_image_0000002795404378.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFF3A520EFDB42E0523E78FDE4B17AAA0CA8E2D23B1887C1789584B9778C24D8)

**.rawheap file**

After OOM is triggered, you can obtain the binary .rawheap file from the **/data/log/reliability/resource_leak/memory_leak** directory. The parsing method is as follows:

1. Tool conversion: Use the rawheap-translator tool to parse the .rawheap file into the heapsnapshot format.
2. Direct import: In the Profiler module of DevEco Studio, use the importing memory snapshot files offline function to directly open the .rawheap file.

#### Memory Leak Analysis Methods in the O&M State

**1. Verify the leaked objects.**

Open the memory snapshot file in DevEco Studio, sort the memory objects by retained size in descending order, and pay attention the service objects that occupy a large amount of memory. You can use clustering to identify the leaked objects that occupy a large amount of memory.

**2. Identify the fault pattern of the leaked objects.**

Locate the reference root node (whose **distance** is **1**) of the leaked object and check its root type to determine the fault pattern. Find the related service logic and scenarios based on the name, attribute name, and file name of the leaked object.

**3. Further confirm the root cause or the call stack of the leak.**

Find the related service logic and scenarios based on the name, attribute name, and file name of the leaked object by referring to the corresponding fault pattern document. If the service logic and scenario of the memory leak can be confirmed, try to reproduce the scenario and analyze the process in the development state.

For details, see [Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkts-js-memory-analysis#section3880144118139) for analyzing ArkTS/JS memory.
