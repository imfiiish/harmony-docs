---
title: "Memory Leak Faults Caused by JS Objects Being Held by the Native Side"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-jsvm-oom-js-object-held-by-native
fileName: bpta-jsvm-oom-js-object-held-by-native
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Memory Leak Fault Modes > JSVM OOM Fault Modes"
updated: "2026-11-23 13:54:14"
---
# Memory Leak Faults Caused by JS Objects Being Held by the Native Side

JSVM-API allows you to manage the lifecycle of JS objects by creating references and scopes. These APIs must be properly used to avoid excessive memory peaks during app running. This topic describes five scenarios where JSVM-API is incorrectly used, analyzes the issue of delayed memory release caused by JS objects being referenced by the native side, and demonstrates the heap memory characteristics of these scenarios through heap snapshot files.

This topic describes the following:

- Root Cause
- Problem Analysis
- Keywords
- Case 1: Memory Leak Caused by JS Object References Not Being Deleted
- Case 2: Memory Leak Caused by Incorrect Reference Count Management
- Case 3: Memory Leak Caused by the Lifecycle of Large Objects Exceeding the Actual Service Requirements
- Case 4: Memory Leak Caused by Handle Scope Not Being Closed
- Case 5: Memory Leak Caused by env Not Being Destroyed

#### Root Cause

JSVM-API allows the native side to hold JS objects or their references through APIs, assisting in the complete execution of service logic. There are five typical application scenarios and the scenarios that may trigger OOM:

1. Memory leak caused by JS object references not being deleted: OH_JSVM_CreateReference() and OH_JSVM_DeleteReference() allow the native side (such as C++ code) to reference a JS object, extending the lifecycle of the JS object and assisting in the complete execution of service logic. When a large number of references do not call the deletion API, an OOM issue occurs.
2. Memory leak caused by incorrect reference count management: OH_JSVM_ReferenceRef() and OH_JSVM_ReferenceUnref() can manage the reference count. These two APIs are usually used together with the reference creation and deletion APIs mentioned in the first point. Typically, the service logic calls OH_JSVM_DeleteReference() to delete the reference when the new count value returned by the output parameter of OH_JSVM_ReferenceUnref() is zero. Therefore, when an unexpected reference value occurs during reference count management, the reference is not deleted, causing an OOM issue.
3. Memory leak caused by the lifecycle of large objects exceeding the actual service requirements: OH_JSVM_OpenHandleScope() and OH_JSVM_CloseHandleScope() can manage the lifecycle of JS objects created on the native side. When the lifecycle of a large object exceeds the actual service requirements, the app memory usage is high, which may cause an OOM issue.
4. Memory leak caused by unclosed handle scopes: If OH_JSVM_OpenHandleScope() and OH_JSVM_CloseHandleScope() are not called in pairs, the lifecycle and memory usage of JS objects may not meet your expectations, which may cause an OOM issue.
5. Memory leak caused by unclosed env: OH_JSVM_CreateEnv() and OH_JSVM_DestroyEnv() can manage the context structure (env for short) used to execute JS code. The env stores objects with long lifecycles, including various methods of the VM and global objects created by the JS source code. When the env contains a large number of global objects and is not destroyed, an OOM error occurs.

#### Problem Analysis

1. Obtain the heap snapshot of the problem scenario and use the DevTools tool of the Chrome browser to display the memory usage of various JS objects.
2. Sort the memory usage in descending order and pay attention to the memory usage of Global handles, Handle scope, and NativeContext.
3. You can analyze the memory usage of each object based on the source code to find the object that causes the OOM.

#### Keywords

Find the following keywords in the heap snapshot reference chain:

- Global handles: persistent handles created by C++ code to retain the reference to a JS object for a long time. When a heap snapshot is generated, the handles are classified as global handles.
- Handle scope: A handle scope is not a specific JS object. It can be abstracted as a concept of scope. In a heap snapshot file, the JS objects under a handle scope are created within the current handle scope. These objects are released when the handle scope is destroyed.
- NativeContext: It can be understood as an independent JS execution sandbox. global_object displays the JS global objects it contains.
- global_object: Global objects contained in the env created by the JSVM-API. These objects are categorized under global_object when a heap snapshot is generated.

#### Case 1: Memory Leak Caused by JS Object References Not Being Deleted

