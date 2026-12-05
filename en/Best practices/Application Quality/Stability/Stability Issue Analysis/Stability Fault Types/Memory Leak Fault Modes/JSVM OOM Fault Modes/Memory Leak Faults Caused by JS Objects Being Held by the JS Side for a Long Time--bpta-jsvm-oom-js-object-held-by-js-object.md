---
title: "Memory Leak Faults Caused by JS Objects Being Held by the JS Side for a Long Time"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-jsvm-oom-js-object-held-by-js-object
fileName: bpta-jsvm-oom-js-object-held-by-js-object
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > JSVM OOM Fault Modes"
updated: "2026-11-23 13:54:16"
---
# Memory Leak Faults Caused by JS Objects Being Held by the JS Side for a Long Time

The JS engine uses the garbage collection (GC) mechanism to release the memory occupied by JS objects after JS code execution is complete. To deallocate memory in a timely manner during JS code execution, you need to manage the lifecycle of JS objects. This topic analyzes the engine OOM issue caused by high memory usage of JavaScript objects in two scenarios and demonstrates the heap memory characteristics of such cases through heap snapshot files.

#### Root Cause

- The lifecycle of an object created in a function is the same as that of the function. When objects that occupy a large amount of memory, such as Array, Map, Set, Object, and Class, are used together with loop and recursion syntax, an OOM issue may occur.
- A closure function can reference external temporary objects, extending the lifecycle of the objects to be the same as that of the closure function. When a closure is added to the microtask queue, the lifecycle of the objects is further extended until the microtask is executed. A large number of objects, excessive memory usage of a single object, or microtask queue stacking can all lead to OOM issues.

#### Analyzing Memory Leaks

1. Obtain the heap snapshot of the problem scenario and use the DevTools tool of the Chrome browser to display the memory usage of various JS objects.
2. Sort the memory usage in descending order and pay attention to the usage of Stack roots and Micro tasks.
3. You can analyze the memory usage of each object based on the source code to locate the object that causes the OOM issue.

#### Keywords

Find the following keywords in the heap snapshot reference chain:

- Stack roots: temporary variables created inside a function, which are classified as Stack roots when a Heap Snapshot is generated.
- Micro tasks: tasks added to the microtask queue using the Promise or queueMicrotask syntax, which are classified as Micro tasks when a heap snapshot is generated.

#### Case 1: Heap Memory Leak Caused by Oversized Temporary Objects

The following is a negative test case that illustrates heap memory leaks caused by the creation of oversized temporary variables. In this test case, two temporary objects that occupy a large amount of memory are created within the **foo()** function. Before the **foo()** function execution is complete, the memory occupied by these two objects is not released, resulting in consistently high heap memory usage.

```
const char *SRC_CALL_NATIVE_STACK = R"JS(
    function foo()
    {
        let largeArray1 = new Array(1024 * 1024 * 20).fill(0);
        heapMgmtTest();
        let LargeArray2 = new Array(1024 * 1024 * 20).fill(0);
    }
    foo();
)JS";

static int32_t TestJsvmStack()
{
    OH_LOG_INFO(LOG_APP, "TestJsvmStack");
    JSVM_InitOptions initOptions = {0};
    JSVM_VM vm;
    JSVM_Env env = nullptr;
    JSVM_VMScope vmScope;
    JSVM_EnvScope envScope;
    JSVM_HandleScope handleScope;
    JSVM_Value result;

    // Initialize the JS engine instance.
    if (g_aa == 0) {
        g_aa++;
        Check(OH_JSVM_Init(&initOptions));
    }

    // Prepare the JSVM environment.
    Check(OH_JSVM_CreateVM(nullptr, &vm));
    Check(OH_JSVM_OpenVMScope(vm, &vmScope));
    Check(OH_JSVM_CreateEnv(vm, sizeof(descriptor) / sizeof(descriptor[0]), descriptor, &env));
    CheckRet(OH_JSVM_OpenEnvScope(env, &envScope), env);
    CheckRet(OH_JSVM_OpenHandleScope(env, &handleScope), env);

    // Execute JS code.
    JSVM_Script script;
    JSVM_Value jsSrc;
    CheckRet(OH_JSVM_CreateStringUtf8(env, SRC_CALL_NATIVE_STACK, JSVM_AUTO_LENGTH, &jsSrc), env);
    JSVM_Status status = OH_JSVM_CompileScript(env, jsSrc, nullptr, 0, true, nullptr, &script);
    if (status != JSVM_OK) {
        OH_LOG_INFO(LOG_APP, "JSVM OOM Test: Stack compile failed");
    } else {
        OH_LOG_INFO(LOG_APP, "JSVM OOM Test: Stack compile success: ret is %{public}d", status);
    }
    Check(OH_JSVM_RunScript(env, script, &result));

    // Destroy the JSVM environment.
    CheckRet(OH_JSVM_CloseHandleScope(env, handleScope), env);
    CheckRet(OH_JSVM_CloseEnvScope(env, envScope), env);
    Check(OH_JSVM_DestroyEnv(env));
    Check(OH_JSVM_CloseVMScope(vm, vmScope));
    Check(OH_JSVM_DestroyVM(vm));
    return 0;
}

static napi_value RunTestJsvmStack([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    TestJsvmStack();
    return nullptr;
}
```

