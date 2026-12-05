---
title: "VMRoot Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-memleak-arkts-vmroot-mode
fileName: bpta-stability-memleak-arkts-vmroot-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > ArkTS Memory Leak Faults"
updated: "2026-11-23 13:54:17"
---
# VMRoot Memory Leak Faults

#### Overview

This topic describes how to locate ArkTS memory leaks of the VM root type. If the root node of the leaked object is of the **VMRoot** type, the leak is of the VM root type.

#### Root Cause

The VM root node created on the system side holds the ArkTS objects created by the app in the process. The ArkTS engine manages this type of root node, and the garbage collection (GC) mechanism cannot reclaim the corresponding memory, causing memory leaks. The issue occurs in the following scenarios:

- Held by SourceTextModule: If a module variable (such as an object exported using export) holds an ArkTS object and the object cannot be released, a memory leak occurs due to being held by SourceTextModule.
- Held by GlobalObject: If a global variable (such as an object mounted to globalThis) holds an ArkTS object and the object cannot be released, a memory leak occurs due to being held by GlobalObject.

#### Problem Analysis

#### Analysis Procedure

Check the memory snapshot file based on the memory leak analysis method:

1. Confirm the leaked object. Locate the leaked object with high memory usage, check its reference chain, and find the root node whose distance is 1.
2. Determine the fault mode. If the root node is a SourceTextModule object, the leak is caused because the object is held by a module variable. If the root node is a GlobalEnv or GlobalObject object, the leak is caused because the object is held by a global variable.
3. Sort out the reference chain. If the root node is of the VM root type, the held object cannot be released. Check whether the node ID (the number following the at sign (@) in the object in the snapshot) of each object in the reference chain changes. If the node ID changes, the object is repeatedly created.
4. Trace the service code: Based on the code analysis, try to disconnect the reference relationship between the repeatedly created object and the reused object to release the repeatedly created object.

#### Module-Level Object Leaks

When an app is running, if you use **export** to expose an object, the **ArkInternalArray** object named **NameDictionary** on the system side directly holds the object. Since **NameDictionary** is an attribute of **SourceTextModule** on the system side, the object exported using **export** cannot be released.

The system creates **SourceTextModule** to manage module-level objects. The lifecycle of each **SourceTextModule** is global, and each **SourceTextModule** corresponds to a .ts file. The key attributes are as follows:

- EcmaModuleRecordName: records the name of the file where the object exported using export is located.
- EcmaModuleFileName: records the name of the .abc file where the object is located.
- NameDictionary: records the set of variable values exported using export at runtime.
- LocalExportEntries: records the export declaration during .abc file compilation.

The following figure shows the attributes of **SourceTextModule** in the memory snapshot.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/JlB8F9_zRMOQtjrgaB8d6Q/en-us_image_0000002823964635.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBDCC32A28E9919A3570FC55512F431CDBA095B8AB888B49FAD4FB83358DB24C)

The common scenarios of memory leaks caused by **export** are as follows:

1. Directly exporting collection objects: Collection objects such as array, map, and list are directly exported and cannot be released. If objects are added to the collection without being removed, the memory leak will continue to grow.
2. Indirectly referencing collection objects: Module-level objects indirectly reference collection objects such as array, map, and list (mult-layer references may exist). If objects are added to the collection without being removed, the memory leak will continue to grow.
3. Unlimited accumulation of objects: In terms of app design, a large number of objects are retained at the module level without any restrictions on their quantity or size, and no timeout release mechanism is implemented.

#### Global Objects Leaks

The root cause of global object leaks is that **GlobalEnv** or **GlobalObject** directly or indirectly holds a large number of ArkTS objects, which cannot be released by the GC mechanism.

In the heap snapshot, **GlobalEnv** is an independent heap object and exists as the root node, while **GlobalObject** is a member of **GlobalEnv**. In the memory snapshot, **globalThis** and **GlobalObject** usually point to the same object. Therefore, when **globalThis** is used to mount an object, **GlobalObject** holds the object in the memory snapshot.

Common scenarios where memory leaks occur due to **GlobalEnv** or **GlobalObject** are as follows:

1. Directly holding collection objects: GlobalEnv or GlobalObject directly holds collection objects such as array, map, and list, which cannot be released. Objects are added to the collection without being removed. As a result, the memory leak continues to grow.
2. Indirectly holding collection objects: GlobalEnv or GlobalObject indirectly holds collection objects such as array, map, and list (mult-layer references may exist). Objects are added to the collection without being removed. As a result, the memory leak continues to grow.
3. Unnecessary globalization: After an object is set as a global object, other modules do not use the object. As a result, unnecessary objects become global objects, causing unnecessary memory usage by these objects.
4. Lack of restriction logic: During app design, a large number of objects are retained in global objects without any restrictions on their quantity or size, and no timeout release mechanism is implemented.

#### Keywords

Find the following keywords in the heap snapshot file:

- SourceTextModule: The system creates SourceTextModule to manage module-level objects. When a heap snapshot is generated, module-level objects are held by SourceTextModule. You can determine the type of the leaked object based on this information.
- GlobalObject: The system creates GlobalObject to manage global objects. When a heap snapshot is generated, global objects are held by GlobalObject. You can determine the type of the leaked object based on this information.

#### Fault Case Analysis in the O&M State

#### Cases of Module-Level Object Leaks

**Symptom**

Click the **SourceTextModule memory leak** button of the app, the app process crashes due to OOM. The system generates a JS crash log and a .rawheap binary snapshot file.

**Sample Code**