The following is a negative test case that shows a memory leak caused by JS object references not being deleted after use. In this test case, [OH_JSVM_CreateArray()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-h#oh_jsvm_createarray) is called to create an array object in the current scope, **OH_JSVM_CreateReference()** is called to create a reference to the array object, the call to **OH_JSVM_DeleteReference()** is commented out, and **OH_JSVM_CloseHandleScope()** is called to close the current scope. Because the object reference is not deleted, the referenced array object cannot be reclaimed when the scope is closed, resulting in memory leaks.

```
static int32_t TestJsvmReference()
{
    OH_LOG_INFO(LOG_APP, "TestJsvmReference");
    JSVM_InitOptions initOptions = {0};
    JSVM_VM vm;
    JSVM_Env env = nullptr;
    JSVM_VMScope vmScope;
    JSVM_EnvScope envScope;
    JSVM_HandleScope handleScope;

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

    // Create a JS array object and fill its elements.
    JSVM_Value array = nullptr;
    const size_t arrayLength = 1024;
    OH_JSVM_CreateArray(env, &array);
    for (int i = 0; i < arrayLength; i++) {
        char newStr[] = "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ"
                        "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ"
                        "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ";
        JSVM_Value string = nullptr;
        CheckRet(OH_JSVM_CreateStringUtf8(env, newStr, JSVM_AUTO_LENGTH, &string), env);
        CheckRet(OH_JSVM_SetElement(env, array, i, string), env);
    }

    // Create a reference to the array object.
    JSVM_Ref ref;
    uint32_t refCountInit = 2;
    OH_JSVM_CreateReference(env, array, refCountInit, &ref);

    // In principle, when the usage of an object reference ends, it is necessary to call the
    // OH_JSVM_DeleteReference(env, ref) interface to delete the reference, ensuring that the memory occupied by the
    // reference and the referenced object can be properly released. Here, we deliberately omit calling the
    // OH_JSVM_DeleteReference(env, ref) interface to observe the heap memory situation.

    // Destroy the JSVM environment.
    CheckRet(OH_JSVM_CloseHandleScope(env, handleScope), env);

    // Export the JS heap memory in Heap Snapshot format.
    JSVM_CallbackInfo info;
    HeapMgmtTest(env, info);

    CheckRet(OH_JSVM_CloseEnvScope(env, envScope), env);
    Check(OH_JSVM_DestroyEnv(env));
    Check(OH_JSVM_CloseVMScope(vm, vmScope));
    Check(OH_JSVM_DestroyVM(vm));
    return 0;
}

static napi_value RunTestJsvmReference([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    TestJsvmReference();
    return nullptr;
}
```

The [HeapMgmtTest()](https://gitcode.com/HarmonyOS_Samples/BestPracticeSnippets/blob/master/Jsvm/entry/src/main/cpp/napi_init.cpp#L78-L110) function encapsulates the details of calling [OH_JSVM_TakeHeapSnapshot()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-h#oh_jsvm_takeheapsnapshot). After the scope is closed, call **HeapMgmtTest()** to export the heap memory snapshot. You can analyze the snapshot to understand the characteristics of object references in the heap memory snapshot, which helps analyze similar problem scenarios.

#### Analysis

The method of obtaining the heap snapshot in the problem scenario has been described in [Heap Memory Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-jsvm-oom-fault-modes#section08171224103515). This topic describes how to use the DevTools tool of the Chrome browser to analyze the heap snapshot file.

1. Open Chrome and press F12 to open DevTools.

2. On the **Memory** tab page, click **Load profile** to upload the memory snapshot file, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/R-lyHH6YSHekv5udhTQLeA/en-us_image_0000002823964795.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=104EBB2B177E1770E5AB96844F1A7FB33064D35A1EB923A0ED0EA931421FE9D1)

3. By default, the **Summary** view (grouped by object constructor) is displayed. The objects are sorted by retained size in descending order. It can be seen that 68% of the memory is distributed in the Array object, which contains a large number of string elements, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/GnK-cLvnQmWhFUlrgjX3sA/en-us_image_0000002824004779.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0937B4ACCD859A38883041DD3A07DB5B7464242C0C8C8CF5266EF20CE6491F9)

4. Switch to the **Containment** view (traced by reference relationship), sort the objects by retained size in descending order, and expand the nodes with the largest retained size until they cannot be further divided, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/EPoBEKM8Q2-k3WqrFQWl7g/en-us_image_0000002795404806.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=A086C2680F4D9E449D794C34060AFCEBC2EDE3043B0172DCB772E7B389C64588)