The **heapMgmtTest()** function encapsulates the details of calling **OH_JSVM_TakeHeapSnapshot()**. After a temporary object is created for the first time, call **heapMgmtTest()** to export the heap memory snapshot. By analyzing the snapshot, you can understand the characteristics of temporary objects in the JS function in the heap memory snapshot, which helps analyze such problems.

#### Analysis

The method of obtaining the heap snapshot in the problem scenario has been described in [Heap Memory Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-jsvm-oom-fault-modes#section08171224103515). This topic describes how to use the DevTools tool of the Chrome browser to analyze the heap snapshot file.

1. Open Chrome and press F12 to open DevTools.

2. On the **Memory** tab page, click **Load profile** to upload the memory snapshot file, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/9IIpWp5DS4-hCHE0ByLbEA/en-us_image_0000002795405132.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDE60E45EC622691B39CC336943BC655E1F0E2E06D079A875064EA8B2208E378)

3. By default, the Summary view (grouped by object constructor) is displayed. The objects are sorted by retained size in descending order. As shown in the following figure, 100% of the memory is distributed in the **Array** object.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/XHQeyJ5NRRGiRYJQb5RAMA/en-us_image_0000002823965113.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=3373F32C0AFA28C5062465D1FD83F68C2F69EFEF853740772E9CBAD7C54DD381)

4. Switch to the **Containment** view (traced by reference relationship), sort the objects by retained size in descending order, and expand the nodes with the largest retained size until they cannot be further divided, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/XyyJJ-IfTk2_2flMbBJ1Eg/en-us_image_0000002795565072.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=336A2BF6F7B9B460CC5CD91AFC3E720A0340130781A92C51D21BC04397254506)

A large amount of memory is referenced by stack roots, indicating that the current memory distribution is mainly concentrated on local variables on the stack.

5. Based on the object types and other information provided in the memory snapshot, check whether the lifecycle of the memory leak object is reasonable and whether it can be optimized.

#### Prevention Suggestions

For OOM issues caused by temporary objects allocated within a function, check the JavaScript code to determine whether a large amount of memory is allocated on the stack (such as allocation of ultra-large arrays and capacity expansion) or whether the function is recursively called. If the memory on the stack cannot be reclaimed and keeps accumulating, an OOM issue occurs. You need to sort out the service logic and provide a proper scope and lifecycle for temporary objects to reduce the peak memory usage of temporary objects.

#### Case 2: Memory Leak Caused by Microtasks Referencing Temporary Objects for a Long Time

The following is a negative test case, which aims to show that a memory leak occurs when a microtask references a temporary object for a long time. In this test case, the temporary object **bigObject** created in the **foo()** function is referenced in the **longLivedClosure** closure function, and **longLivedClosure** is added to the microtask queue. After the **foo()** function is executed, **longLivedClosure** becomes the only reference to **bigObject**. Before **longLivedClosure** is executed, the memory occupied by **bigObject** is not released, and the heap memory usage remains high.

