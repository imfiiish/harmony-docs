---
title: "Global Handle Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-memleak-arkts-globalhandle-mode
fileName: bpta-stability-memleak-arkts-globalhandle-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > ArkTS Memory Leak Faults"
updated: "2026-11-23 13:54:09"
---
# Global Handle Memory Leak Faults

#### Overview

This topic describes how to locate ArkTS memory leaks of the global handle type. If the root node of the leaked object is of the **GlobalHandleRoot** type, the leak is of the global handle type.

#### Root Cause

The global handle fault indicates that the root node of the leaked object is an ArkTS object of the **GlobalHandleRoot** type. The global handle in **napi_ref** on the native side holds a strong reference to the ArkTS object, and the garbage collection (GC) mechanism cannot automatically reclaim the memory. As a result, a memory leak of the global handle type occurs.

The core function of the global handle is to prolong the lifecycle of ArkTS objects, ensuring that the GC does not reclaim the objects before they are explicitly released. The main use scenarios are as follows:

1. Extending the object lifecycle: The same ArkTS object can be reused in different native methods, preventing the GC from incorrectly reclaiming the object due to a local handle failure.
2. Asynchronous operations: When a local background thread needs to hold and use an ArkTS object (such as a callback function) for a long time, a global handle must be used to ensure that the object remains valid until the asynchronous operation is complete.
3. Encapsulation and context transfer: The ArkTS object is bound to local resources (such as file handles and network connections) using napi_wrap(), allowing the native code to perform reverse operations on the corresponding ArkTS object through this reference.

#### Typical Leak Scenarios

Global handle memory leaks typically occur when a global handle is created but not released in a timely manner. Classic scenarios include:

1. Unpaired API calls: In system or custom native component APIs, if a global handle is created on the native side to hold an incoming ArkTS object (such as a callback API), a corresponding release API must be provided. If an object is created but not released, the GC cannot reclaim the object and all objects referenced within its closure.
2. Forgotten references in asynchronous tasks: Local code starts an asynchronous task (such as a background thread that runs in a loop) and holds the global handle of an ArkTS callback. If napi_delete_reference() is not called to release the reference when the task is completed or canceled, a leak occurs.
3. Incorrect destruction of encapsulated objects: After napi_wrap() is used to associate an ArkTS object with a local resource, the destruction callback is triggered when the GC reclaims the ArkTS object. If napi_remove_wrap() is not used in this callback to release the corresponding global handle, a leak occurs.

#### Global Handle Problem Analysis

#### Analysis Procedure

If an app crashes due to an ArkTS OOM fault or other memory leak issues, you can analyze the problem as follows:

1. Confirm the leaked object. Check the memory snapshot file based on the memory leak analysis method, locate the leaked object with high memory usage, check its reference chain, and determine the root node whose distance is 1.
2. Determine the fault mode. If the root node is a GlobalHandleRoot object, the leak is caused by the .
3. Confirm the leak scenario. Based on the entire reference chain of the leaked object, confirm the specific leak scenario and further analyze the problem by referring to the usage of the handle leak detection tool.
4. Trace the service code. Based on the tool detection result and the code, locate the position where the global handle is created but not released, and use the corresponding release API to fix the problem.

#### Common Scenarios

Common scenarios where the global handle is incorrectly used are as follows:

1. napi_create_reference() is called to create a strong reference to an ArkTS object, but napi_delete_reference() is not called to delete the reference.
2. napi_wrap() is called to bind a strong reference to an ArkTS object (the last parameter is not null), but napi_remove_wrap() is not called to unbind the reference.
3. napi_acquire_threadsafe_function() is called to increase the reference count of the thread-safe function object, but napi_release_threadsafe_function() is not called to clear the reference count. As a result, global handle memory leaks occur in the thread-safe function.
4. The global handle created by napi_create_promise() holds an ArkTS object, but napi_resolve_deferred() or napi_reject_deferred() is not called to close the response.
5. The timer created by setInterval() holds an ArkTS object, but clearInterval() is not called to delete the timer. In addition, the underlying global handle holds the timer.

