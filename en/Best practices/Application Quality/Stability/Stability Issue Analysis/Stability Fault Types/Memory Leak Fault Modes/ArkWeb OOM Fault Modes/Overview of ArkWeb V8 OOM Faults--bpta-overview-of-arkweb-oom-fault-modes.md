---
title: "Overview of ArkWeb V8 OOM Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkweb-oom-fault-modes
fileName: bpta-overview-of-arkweb-oom-fault-modes
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > ArkWeb OOM Fault Modes"
updated: "2026-11-23 13:54:08"
---
# Overview of ArkWeb V8 OOM Faults

[ArkWeb](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkweb) is a next-generation **Web** component kernel of HarmonyOS. It provides native web service capabilities and aims to make web content a part of HarmonyOS apps, just like using native components. ArkWeb is a HarmonyOS native web container deeply customized based on the Chromium kernel. V8 is one of the core engines used to execute JavaScript code in ArkWeb.

This topic focuses on analyzing and locating Out Of Memory (OOM) issues of the ArkWeb V8 engine. It aims to systematically sort out typical fault scenarios and diagnosis methods, and guide you to establish good memory usage habits during coding. The following describes the details:

- Memory leak faults caused by JS objects being held by the JS side for a long time: The ArkWeb V8 engine uses the garbage collection (GC) mechanism to ensure that the memory occupied by JavaScript objects is released after JavaScript code execution is complete. To deallocate memory in a timely manner during JavaScript code execution, you need to manage the lifecycle of JavaScript objects. This topic analyzes the engine OOM issue caused by high memory usage of JavaScript objects in two scenarios and demonstrates the heap memory characteristics of such cases through heap snapshot files.

#### Introduction to the Heap Memory of the ArkWeb V8 Engine

As the underlying JavaScript engine, the V8 JavaScript engine (V8 for short) divides its memory into several core regions, as listed in the following table.

| Region | Purpose |
| --- | --- |
| Code space | Stores the compiled bytecode and machine code. |
| Heap space | Dynamically allocates objects (core region for memory management). |
| Stack space | Stores function calls and primitive types. |

The heap space stores objects created in the JavaScript source code and is a common area for memory leaks.

#### V8 Heap Memory Management (Generational Model)

V8 heap memory management is based on the generational hypothesis: most objects have short lifecycles. Based on this assumption, the heap memory is divided into the young generation and the old generation.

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

V8 triggers garbage collection (GC) when specific conditions are met. GC reclaims JS objects whose lifecycle has ended and deallocates memory. The deallocated memory will be used for the next object allocation. GC also transfers JS objects whose lifecycle does not end to the old generation to reduce memory fragments.

V8 provides parameters and configurations for adjusting GC, allowing for aggressive optimization of memory and performance based on service requirements.

#### V8 OOM

When the old generation reaches its capacity limit, an OOM issue is triggered.

To address such memory issues, the heap export technology is typically used to obtain heap memory snapshots, helping you view the heap memory usage during OOM and locate the OOM issue.

#### Heap Memory Snapshot

ArkWeb provides the following methods for exporting and debugging heap memory:

1. Run the hdc shell command to access the mobile phone.
2. Run the app and run the ps -ef | grep {app bundle name} command on the mobile phone to obtain the PID of the Render process (Render PID for short).
3. Run the hidumper --mem-heap --arkweb-js {Render PID} command to export a heap memory snapshot in Heap Snapshot or Raw Heap format.
4. Add breakpoints to the JS code and use hidumper to obtain accurate runtime heap memory information. For details, see Debugging Frontend Pages by Using DevTools.