In the code, the **ModuleHoldMain()** function applies for a 300 MB object and stores it in the **baseArray**. **baseArray** is an export object. After clicking the button, call the **ModuleHoldMain()** function to apply for 300 MB of memory to trigger an OOM crash. The code is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/i2SrNnctQEazLfMTIAKREA/en-us_image_0000002795404640.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F2BC3CC5A0954ACA9F02C3FBC66C0B111F4E893DF9570E5B2681948D7299337)

**Problem analysis**

1. Obtain the crash log after the app crashes by referring to [OOM Fault Event Subscription Methods](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section844818101813). Check whether the **Reason** field in the crash log is **OutOfMemory**. If so, the app process crash is caused by an OOM fault.

2. Obtain the raw heap snapshot file generated by the OOM by referring to [Obtaining a Memory Snapshot in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section16548548153614), and import the snapshot to DevEco Studio for viewing. According to the snapshot file, the JS array object whose node ID is 154217 is stored in the JS array whose node ID is 49439. The root node of the JS array object is **SourceTextModule**, which cannot be released. The following figure shows the memory snapshot.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/L8oF7-ZzTYCiih0534zNkA/en-us_image_0000002795564582.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=8599CB3006086F86444D7F3EE6B5061533E3E92B1491C6084839049D1401FDC4)

3. Analyze the reference chain. It is found that the JS array object whose node ID is 49439 is not repeatedly created. However, other JS array objects stored in the JS array are repeatedly created. Therefore, the reference relationship between these objects needs to be proactively disconnected.

**Conclusion and summary**

The exported **baseArray** held by the **SourceTextModule** cannot be automatically released. However, the array stores a large number of other arrays, which occupy a large amount of memory. You need to proactively clear other objects stored in the **baseArray** to clear the leaked memory.

**Suggestion**

After the export function is used on the app side, the exported objects cannot be automatically released, and the objects indirectly held by the exported objects cannot be collected using the GC mechanism. This may cause memory leaks. The current solution is to manually disconnect the reference relationship between the exported objects and other objects.

The primary basis for disconnecting reference relationships is to disconnect the reference relationship between repeatedly created objects and reused objects. Reuse objects that are not repeatedly created and can be retained. Repeatedly created objects should be released as much as possible. Based on the preceding case, you can retain the **baseArray**and release the large number of array objects stored in the **baseArray**.

**Recommendations for addressing other module-level object leaks**

1. If the exported object directly or indirectly holds the collection object, release the object stored in the collection object in a timely manner.

2. If the app is designed to retain a large number of objects at the module level, you are advised to limit the number or size of the objects and implement scheduled deletion logic.

#### Cases of Global Objects Leaks

**Symptom**

Click the **globalEnv memory leak** button of the app, the app process crashes due to OOM. The system generates a JS crash log and a .rawheap binary snapshot file.

**Sample Code**

In the code, the **GlobalHoldMain()** function applies for a 300 MB object and stores it in the **globalArray**, which is mounted to **globalThis**. After clicking the button, call the **GlobalHoldMain()** function to apply for 300 MB of memory to trigger an OOM crash. The code is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/oTsYvNUGQROkNRZhce_6ng/en-us_image_0000002795404642.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F1B6AB09472B353DA2AE65AB9812B13C022CD284CCF3A6CBCAF96885B7B6B82)

**Problem analysis**

1. Obtain the crash log after the app crashes by referring to [OOM Fault Event Subscription Methods](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section844818101813). Check whether the **Reason** field in the crash log is **OutOfMemory**. If so, the app process crash is caused by an OOM fault.

2. Obtain the raw heap snapshot file generated by the OOM by referring to [Obtaining a Memory Snapshot in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section16548548153614), and import the snapshot to DevEco Studio for viewing. In the snapshot file, a **JSArray** object with high memory usage is found. The root node of the **JSArray** object is **GlobalObject**, which cannot be released. The holding relationship is **globalArray**, indicating that the name of the **JSArray** object is **globalArray**. The following figure shows the memory snapshot.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/8XDSLtjjQLm0wuStH2avBw/en-us_image_0000002823964633.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C44D7302764D738F1856D9EF87A98D3C440271CB8E89A602B42F167A57D6EBB8)

3. Check the reference chain. It is found that the **JSArray** object with the global object node ID of 1969 is not repeatedly created. However, other **JSArray** objects stored in the **JSArray** object are repeatedly created. Consequently, the reference relationship between these objects must be disconnected.

**Conclusion and summary**

The **GlobalObject** ultimately holds the **globalArray**. Newly created objects are stored in this global array and cannot be automatically released. A large number of objects cannot be released. You need to proactively clear other objects stored in the **globalArray** to clear the leaked memory.

**Suggestion**

After an object is set to a global object on the app side, the global object cannot be proactively released, and the objects indirectly held by the global object cannot be reclaimed through GC. This may cause memory leaks. The current solution is to manually disconnect the reference relationship between the global objects and other objects.

The primary basis for disconnecting reference relationships is to disconnect the reference relationship between repeatedly created objects and reused objects. Reuse objects that are not repeatedly created and can be retained. Repeatedly created objects should be released as much as possible. As shown in the preceding case, you can retain **globalArray** and release the large number of array objects stored in **globalArray**.

**Recommendations for addressing other global object leaks**

1. If **GlobalEnv** or **GlobalObject** directly or indirectly holds a collection object, release the object stored in the collection object in a timely manner.

2. If a global object is held by **GlobalEnv** or **GlobalObject** and used only in the current module, you are advised not to save it globally to avoid unnecessary long-term holding.

3. If the app is designed to retain a large number of global objects, you are advised to limit the number or size of the objects and implement scheduled deletion logic.