A large amount of memory is referenced by global handles, which are references to JS objects on the native side.

5. Based on the object types and other information provided in the memory snapshot, locate the **OH_JSVM_CreateReference()** call site and check whether the corresponding **OH_JSVM_DeleteReference()** is correctly executed.

#### Prevention Suggestions

Combine reference management with native code. Check whether reference creation and deletion occur in pairs.

#### Case 2: Memory Leak Caused by Incorrect Reference Count Management

The following is a negative test case that illustrates memory leaks caused by incorrect reference count management. In this test case, **OH_JSVM_CreateArray()** is called to create an array object, **OH_JSVM_CreateReference()** is called to create a reference to the array object, **OH_JSVM_ReferenceRef()** is called twice to increase the reference count by 2, and **OH_JSVM_ReferenceUnref()** is called once to decrease the reference count by 1. Because the reference count is inconsistent with the initial value when the reference is created and **OH_JSVM_DeleteReference()** is not called, a memory leak occurs.

```
static int32_t TestJsvmReferenceRef()
{
    OH_LOG_INFO(LOG_APP, "TestJsvmReferenceRef");
    JSVM_InitOptions initOptions = {0};
    JSVM_VM vm;
    JSVM_Env env = nullptr;
    JSVM_VMScope vmScope;
    JSVM_EnvScope envScope;
    JSVM_HandleScope handleScope;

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

    // Create a JS array object and fill its elements.
    JSVM_Value array = nullptr;
    const size_t arrayLength = 1024;
    OH_JSVM_CreateArray(env, &array);
    for (int i = 0; i < arrayLength; i++) {
        char newStr[] = "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ"
                        "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ"
                        "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ";
        JSVM_Value string = nullptr;
        CheckRet(OH_JSVM_CreateStringUtf8(env, newStr, JSVM_AUTO_LENGTH, &string), env);
        CheckRet(OH_JSVM_SetElement(env, array, i, string), env);
    }

    // Create a reference to the array object.
    JSVM_Ref ref;
    uint32_t refCountInit = 2;
    OH_JSVM_CreateReference(env, array, refCountInit, &ref);

    uint32_t refCount;
    // Increase the reference count using OH_JSVM_ReferenceRef.
    OH_JSVM_ReferenceRef(env, ref, &refCount);
    OH_JSVM_ReferenceRef(env, ref, &refCount);
    // Decrease the reference count using OH_JSVM_ReferenceUnref.
    OH_JSVM_ReferenceUnref(env, ref, &refCount);
    // Because OH_JSVM_ReferenceUnref was called one less time, the reference count differs from its initial value when
    // the reference was created. As a result, the following condition is not met, and the OH_JSVM_DeleteReference
    // interface is never called.
    if (refCount == refCountInit) {
        OH_JSVM_DeleteReference(env, ref);
    }

    // Destroy the JSVM environment.
    CheckRet(OH_JSVM_CloseHandleScope(env, handleScope), env);

    // Export the JS heap memory in Heap Snapshot format.
    JSVM_CallbackInfo info;
    HeapMgmtTest(env, info);

    CheckRet(OH_JSVM_CloseEnvScope(env, envScope), env);
    Check(OH_JSVM_DestroyEnv(env));
    Check(OH_JSVM_CloseVMScope(vm, vmScope));
    Check(OH_JSVM_DestroyVM(vm));
    return 0;
}

static napi_value RunTestJsvmReferenceRef([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    TestJsvmReferenceRef();
    return nullptr;
}
```

The **HeapMgmtTest()** function encapsulates the details of calling **OH_JSVM_TakeHeapSnapshot()**. After the scope is closed, call **HeapMgmtTest()** to export the heap memory snapshot. You can analyze the snapshot to understand the characteristics of object references in the heap memory snapshot, which helps analyze similar problems.

#### Analysis

