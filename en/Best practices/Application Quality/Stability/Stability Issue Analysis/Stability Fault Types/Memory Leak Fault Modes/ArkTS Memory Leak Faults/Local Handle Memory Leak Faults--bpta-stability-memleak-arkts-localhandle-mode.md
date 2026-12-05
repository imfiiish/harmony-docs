---
title: "Local Handle Memory Leak Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-memleak-arkts-localhandle-mode
fileName: bpta-stability-memleak-arkts-localhandle-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > ArkTS Memory Leak Faults"
updated: "2026-11-23 13:54:15"
---
# Local Handle Memory Leak Faults

#### Overview

This topic describes how to locate ArkTS memory leaks of the local handle type. If the root node of the leaked object is of the **LocalHandleRoot** type, the leak is of the local handle type.

#### Root Cause

The root node of the leaked object of the local handle type in the memory snapshot is classified as **LocalHandleRoot**. The local handle in **napi_value** on the native side holds a strong reference to the ArkTS object, and the garbage collection (GC) mechanism cannot automatically reclaim the memory.

The core function of the local handle is to manage the lifecycle of temporary objects, ensuring that the objects remain valid during method execution. The main use scenarios are as follows:

1. Temporary operation of parameters: When ArkTS calls a native method and passes an object parameter, the native code temporarily holds the parameter through the local handle to ensure that the GC does not collect the object during method execution.
2. Synchronous encapsulation of return values: When a native method needs to return a new ArkTS object (for example, to encapsulate a calculation result), the object created within the method can be securely transferred back to the ArkTS environment through the local handle.
3. Single chain calls: In a complex native method, if intermediate objects (such as temporary arrays and utility class instances) need to be created to assist in computation, the references to these objects are typically managed as local handles and are automatically cleared when the method ends.

The local handle needs to call **napi_open_handle_scope()** and **napi_close_handle_scope()** to manage the lifecycle of objects. The root cause of memory leaks is that the **scope** API is not properly used to control the scope of local handle objects.

#### Local Handle Problem Analysis

#### Analysis Procedure

If an app crashes due to an ArkTS OOM fault or other ArkTS memory leak issues, you can analyze the problem as follows:

1. Confirm the leaked object. Check the memory snapshot file based on the memory leak analysis method, locate the leaked object with high memory usage, check its reference chain, and determine the root node whose distance is 1.
2. Determine the fault mode. If the root node is a LocalHandleRoot object, the memory leak is caused by the ArkTS object held by the local handle.
3. Confirm the leak scenario. Based on the entire reference chain of the leaked object, confirm the specific leak scenario and further analyze the problem by referring to the usage of the handle leak detection tool.
4. Trace the service code. Based on the tool detection result and the code, determine the root cause and use the corresponding solution.

#### Root Cause

The common methods for creating objects referenced by the local handle are as follows:

- Object creation: The napi_create_xxx() APIs, including napi_create_object(), napi_create_int32(), and napi_create_string_utf8(), can be used to create the corresponding ArkTS data types on the native side.
- Property access: The napi_get_property() APIs, including napi_get_named_property(), napi_set_named_property(), and napi_get_property(), can be used to read or modify the properties of ArkTS objects on the native side.
- Method call: The napi_call_function() API can be used to call the ArkTS function from the native side, implementing callback or calling of the ArkTS function on the native side.
- Asynchronous task: The napi_create_async_work() API can be used to move time-consuming operations to the child thread to prevent the ArkTS main thread from being blocked.

For the objects referenced by the local handle created using the preceding methods, you need to correctly use **napi_open_handle_scope()** and **napi_close_handle_scope()** to manage the object lifecycle. Especially when you use libuv on asynchronous tasks, if an ArkTS object is created in the callback function and is not managed by the scope, the lifecycle of the ArkTS object will be leaked to the global scope.

