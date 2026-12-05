---
title: "Overview of JSVM OOM Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-jsvm-oom-fault-modes
fileName: bpta-overview-of-jsvm-oom-fault-modes
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > JSVM OOM Fault Modes"
updated: "2026-11-23 13:54:08"
---
# Overview of JSVM OOM Faults

HarmonyOS JSVM-API (for details, see [JSVM-API Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jsvm-introduction)) provides a set of stable APIs based on the criterion JS engine. These APIs support key functions such as creating and destroying engines, executing JS code, and interacting between JS and C++. The JS code that is dynamically loaded can be directly executed during app running. With JSVM-API, you can also use C/C++ to implement core functionalities that demand high performance or closely rely on underlying system invocation, register C++ methods in JS code, and directly call the JS code to improve the execution speed.

This chapter provides articles on analyzing and locating JS engine out of memory (OOM) issues that occur during the use of JSVM-API. The aim is to systematically sort out typical fault scenarios and diagnosis methods, and guide you to establish good memory usage habits during coding. There are two articles:

- Memory leak faults caused by JS objects being held by the native side: JSVM-API allows you to manage the lifecycle of JS objects by creating references and scopes. These APIs must be used properly to avoid high memory peaks during app running. This topic describes five scenarios where JSVM-API is incorrectly used, analyzes the issue of delayed memory release caused by JS objects being referenced by the native side, and demonstrates the heap memory characteristics of these scenarios through heap snapshot files.
- Memory leak faults caused by JS objects being held by the JS side for a long time: The JS engine uses the garbage collection (GC) mechanism to ensure that the memory occupied by JavaScript objects is released after JavaScript code execution is complete. To deallocate memory in a timely manner during JavaScript code execution, you need to manage the lifecycle of JavaScript objects. This topic analyzes the engine OOM issue caused by high memory usage of JavaScript objects in two scenarios and demonstrates the heap memory characteristics of such cases through heap snapshot files.

#### Introduction to the Heap Memory of the JSVM-API JS Engine

JSVM-API introduces the open-source project V8 JavaScript engine (V8 for short) as the underlying JavaScript engine. Its memory is divided into multiple core regions, as listed in the following table.

| Region | Purpose |
| --- | --- |
| Code space | Stores the compiled bytecode and machine code. |
| Heap space | Dynamically allocates objects (core region for memory management). |
| Stack space | Stores function calls and primitive types. |

The heap space stores objects created in the JavaScript source code and is a common area for memory leaks.

#### V8 Heap Memory Management (Generational Model)

V8 heap memory management is based on the generational hypothesis: most objects have short lifecycles. Based on this hypothesis, the heap memory is divided into two regions: the young generation and the old generation.

**New Space/Young Generation**

- Functionality: stores newly created objects.
- Capacity: about 1 MB to 8 MB by default.
- Characteristics: The expected object lifecycle is short, and garbage collection is frequent and fast.
- Internal structure: divided into two equal halves (From-Space and To-Space). At any given time, only one half is in use, and the other half is used to temporarily store live objects.

**Old Space/Old Generation**

- Functionality: stores objects that survive multiple GCs.
- Capacity: about 1.4 GB by default.
- Characteristics: The object has a long lifetime, the GC frequency is low, but the resource consumption is high.
- Sub-region division: The old generation is further divided into multiple spaces. For example, the Old Pointer Space stores objects that contain pointers, the Old Data Space stores objects that contain only raw data, the Large Object Space stores large objects whose size exceeds 1 MB, the Code Space stores code after JIT compilation, and the Map Space stores object layout structure information.

#### Garbage Collection Algorithm

V8 triggers garbage collection when specific conditions are met. It reclaims JavaScript objects whose lifecycle has ended, deallocates memory for future allocation, and transfers JavaScript objects whose lifecycle has not ended to the old generation to reduce memory fragmentation.

V8 provides parameters and configurations for adjusting GC, allowing for aggressive optimization of memory or performance based on service requirements.

#### OOM

When the old generation reaches its capacity limit, an OOM issue occurs.

To address such memory issues, the heap export technology is typically used to export heap memory snapshots, allowing you to view the heap memory usage during the OOM issue and facilitating OOM issue locating.

#### Heap Memory Snapshot

Snapshot formats:

**heapsnapshot**: JS heap memory snapshot format of the industry criterion. It can be directly imported to Chrome DevTools for visualized analysis.

**rawheap**: introduced by HarmonyOS to address the issue that it takes a long time to export a heapsnapshot file. You can use [js-rawheap-translator](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/js-rawheap-translator) to parse the file into a heapsnapshot file.

To export a JSVM heap memory snapshot, perform the following steps:

1. Use JSVM-API OH_JSVM_TakeHeapSnapshot() to export memory snapshots in heapsnapshot format. For details, see Using Heap Snapshot APIs.
2. Use JSVM-API OH_JSVM_TakeRawHeapSnapshot() to export memory snapshots in rawheap format. For details, see Using JSVM-API to Obtain Heap Snapshots and Monitor Heap Memory Thresholds.
3. Run the hidumper --jsvm pid [--raw] command to export the memory snapshot. For details, see Querying VM Heap Memory. In the command, --jsvm indicates that the jsvm heap dump is performed, pid indicates the app process ID, and --raw is an optional parameter indicating that the file is exported in rawheap format. If this option is used, you can use js-rawheap-translator to convert the rawheap file to a heapsnapshot file. If this option is not used, the heapsnapshot file is exported by default.

Heap memory snapshot analysis method:

After obtaining the heapsnapshot file, import it to the Chrome browser DevTools for visualized analysis by referring to [Analyzing Web Page Memory Using DevTools](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-jsvm-about-analyze-memory-usage).