The method of obtaining the heap snapshot in the problem scenario has been described in [Heap Memory Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-jsvm-oom-fault-modes#section08171224103515). This topic describes how to use the DevTools tool of the Chrome browser to analyze the heap snapshot file.

1. Open Chrome and press F12 to open DevTools.

2. On the **Memory** tab page, click **Load profile** to upload the memory snapshot file, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/wAEy5HUwTXWkxwXEPgRncA/en-us_image_0000002795564762.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=385390325BF4E5FBA7D64EDDD4BD6F4B6945C42FAAE708DED7E84344E6FBBC13)

3. By default, the **Summary** view (grouped by object constructor) is displayed. The objects are sorted by retained size in descending order. It can be seen that 68% of the memory is distributed in the Array object, which contains a large number of string elements, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/_H6Z0XwSRXe_HkhTXQeVOA/en-us_image_0000002795564748.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=275C1723884DE781E0CA95C4CFA12068B503852A2A8558604ACF157F277E4DF3)

4. Switch to the **Containment** view (traced by reference relationship), sort the objects by retained size in descending order, and expand the nodes with the largest retained size until they cannot be further divided, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/NOuuXgZGSBKT9dld5dUrPg/en-us_image_0000002795564740.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CD0B49F817C3AF0DF32BDB690D0ABF14FAC826D7BA5F153E90AC4BFBE81D932)

A large amount of memory is referenced by global handles, which are usually references to JS objects on the native side.

5. Based on the object types and other information provided in the memory snapshot, review the code to locate the **JSVM_Ref** object corresponding to **OH_JSVM_CreateReference()**. Then, review the management of the reference count of the **JSVM_Ref** object in the service code context to check whether **OH_JSVM_ReferenceRef()** and **OH_JSVM_ReferenceUnref()** appear in pairs.

#### Prevention Suggestions

Reference management is widely used in native code. Pay attention to the logic for creating and deleting references and managing the reference count. In multi-thread scenarios, pay attention to unexpected reference count changes caused by data races.

#### Case 3: Memory Leak Caused by the Lifecycle of Large Objects Exceeding the Actual Service Requirements

The following is a negative test case that illustrates memory leaks caused by the lifecycle of large objects exceeding the actual service requirements. In this test case, **OH_JSVM_OpenHandleScope()** is called to construct the scope for managing JavaScript objects. Then, braces are used to construct the C++ scope, and **OH_JSVM_CreateArray()** is called within the C++ scope to create an array object. Due to C++ syntax restrictions, the array object is available only within the braces, but its lifecycle is the same as the scope for managing JavaScript objects. Therefore, the memory occupied by the array object between the right brace and the call to **OH_JSVM_CloseHandleScope()** is leaked. This test case uses the braces syntax to highlight the key point. In actual service scenarios, you should pay attention to the lifecycle management of large objects and release them as early as possible.

```
static int32_t TestJsvmHandleScopeEscape()
{
    OH_LOG_INFO(LOG_APP, "TestJsvmHandleScopeEscape");
    JSVM_InitOptions initOptions = {0};
    JSVM_VM vm;
    JSVM_Env env = nullptr;
    JSVM_VMScope vmScope;
    JSVM_EnvScope envScope;
    JSVM_HandleScope handleScope;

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

    // Create the outer Handle Scope.
    CheckRet(OH_JSVM_OpenHandleScope(env, &handleScope), env);
    {
        // Due to business logic requirements, a large array object needs to be created here. In principle, this large
        // array object requires an independent Handle Scope to precisely manage its lifecycle and avoid prolonged
        // memory occupation.
        JSVM_Value array = nullptr;
        const size_t arrayLength = 1024;
        // Because the inner Handle Scope was not created,
        // the lifecycle of the large array object is bound to the outer Handle Scope.
        OH_JSVM_CreateArray(env, &array);
        for (int i = 0; i < arrayLength; i++) {
            char newStr[] = "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ"
                            "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ"
                            "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ";
            JSVM_Value string = nullptr;
            CheckRet(OH_JSVM_CreateStringUtf8(env, newStr, JSVM_AUTO_LENGTH, &string), env);
            CheckRet(OH_JSVM_SetElement(env, array, i, string), env);
        }
    }
    // Outside the scope, the array object cannot be used, but the memory it occupies is still not released.

    // Export the JS heap memory in Heap Snapshot format.
    JSVM_CallbackInfo info;
    HeapMgmtTest(env, info);

    // Destroy the JSVM environment.
    CheckRet(OH_JSVM_CloseHandleScope(env, handleScope), env);
    CheckRet(OH_JSVM_CloseEnvScope(env, envScope), env);
    Check(OH_JSVM_DestroyEnv(env));
    Check(OH_JSVM_CloseVMScope(vm, vmScope));
    Check(OH_JSVM_DestroyVM(vm));
    return 0;
}

static napi_value RunTestJsvmHandleScopeEscape([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    TestJsvmHandleScopeEscape();
    return nullptr;
}
```