#### Keywords

**GlobalHandleRoot**: The C++ code creates a persistent global handle to retain the ArkTS object reference for a long time. In the heap snapshot, the root nodes held by such handles are classified as **GlobalHandleRoot**. You can determine the type of the leaked object based on this information.

#### Fault Case Analysis in the Development State

#### Leaks of ArkTS Objects Held by a Global Handle

**Symptom**

Click the **GlobalHandle memory leak button** of the app four times. When the button is clicked for the fourth time, the remaining memory is insufficient, and the app process crashes due to OOM. The system generates a JS crash log and a .rawheap binary snapshot file.

**Sample Code**

In the code, the **GlobalHandle()** function applies for a 100 MB array object. The arrow function uses this array object and passes it to the custom native API **create_but_no_delreference()**. After the arrow function is passed to the native API, the global handle created by **napi_create_reference()** holds the passed function object, which is not released. This function object is a **GlobalHandleRoot** object. An example is shown as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/MbtZ2LgwSdeU0-f5-rsoLw/en-us_image_0000002823964465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=13FA79A5E5E4062992F9D913E51526F8C4E8565BC59A319C38E87373845BE529)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/ABGcRF9eQPqx1ueEku6gvg/en-us_image_0000002824004449.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=81EE5488FA9B25FC12AE8DD1D80050EAB563890B98485A092E808D5BF46400C8)

**Problem analysis**

1. Obtain the crash log after the app crashes by referring to [OOM Fault Event Subscription Methods](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section844818101813). Check whether the **Reason** field in the crash log is **OutOfMemory**. If so, the app process crash is caused by an OOM fault.

2. Obtain the raw heap snapshot file generated by the OOM by referring to [Obtaining a Memory Snapshot in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section16548548153614), and import the memory snapshot to DevEco Studio for viewing.

3. According to [Memory Leak Analysis Methods in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section1289738624), the memory snapshot contains three array objects that occupy 100 MB of memory, which is the largest memory usage in the snapshot. Check the root node of the array object. If the root node is an anonymous function and the root node type is **GlobalHandleRoot**, the memory leak is caused by the global handle. The following figure shows the memory snapshot.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/bBIoPSybRcSyERWwn_uhmA/en-us_image_0000002824004451.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C4F1CB4C7685D1B9EDFAEE701B0CFA2C5D1D80D1EF0190BBBFF12352928A588)

4. Use [the handle leak detection tool](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section1943877608) to perform further analysis and find the call stack for creating the global handle reference. The following figure shows the call stack obtained by the detection tool.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/Jtwt9d_kRdWdfL3vRhGONg/en-us_image_0000002795564416.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=A75ADA6D7D8A632CA88772A8D81BFB1DE3F7D329C39FDDB3898D4C906C47E369)

5. Analyze the call stack to determine the path where the leaked object was created, and check whether the memory leak occurs based on the service code. By examining the call stack, it is found that **napi_delete_reference()** was not called to properly manage the lifecycle of **napi_ref**, resulting in a memory leak.

**Conclusion and summary**

The reference created by **napi_create_reference()** was not deleted by calling **napi_delete_reference()**. As a result, the arrow function and three 100 MB array objects could not be released, leading to a memory leak.

**Suggestion**

After using **napi_create_reference()** to create a reference to an ArkTS object, call **napi_delete_reference()** to delete the reference in a timely manner to prevent memory leaks. In this example, you can call **napi_delete_reference()** to release **strongRef** before the native API **create_but_no_delreference()** ends to resolve the memory leak issue.

The key to using the global handle is to manage it in pairs and a clear lifecycle. Each call to **napi_create_reference()** must correspond to a specific call point of **napi_delete_reference()**, which is usually placed in the related destruction, cancellation, or termination logic.