For details about typical error cases, see [What are the typical error scenarios of lifecycle-related development between napi_open_handle_scope and napi_close_handle_scope](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-faq-about-stability#what-are-the-typical-error-scenarios-of-lifecycle-related-development-between-napi_open_handle_scope-and-napi_close_handle_scope).

#### Keywords

**LocalHandleRoot**: The native code creates a local handle to manage temporary objects. When a heap snapshot is generated, the root node held by this type of handle is classified as **LocalHandleRoot**. You can determine the type of the leaked object based on this information.

#### Fault Case Analysis in the Development State

#### Leak of ArkTS Objects Held by a Local Handle

**Symptom**

Click the **LocalHandle memory leak** of the app twice. When the button is clicked for the second time, the remaining memory is insufficient, and the app process crashes due to OOM. The system generates a JS crash log and a .rawheap binary snapshot file.

**Sample Code**

In the code, the front-end button calls the native API **no_open_close_handle_scope()**, which triggers the **AfterWorkCallback()** callback function after the UV asynchronous task is executed. The **AfterWorkCallback()** contains a loop that iterates 300 times, and a string object with a memory size of 1 MB is created in each iteration. The local handle holds the created object, but does not add **napi_open_handle_scope()** or **napi_close_handle_scope()** to manage the lifecycle. The string object is a **LocalHandleRoot** object. An example is shown as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/euQz7rYDSF6lHHdK-bhQGg/en-us_image_0000002824005203.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FED2A15028A15F98A25334EB59EE83795BCA04EA57A6365923FD96EDC28EFBD)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/lpCCBL23QRa7A67U0nLviw/en-us_image_0000002795405236.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FC86F65A5AAE60EE5CC9075C02DA81B17814D768144963EC659866039771F88)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/0GjFL_f4Q7WXOQKedMQW6w/en-us_image_0000002823965217.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=92DC109BCD81263F7389583B9FBA9AF38B2FC7B04D5B0F86CFD30CCFA4599F4A)

**Problem analysis**

1. Obtain the crash log after the app crashes by referring to [OOM Fault Event Subscription Methods](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section844818101813). Check whether the **Reason** field in the crash log is **OutOfMemory**. If so, the app process crash is caused by an OOM fault.

2. Obtain the raw heap snapshot file generated by the OOM by referring to [Obtaining a Memory Snapshot in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section16548548153614), and import the memory snapshot to DevEco Studio for viewing.

3. According to [Memory Leak Analysis Methods in the O&M State](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section1289738624), a large number of string objects whose distance is 1 are found in the memory snapshot, occupying the most memory. Check the root node type of the string object. If the root node type is **LocalHandleRoot**, the ArkTS object is held by the local handle, causing the memory leak. The following figure shows the memory snapshot.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/fFYWjIraTs2l5VIx560Pjw/en-us_image_0000002795565168.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=462FF7A5FD53B4006D70F11DE76DBAC6B66513EA9308F8DCD3FFF60A3357376E)

4. Use [the handle leak detection tool](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-arkts-memory-leaks-overview#section1943877608) to perform further analysis and find the call stack for creating the local handle reference. The following figure shows the call stack obtained by the detection tool.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/n1PzsJIdT9iQ83dkl4yepQ/en-us_image_0000002824005207.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=83A4F5EE98B33247A166BCB044B28A6ADC6611362C1FA5F4B0973C9DBDEF0E65)

5. Analyze the call stack to determine the path where the leaked object was created, and check whether the memory leak occurs based on the service code. By analyzing the call stack, it is found that **napi_open_handle_scope()** and **napi_close_handle_scope()** were not called to properly manage the lifecycle of **napi_value**, resulting in a memory leak.

**Conclusion and summary**

A string object is created in the callback function **AfterWorkCallback** and is held by **napi_value**. The task is scheduled in libuv, and **napi_open_handle_scope()** and **napi_close_handle_scope()** are not used to properly manage the scope of **napi_value**. As a result, **napi_value** leaks to the global scope. A large number of string objects held by **napi_value** cannot be released, causing memory leaks.

**Suggestion**

When **napi_value** is used, use **napi_open_handle_scope()** and **napi_close_handle_scope()** to manage the object lifecycle. In this example, you can use **napi_open_handle_scope()** and **napi_close_handle_scope()** in the native API **no_open_close_handle_scope()** to resolve the memory leak issue.

The key to using the local handle is to strictly comply with its automatic lifecycle and scope rules. The local handle does not need to and must not be manually released. However, you must ensure that the handle is accessed only within the scope where the local handle is created. Once the service logic needs to be used synchronously or involves multiple method calls, it should be upgraded to use the global handle, that is, [napi_ref](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-life-cycle#napi_ref).