The **HeapMgmtTest()** function encapsulates the details of calling **OH_JSVM_TakeHeapSnapshot()**. Between the right brace and the call to **OH_JSVM_CloseHandleScope()**, call **HeapMgmtTest()** to export the heap memory snapshot. You can analyze the snapshot to understand the characteristics of JS objects in the heap memory snapshot within the scope, which helps analyze related problem scenarios.

#### Analysis

The method of obtaining the heap snapshot in the problem scenario has been described in [Heap Memory Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-jsvm-oom-fault-modes#section08171224103515). This topic describes how to use the DevTools tool of the Chrome browser to analyze the heap snapshot file.

1. Open Chrome and press F12 to open DevTools.

2. On the **Memory** tab page, click **Load profile** to upload the memory snapshot file, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/eJU8RSCiQaWkYEquvJTONw/en-us_image_0000002795404818.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5956F45303E5B27EF42C61C7661A922905FF339F56E2B9948226B12BA1689B49)

3. By default, the **Summary** view (grouped by object constructor) is displayed. The objects are sorted by retained size in descending order. It can be seen that 66% of the memory is distributed in the (string) class objects, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/IgfSdw5PTGOUJWD1ce_xJA/en-us_image_0000002824004793.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=766E9A7757CD0D490B039C63FB14B240FD5118303201EFB0F4A20E524C59CE55)

4. Switch to the **Containment** view (traced by reference relationship), sort the objects by retained size in descending order, and expand the nodes with the largest retained size until they cannot be further divided, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/3onKy0kWT8am83Q0mI_qsg/en-us_image_0000002824004787.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F6D47DBF554F6647C88D107B1B2275FFD6C2236031A4309C5F2ADB7661A4DC7)

It can be seen that most of the memory is referenced by handle scopes, which are JS objects created within the scope.

5. Based on the object types and other information provided in the memory snapshot, review the code and locate the position where the large object is created based on the service context.

#### Prevention Suggestions

Large objects should be released as early as possible while meeting service requirements.

#### Case 4: Memory Leak Caused by Handle Scope Not Being Closed

The following is a negative test case that illustrates memory leaks caused by the handle scope not being closed. In this test case, **OH_JSVM_OpenHandleScope()** is called twice to construct an outer and an inner handle scope, and **OH_JSVM_CreateArray()** is called within the inner handle scope to create an array object. In this test case, the call to **OH_JSVM_CloseHandleScope()** for the inner handle scope is commented out, which extends the lifetime of the array object from the comment (out) point to the next call to **OH_JSVM_CloseHandleScope()**. During this period, the memory occupied by the array object is leaked.