```
const char *SRC_CALL_NATIVE_MICRO_TASK = R"JS(
    function foo()
    {
        // Create a sufficiently large local object inside the function.
        let bigObject = new Array(1024 * 1024 * 20).fill(0);
        let longLivedClosure = () => {
            // Reference this large object inside the closure.
            console.log(`bigObject length: ${bigObject.length}`);
        };
        // Enqueue the closure into the microtask queue.
        Promise.resolve().then(longLivedClosure);
    }
    // After the foo function finishes execution, its reference to the large object ends,
    // and the closure in the microtask queue becomes the only reference to the large object.
    foo();
    heapMgmtTest();
)JS";

static int32_t TestJsvmMicroTask()
{
    OH_LOG_INFO(LOG_APP, "TestJsvmMicroTask");
    JSVM_InitOptions initOptions = {0};
    JSVM_VM vm;
    JSVM_Env env = nullptr;
    JSVM_VMScope vmScope;
    JSVM_EnvScope envScope;
    JSVM_HandleScope handleScope;
    JSVM_Value result;

    // Initialize the JS engine instance.
    if (g_aa == 0) {
        g_aa++;
        Check(OH_JSVM_Init(&initOptions));
    }

    // Prepare the JSVM environment.
    Check(OH_JSVM_CreateVM(nullptr, &vm));
    Check(OH_JSVM_OpenVMScope(vm, &vmScope));
    Check(OH_JSVM_CreateEnv(vm, sizeof(descriptor) / sizeof(descriptor[0]), descriptor, &env));
    CheckRet(OH_JSVM_OpenEnvScope(env, &envScope), env);
    CheckRet(OH_JSVM_OpenHandleScope(env, &handleScope), env);

    // Execute JS code.
    JSVM_Script script;
    JSVM_Value jsSrc;
    CheckRet(OH_JSVM_CreateStringUtf8(env, SRC_CALL_NATIVE_MICRO_TASK, JSVM_AUTO_LENGTH, &jsSrc), env);
    JSVM_Status status = OH_JSVM_CompileScript(env, jsSrc, nullptr, 0, true, nullptr, &script);
    if (status != JSVM_OK) {
        OH_LOG_INFO(LOG_APP, "JSVM OOM Test: MicroTask compile failed");
    } else {
        OH_LOG_INFO(LOG_APP, "JSVM OOM Test: MicroTask compile success: ret is %{public}d", status);
    }
    Check(OH_JSVM_RunScript(env, script, &result));

    // Destroy the JSVM environment.
    CheckRet(OH_JSVM_CloseHandleScope(env, handleScope), env);
    CheckRet(OH_JSVM_CloseEnvScope(env, envScope), env);
    Check(OH_JSVM_DestroyEnv(env));
    Check(OH_JSVM_CloseVMScope(vm, vmScope));
    Check(OH_JSVM_DestroyVM(vm));
    return 0;
}

static napi_value RunTestJsvmMicroTask([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    TestJsvmMicroTask();
    return nullptr;
}
```

The **heapMgmtTest()** function encapsulates the details of calling **OH_JSVM_TakeHeapSnapshot()**. After the **foo()** function is executed, the microtask has not started to be executed. In this case, call **heapMgmtTest()** to export the heap snapshot. You can analyze the snapshot to understand the characteristics of temporary objects held by the microtask queue in the heap snapshot, which helps analyze similar issues.

#### Analysis

The method of obtaining the heap snapshot in the problem scenario has been described in [Heap Memory Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-jsvm-oom-fault-modes#section08171224103515). This topic describes how to use the DevTools tool of the Chrome browser to analyze the heap snapshot file.

1. Open Chrome and press F12 to open DevTools.

2. On the **Memory** tab page, click **Load profile** to upload the memory snapshot file, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/RLkXP55GS3ivRZlBgyECow/en-us_image_0000002795565070.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=171CE6235758AB4F47523663F66202F81FFBCDE1EA8A3E881F726BC8C7311045)

3. By default, the **Summary** view (grouped by object constructor) is displayed. The objects are sorted by retained size in descending order. As shown in the following figure, 98% of the memory is distributed in the **bigObject** object.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/RyjyNilORAGB1MMMwUVw4Q/en-us_image_0000002795565074.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D49541127487633E3594DE7F3DDE8C6CED1BA1FF75A42EFC6E423BEEC6C4613E)

4. Switch to the **Containment** view (traced by reference relationship), sort the objects by retained size in descending order, and expand the nodes with the largest retained size until they cannot be further divided, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/98OgTqWOTuibpnan0fkAgg/en-us_image_0000002824005103.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C325210B2BEFA9911B1328767DFCC3B5687B8595635E44F9A09E4C0B761ED90D)

A large amount of memory is referenced by microtasks, indicating that the current memory distribution is concentrated on the variables referenced by microtasks.

5. Based on the object types and other information provided in the memory snapshot, review the usage of the Promise or queueMicrotask syntax to identify whether the service logic has a microtask queue backlog or whether microtasks reference external variables for a long time.

#### Prevention Suggestions

For OOM issues caused by the microtask queue, sort out the JS code context and analyze whether the microtask queue is stacked for a long time, or whether a large number of microtasks have object references outside the closure and the microtask execution is not complete. You need to optimize the usage of Promise or queueMicrotask in service scenarios.