```
static int32_t TestJsvmUnUseCloseHandleScope()
{
    OH_LOG_INFO(LOG_APP, "TestJsvmUnUseCloseHandleScope");
    JSVM_InitOptions initOptions = {0};
    JSVM_VM vm;
    JSVM_Env env = nullptr;
    JSVM_VMScope vmScope;
    JSVM_EnvScope envScope;
    JSVM_HandleScope handleScope;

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

    // Create the outer Handle Scope.
    CheckRet(OH_JSVM_OpenHandleScope(env, &handleScope), env);
    {
        // Due to business logic requirements, a large array object needs to be created here, and an independent Handle
        // Scope should be constructed to precisely manage its lifecycle, avoiding prolonged memory occupation.
        CheckRet(OH_JSVM_OpenHandleScope(env, &handleScope), env);
        JSVM_Value array = nullptr;
        const size_t arrayLength = 1024;
        // The lifecycle of the array object is bound to the inner Handle Scope.
        OH_JSVM_CreateArray(env, &array);
        for (int i = 0; i < arrayLength; i++) {
            char newStr[] = "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ"
                            "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ"
                            "AABBCCDDEEFFGGHHIIJJKKLLMMNNOOPPQQIISSTTUUVVWWXXYYZZ";
            JSVM_Value string = nullptr;
            CheckRet(OH_JSVM_CreateStringUtf8(env, newStr, JSVM_AUTO_LENGTH, &string), env);
            CheckRet(OH_JSVM_SetElement(env, array, i, string), env);
        }
        // The OH_JSVM_CloseHandleScope interface was not called to close the inner Handle Scope,
        // so the large array object remains alive.
    }

    // Export the JS heap memory in Heap Snapshot format.
    JSVM_CallbackInfo info;
    HeapMgmtTest(env, info);

    // Destroy the JSVM environment.
    CheckRet(OH_JSVM_CloseHandleScope(env, handleScope), env);
    CheckRet(OH_JSVM_CloseEnvScope(env, envScope), env);
    Check(OH_JSVM_DestroyEnv(env));
    Check(OH_JSVM_CloseVMScope(vm, vmScope));
    Check(OH_JSVM_DestroyVM(vm));
    return 0;
}

static napi_value RunTestJsvmUnUseCloseHandleScope([[maybe_unused]] napi_env env,
                                                   [[maybe_unused]] napi_callback_info info)
{
    TestJsvmUnUseCloseHandleScope();
    return nullptr;
}
```

The **HeapMgmtTest()** function encapsulates the details of calling **OH_JSVM_TakeHeapSnapshot()**. Between the right brace and the call to **OH_JSVM_CloseHandleScope()**, call **HeapMgmtTest()** to export the heap memory snapshot. By analyzing the snapshot, you can understand the characteristics of objects in the JS object scope on the heap memory snapshot, which helps analyze similar problem scenarios.

#### Analysis

The method of obtaining the heap snapshot in the problem scenario has been described in [Heap Memory Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-jsvm-oom-fault-modes#section08171224103515). This topic describes how to use the DevTools tool of the Chrome browser to analyze the heap snapshot file.

1. Open Chrome and press F12 to open DevTools.

2. On the **Memory** tab page, click **Load profile** to upload the memory snapshot file, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/vSEPtcHERTCrnRqN1d4vSQ/en-us_image_0000002823964801.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EBE171B91BF4B98A27EA74AE38E4A3FFA81C952B5B11B706412BE63F56AAB5B)

3. By default, the **Summary** view (grouped by object constructor) is displayed. The objects are sorted by retained size in descending order. It can be seen that 66% of the memory is distributed in the (string) class objects, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/uzosseYyRqi4Fv4LSWYq3g/en-us_image_0000002823964807.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=34A896FA629CA6C1A41D28A798BEBFCEC02AEA84D0FD7179DBB852B0987567BA)

4. Switch to the **Containment** view (traced by reference relationship), sort the objects by retained size in descending order, and expand the nodes with the largest retained size until they cannot be further divided, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/s7a5K4kiRYKrWeiAY8xc8g/en-us_image_0000002795564742.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=55A5A2DF130141AAD9244911345A2DA39A77FDF607F1DD5E00C5294AAF381A3D)

It can be seen that a large amount of memory is referenced by handle scopes, which are JS objects created within the scope.

5. Based on the object types and other information provided in the memory snapshot, review the code to locate the position where the large object is created. Check whether **OH_JSVM_OpenHandleScope()** and **OH_JSVM_CloseHandleScope()** appear in pairs in the scope where the object is located, and whether **OH_JSVM_CloseHandleScope()** has been executed.

#### Prevention Suggestions

Ensure that **OH_JSVM_OpenHandleScope()** and **OH_JSVM_CloseHandleScope()** appear in pairs to correctly manage the handle scope.

#### Case 5: Memory Leak Caused by env Not Being Destroyed

The following is a negative test case that illustrates memory leaks caused by the env not being destroyed. This test case calls the JSVM API to build a JS code execution environment, and then executes JS code to create a global object **largeArray**. After the JS code is executed, the JSVM API is called to destroy the JS code execution environment. During the destruction process, the **OH_JSVM_DestroyEnv()** call is commented out, and env is reserved. Therefore, the global variable mounted to env is not reclaimed, causing a memory leak.

```
const char *SRC_CALL_NATIVE_UN_USE_DESTROY_ENV = R"JS(
    var largeArray = new Array(1024 * 1024 * 20).fill(0);
)JS";

static int32_t TestJsvmUnUseDestroyEnv()
{
    OH_LOG_INFO(LOG_APP, "TestJsvmUnUseDestroyEnv");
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

    // Execute JS code, which will create global variables. The lifecycle of these global variables is bound to the env.
    JSVM_Script script;
    JSVM_Value jsSrc;
    CheckRet(OH_JSVM_CreateStringUtf8(env, SRC_CALL_NATIVE_UN_USE_DESTROY_ENV, JSVM_AUTO_LENGTH, &jsSrc), env);
    JSVM_Status status = OH_JSVM_CompileScript(env, jsSrc, nullptr, 0, true, nullptr, &script);
    if (status != JSVM_OK) {
        OH_LOG_INFO(LOG_APP, "JSVM OOM Test: UnUseDestroyEnv compile failed");
    } else {
        OH_LOG_INFO(LOG_APP, "JSVM OOM Test: UnUseDestroyEnv compile success: ret is %{public}d", status);
    }
    Check(OH_JSVM_RunScript(env, script, &result));

    // Destroy the JSVM environment.
    CheckRet(OH_JSVM_CloseHandleScope(env, handleScope), env);
    CheckRet(OH_JSVM_CloseEnvScope(env, envScope), env);
    // Without calling OH_JSVM_DestroyEnv to destroy the env, the global variables bound to the env remain alive.

    // Export the JS heap memory in Heap Snapshot format.
    JSVM_CallbackInfo info;
    HeapMgmtTest(env, info);

    Check(OH_JSVM_CloseVMScope(vm, vmScope));
    Check(OH_JSVM_DestroyVM(vm));
    return 0;
}

static napi_value RunTestJsvmUnUseDestroyEnv([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    TestJsvmUnUseDestroyEnv();
    return nullptr;
}
```

The **HeapMgmtTest()** function encapsulates the details of calling **OH_JSVM_TakeHeapSnapshot()**. Between the call to **OH_JSVM_DestroyEnv()** and the call to [OH_JSVM_CloseVMScope()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-h#oh_jsvm_closevmscope), call **HeapMgmtTest()** to export the heap memory snapshot. By analyzing the snapshot, you can understand the characteristics of the JS global object in the heap memory snapshot, which helps analyze similar problem scenarios.

#### Analysis

The method of obtaining the heap snapshot in the problem scenario has been described in [Heap Memory Snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-overview-of-jsvm-oom-fault-modes#section08171224103515). This topic describes how to use the DevTools tool of the Chrome browser to analyze the heap snapshot file.

1. Open Chrome and press F12 to open DevTools.

2. On the **Memory** tab page, click **Load profile** to upload the memory snapshot file, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/K4_69_ZmR12nd1oGk7XQgQ/en-us_image_0000002795404812.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=73A7DA0762FB22695288ABDD26411B2C12E3147FBB6B97D59E7206D03E666E55)

3. By default, the **Summary** view (grouped by object constructor) is displayed. The objects are sorted by retained size in descending order. As shown in the following figure, 100% of the memory is distributed in **global_object**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/7Ev2qhQuR7a6mGJx22NQOA/en-us_image_0000002795564754.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=572D69E1614EC5621059242C5A6B0D05D9461263A4ECEDBA6D69AFB6952DF801)

4. Switch to the **Containment** view (traced by reference relationship), sort the objects by retained size in descending order, and expand the nodes with the largest retained size until they cannot be further divided, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/UOgsQQ5iTAChOXwfm3r7dA/en-us_image_0000002795564760.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF9848206A4F99A25FF674DFC69EB9E1CE07D606E3B0424849865547C5014474)

It can be seen that a large amount of memory is referenced by **global_object**, and the memory usage is concentrated on global objects.

5. Based on the object types and other information provided in the memory snapshot, review the code to find the context of the global object, and check whether **OH_JSVM_CreateEnv()** and **OH_JSVM_DestroyEnv()** appear in pairs and whether **OH_JSVM_DestroyEnv()** is executed.

#### Prevention Suggestions

Ensure that **OH_JSVM_CreateEnv()** and **OH_JSVM_DestroyEnv()** appear in pairs and manage the env correctly.
