---
title: "GWP-ASan: Detecting Memory Errors"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gwpasan-detection
fileName: bpta-stability-gwpasan-detection
lang: en
section: "Best practices > Application Quality > Stability  > Stability Detection > Development-State Stability Detection > Out-of-Bounds Access Detection"
updated: "2026-11-23 13:54:04"
---
# GWP-ASan: Detecting Memory Errors

GWP-ASan is suitable for runtime commercial use scenarios. For an overview of its capabilities and detection principles, see [Out-of-Bounds Access Detection Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-overview) and [GWP-ASan Detection Principles](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-principle#section555616291854).

#### Constraints

ASan, TSan, UBSan, HWASan, and GWP-ASan cannot be enabled simultaneously; only one of these sanitizers can be active at a time.

#### Enabling GWP-ASan

You can enable GWP-ASan in either of the following ways:

#### Method 1: Modifying the app.json5 Configuration File

Add **"GWPAsanEnabled": true** to the **app.json5** file, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/AGMsu6VySlqB_NkH4lX6jQ/en-us_image_0000002795404496.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=02411D3B383D7D5EE01F9AB7C900D4D7BB46B4FF8ED58A3521B9E3B8C01ABDE7)

After GWP-ASan is enabled, if an out-of-bounds access issue occurs in the app and the issue is sampled by GWP-ASan, it will record the out-of-bounds access event and crash the process. You can subscribe to out-of-bounds access events to obtain related information. For details, see [Address Sanitizer Event Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events).

#### Method 2: Calling the hidebug API

Since API version 20, GWP-ASan parameters can be set through the **hidebug** API. Since API version 24, the **isRecover** parameter has been added to control whether the app runs in recoverable mode when GWP-ASan is enabled with a 100% activation rate. The configuration is described as follows.

| Name | Default Value | Mandatory | Description |
| --- | --- | --- | --- |
| alwaysEnabled | false | No | **true**: Enable GWP-ASan unconditionally (100% activation rate), which functions the same as the **GWPAsanEnabled** tag in **app.json5**. **false**: Enable GWP-ASan with a 1/128 activation probability during app cold start. Note: **GWPAsanEnabled** in the **app.json5** file, if configured, will override this parameter. |
| sampleRate | 2500 | No | Sampling frequency of GWP-ASan. Memory allocations are sampled with a probability of 1/**sampleRate**. Recommended value: ≥1000. Under the default parameter configuration, the ratio of additional performance overhead introduced by GWP-ASan to the app's normal resource usage is less than 1%. An excessively small value for this parameter will result in a higher sampling frequency, which in turn significantly impacts app performance. |
| maxSimutaneousAllocations | 1000 | No | Maximum number of allocated slots. When the slots are used up, the newly allocated memory is no longer monitored. Freed memory releases its slot for reuse, facilitating subsequent memory monitoring. Recommended value: ≤ 20,000. Each slot consumes about 4.5 KB of extra memory (about 4.5 MB in total under the default parameter configuration). Setting this parameter to an excessively high value may exceed the virtual memory area (VMA) limit and cause a crash. |
| isRecover24+ | false | No | Used to control whether apps run in recoverable mode when the probability of enabling GWP-ASan is 100%. **true**: When GWP-ASan is enabled with a 100% probability, apps run in recoverable mode. In this mode, after the system detects an out-of-bounds address fault, the process will not crash due to the detection mechanism. However, for errors that have caused invalid memory access, the app may still crash. **false**: When GWP-ASan is enabled with a 100% probability, apps run in unrecoverable mode. Note: This parameter takes effect only when GWP-ASan is enabled with a 100% probability. When GWP-ASan is enabled with a 1/128 probability, the recoverable mode is used by default and is not controlled by **isRecover**. |

For details about how to use the API, see [@ohos.hidebug (HiDebug)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug#hidebugenablegwpasangrayscale20).

#### Detectable Error Types

The following describes the error types detected by GWP-ASan, sample code, and analysis and locating methods.

#### Use-After-Free

**Background**

The use-after-free error occurs when a program continues to access heap memory through an old pointer after the memory has been freed or deleted. When a piece of allocated memory is freed, the slot becomes inaccessible. Therefore, when the memory is used again, a use-after-free error is reported.

**Sample code**

```
static napi_value UseAfterFree([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    int count = 3000;
    int size = 1024;
    for (int i = 0; i < count; i++) {
        int* p = static_cast<int*>(malloc(size));
        // For more details to IsInGwpAsanGuard, please refer to the document 'Instruction'.
        if (!IsInGwpAsanGuard(p)) {
            continue;
        }
        p[0] = 1;
        free(p);
        p[0] = 0;
    }
    return {};
}
```

**Impact**

After the memory pointed to by the pointer is freed, the memory is still accessed through the pointer. As a result, the program may have security vulnerabilities and crash risks.

**Troubleshooting**

The use-after-free error log contains the following fields:

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Use After Free at xxx (xxx bytes into a xx-byte allocation at xxx) by thread xxx here:   // Call stack of the actual access to the freed memory
......
xxx was deallocated by thread xxx here:   // Memory freeing call stack
......
xxx was allocated by thread xxx here:   // Call stack of the initial memory allocation
......
```

If the project code is available, enable GWP-ASan and run the code in debug mode to reproduce the use-after-free error. Click the call stack hyperlink in the fault log to locate the code line. You can also decompile the code to parse the specific code and determine the root cause.

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Use After Free at 0x5bb1c2cc00 (0 bytes into a 1024-byte allocation at 0x5bb1c2cc00) by thread 32490 here:
 #0 0x5bb5b0bab8  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbab8) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #1 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #2 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #3 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
0x5bb1c2cc00 was deallocated by thread 32490 here:
 #0 0x5b01d56308  (/lib/ld-musl-aarch64.so.1+0x157308) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5b01d4e634  (/lib/ld-musl-aarch64.so.1+0x14f634) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #2 0x5bb5b0bab0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbab0) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #3 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #4 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #5 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
0x5bb1c2cc00 was allocated by thread 32490 here:
 #0 0x5b01d56308  (/lib/ld-musl-aarch64.so.1+0x157308) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5b01d4e304  (/lib/ld-musl-aarch64.so.1+0x14f304) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #2 0x5b01d717ec  (/lib/ld-musl-aarch64.so.1+0x1727ec) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #3 0x5b01dfc4a0  (/lib/ld-musl-aarch64.so.1+0x1fd4a0) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #4 0x5bb5b0ba84  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xba84) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #5 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #6 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #7 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
*** End GWP-ASan report ***
```

**Solution**

1. Ensure that the heap memory is freed after the last use, or all dangling references are cleared after the memory is freed. After the memory is freed, do not access the memory through the original pointer or other alias pointers.

2. Use smart pointers to automatically manage the lifecycle.

**Suggestion**

1. Preferentially use smart pointers to manage the lifecycle of C++ code.

2. After freeing memory, set the pointer to **nullptr** as soon as possible to reduce the risk of using a dangling pointer.

3. Clearly define the scope and lifecycle of temporary variables. Do not pass the address of a local object, a pointer to a temporary object, or a pointer to a freed heap object outside its intended scope.

4. Avoid storing raw pointers in asynchronous callbacks, thread tasks, or caches. If storing a raw pointer is necessary, ensure that the lifecycle of the referenced object is clearly defined.

#### Double-Free

**Background**

Double-free occurs when the heap memory is freed twice. After the first free operation, the pointer becomes invalid. If the program calls **free** or **delete** again, the heap data structure will be corrupted, causing an exception. During memory freeing, GWP-ASan checks the data in **meta**. If the address has been marked as freed, an exception signal is triggered and the double-free error is reported.

**Sample code**

```
static napi_value DoubleFree([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    int count = 3000;
    int size = 64;
    for (int i = 0; i < count; i++) {
        char* p = static_cast<char*>(malloc(size));
        // For more details to IsInGwpAsanGuard, please refer to the document 'Instruction'.
        if (!IsInGwpAsanGuard(p)) {
            continue;
        }
        free(p);
        free(p);
    }
    return {};
}
```

**Impact**

The same memory is repeatedly freed. As a result, the program has security vulnerabilities and may crash.

**Troubleshooting**

The double-free error log generally contains the following fields:

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Double Free at xxx (a xx-byte allocation) by thread xxx here:  // Call stack of the second memory freeing
......
xxx was deallocated by thread xxx here:  // Call stack of the first memory freeing
......
xxx was allocated by thread xxx here:  // Call back of the memory allocation
......
```

If the project code is available, enable GWP-ASan and run the code in debug mode to reproduce the double-free error. Click the call stack hyperlink in the fault log to locate the code line. You can also decompile the code to parse the specific code and determine the root cause.

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Double Free at 0x5bb1c1e000 (a 64-byte allocation) by thread 32252 here:
 #0 0x5b01d4e5e0  (/lib/ld-musl-aarch64.so.1+0x14f5e0) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5bb5d4ba14  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xba14) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #2 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #3 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #4 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
0x5bb1c1e000 was deallocated by thread 32252 here:
 #0 0x5b01d56308  (/lib/ld-musl-aarch64.so.1+0x157308) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5b01d4e634  (/lib/ld-musl-aarch64.so.1+0x14f634) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #2 0x5bb5d4ba0c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xba0c) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #3 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #4 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #5 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
0x5bb1c1e000 was allocated by thread 32252 here:
 #0 0x5b01d56308  (/lib/ld-musl-aarch64.so.1+0x157308) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5b01d4e304  (/lib/ld-musl-aarch64.so.1+0x14f304) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #2 0x5b01d717ec  (/lib/ld-musl-aarch64.so.1+0x1727ec) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #3 0x5b01dfc4a0  (/lib/ld-musl-aarch64.so.1+0x1fd4a0) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #4 0x5bb5d4b9ec  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb9ec) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #5 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #6 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #7 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
*** End GWP-ASan report ***
```

**Solution**

Confirm the two freeing call stacks of the same memory, determine the unique freeing owner, delete the duplicate freeing logic, or set the memory to null after freeing.

**Suggestion**

1. Preferentially use smart pointers to manage the lifecycle of C++ code.

2. Avoid freeing raw pointers in multiple places.

3. Specify the pointer ownership in API, multi-thread, and asynchronous scenarios.

#### Invalid-Free-Left

**Background**

The invalid-free-left error usually indicates that the pointer passed when the program calls **free**/**delete** is not the start address of a valid heap block, but a location that is smaller than the start address of the memory block. When **free(ptr)** is called, GWP-ASan checks the address of **ptr**. If **ptr** falls within the range of the left guard page, GWP-ASan identifies the invalid free and reports an invalid-free-left error.

**Sample code**

```
static napi_value InvalidFreeLeft([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    int count = 3000;
    int size = 16;
    for (int i = 0; i < count; i++) {
        char* p = static_cast<char*>(malloc(size));
        // For more details to IsInGwpAsanGuard, please refer to the document 'Instruction'.
        if (!IsInGwpAsanGuard(p)) {
            continue;
        }
        free(p - 1);
    }
    return {};
}
```

**Impact**

A memory address smaller than the start address of **allocation** is freed. As a result, the program has security vulnerabilities and may crash.

**Troubleshooting**

The invalid-free-left error log generally contains the following fields:

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Invalid (Wild) Free at xxx(xxx byte to the left of a xxx-byte allocation at xxx) by thread xxx here: // Call stack of freeing the invalid memory address
 ......
xxx was allocated by thread xxx here: // Call back of the memory allocation
......
```

If the project code is available, enable GWP-ASan and run the code in debug mode to reproduce the invalid-free-left error. Click the call stack hyperlink in the fault log to locate the error code line. You can also decompile the code to parse the specific code line and analyze the root cause.

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Invalid (Wild) Free at 0x5bb1c18fef (1 byte to the left of a 16-byte allocation at 0x5bb1c18ff0) by thread 39823 here:
 #0 0x5b01d4e57c  (/lib/ld-musl-aarch64.so.1+0x14f57c) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5bb59cbb4c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbb4c) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #2 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #3 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #4 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
0x5bb1c18fef was allocated by thread 39823 here:
 #0 0x5b01d56308  (/lib/ld-musl-aarch64.so.1+0x157308) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5b01d4e304  (/lib/ld-musl-aarch64.so.1+0x14f304) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #2 0x5b01d717ec  (/lib/ld-musl-aarch64.so.1+0x1727ec) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #3 0x5b01dfc4a0  (/lib/ld-musl-aarch64.so.1+0x1fd4a0) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #4 0x5bb59cbb28  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbb28) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #5 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #6 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #7 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
*** End GWP-ASan report ***
```

**Solution**

Check whether the pointer to be freed is on the left side of the start address of the memory block. Correct the pointer offset to ensure that only the original pointer is freed.

**Suggestion**

1. Ensure that memory allocation and freeing are paired.

2. Avoid freeing the pointer to an offset address.

3. Preferentially use smart pointers to manage the lifecycle.

#### Invalid-Free-Right

**Background**

The invalid-free-right error indicates that the pointer freed by the program is on the "right" side of an allocated memory block. That is, the address is greater than the end position of the heap block and is not a valid allocation start address. When **free(ptr)** is called, GWP-ASan checks **ptr**. If **ptr** falls within the range of the right guard page, an invalid-free-right error is triggered.

**Sample code**

```
static napi_value InvalidFreeRight([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    int count = 3000;
    int size = 16;
    for (int i = 0; i < count; i++) {
        char* p = static_cast<char*>(malloc(size));
        // For more details to IsInGwpAsanGuard, please refer to the document 'Instruction'.
        if (!IsInGwpAsanGuard(p)) {
            continue;
        }
        free(p + 1);
    }
    return {};
}
```

**Impact**

A memory address beyond the start address range of the allocation is freed. Generally, the offset pointer is freed. As a result, the program has security vulnerabilities and crash risks.

**Troubleshooting**

The invalid-free-right error log contains the following fields:

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Invalid (Wild) Free at xxx(xxx byte to the right of a xxx-byte allocation at xxx) by thread xxx here:  // Call stack of freeing the invalid memory address
......
xxx was allocated by thread xxx here:  // Call stack of the initial memory allocation
......
```

If the project code is available, enable GWP-ASan and run the code in debug mode to reproduce the invalid-free-right error. Click the hyperlink in the fault log stack to locate the error code line. You can also decompile the code to parse the specific error location and analyze the root cause based on the code.

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Invalid (Wild) Free at 0x5bb1c2c001 (1 byte to the right of a 16-byte allocation at 0x5bb1c2c000) by thread 42272 here:
 #0 0x5b01d4e57c  (/lib/ld-musl-aarch64.so.1+0x14f57c) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5bb5c0bbe0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbbe0) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #2 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #3 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #4 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
0x5bb1c2c001 was allocated by thread 42272 here:
 #0 0x5b01d56308  (/lib/ld-musl-aarch64.so.1+0x157308) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5b01d4e304  (/lib/ld-musl-aarch64.so.1+0x14f304) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #2 0x5b01d717ec  (/lib/ld-musl-aarch64.so.1+0x1727ec) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #3 0x5b01dfc4a0  (/lib/ld-musl-aarch64.so.1+0x1fd4a0) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #4 0x5bb5c0bbbc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbbbc) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #5 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #6 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #7 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
*** End GWP-ASan report ***
```

**Solution**

Check whether the pointer to be freed is on the right side of the allocated memory block or at the tail offset position. Correct the pointer increment or out-of-bounds calculation to ensure that only the original pointer returned by the allocation function is freed.

**Suggestion**

1. You are advised to use smart pointers to manage the lifecycle to avoid manual memory management.

2. Avoid freeing the pointer to an offset address.

#### Buffer Overflow

**Background**

The buffer overflow (heap memory access out of bounds) occurs when a program allocates a heap memory segment and later accesses it beyond the valid range of the heap object due to errors in subscript, offset, length, or object size calculation. GWP-ASan places the sampled heap object in a special protection area. When a program accesses the right guard page outside the object boundary, a buffer overflow exception is immediately detected.

**Sample code**

```
static napi_value BufferOverflow([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    int count = 3000;
    int bufferSize = 512;
    int overSize = 128;
    for (int i = 0; i < count; ++i) {
        int* buffer = static_cast<int*>(malloc(bufferSize));
        if (buffer == nullptr) {
            continue;
        }
        // For more details to IsInGwpAsanGuard, please refer to the document 'Instruction'.
        if (!IsInGwpAsanGuard(buffer)) {
            continue;
        }
        buffer[overSize] = 0;
        free(buffer);
    }
    return {};
}
```

**Impact**

If the accessed heap memory exceeds the upper boundary, the program may have security vulnerabilities and crash risks.

**Troubleshooting**

The buffer overflow log contains the following fields:

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Buffer Overflow at xxx(xxx bytes to the right of a xxx-byte allocation at xxx) by thread xxx here:   // Call stack of the heap memory overflow
......
xxx was allocated by thread xxx here:  // Call stack of the memory allocation
......
```

If the project code exists, enable GWP-ASan detection and run the code in debug mode to reproduce the buffer overflow exception. Click the hyperlink in the fault log stack to locate the error code, or decompile the code to obtain the specific code line and further locate the root cause.

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Buffer Overflow at 0x5bb1c23000 (512 bytes to the right of a 512-byte allocation at 0x5bb1c22e00) by thread 48379 here:
 #0 0x5bb560bc98  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbc98) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #1 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #2 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #3 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
0x5bb1c23000 was allocated by thread 48379 here:
 #0 0x5b01d56308  (/lib/ld-musl-aarch64.so.1+0x157308) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5b01d4e304  (/lib/ld-musl-aarch64.so.1+0x14f304) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #2 0x5b01d717ec  (/lib/ld-musl-aarch64.so.1+0x1727ec) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #3 0x5b01dfc4a0  (/lib/ld-musl-aarch64.so.1+0x1fd4a0) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #4 0x5bb560bc58  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbc58) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #5 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #6 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #7 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
*** End GWP-ASan report ***
```

**Solution**

Determine the position of the out-of-bounds write and the buffer size, and correct the index, loop boundary, length calculation, or copy length to ensure that the write does not exceed the right boundary of the buffer.

**Suggestion**

1. Before accessing an array or buffer, check whether the subscript, offset, and loop boundary are within the valid range.

2. When using APIs such as **memcpy**, **memmove**, **memset**, and **strcpy**, ensure that the length parameter does not exceed the actual size of the destination buffer to avoid out-of-bounds reads or writes caused by incorrect length calculation.

#### Buffer Underflow

**Background**

The buffer underflow (underflow of heap memory access) occurs when a program accesses an address before the left boundary of an allocated heap memory block. Common causes include negative array subscript and incorrect pointer offset calculation. The sampled heap object is placed in a special protection area. When the program accesses the left guard page outside the object boundary, GWP-ASan detects an exception and generates a buffer underflow fault log.

**Sample code**

```
static napi_value BufferUnderflow([[maybe_unused]] napi_env env, [[maybe_unused]] napi_callback_info info)
{
    int count = 3000;
    int bufferSize = 4096;
    int underFlow = -1;
    for (int i = 0; i < count; ++i) {
        int* buffer = static_cast<int*>(malloc(bufferSize));
        if (buffer == nullptr) {
            continue;
        }
        // For more details to IsInGwpAsanGuard, please refer to the document 'Instruction'.
        if (!IsInGwpAsanGuard(buffer)) {
            continue;
        }
        buffer[underFlow] = 0;
        free(buffer);
    }
    return {};
}
```

**Impact**

If the accessed heap memory exceeds the lower boundary, the program may have security vulnerabilities and crash risks.

**Troubleshooting**

The buffer underflow log contains the following fields:

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Buffer Underflow at xxx (xxx bytes to the left of a xxx-byte allocation at xxx) by thread xxx here:   // Call stack of the heap memory underflow
......
xxx was allocated by thread xxx here:  // Call stack of the memory allocation
......
```

If the project code exists, enable GWP-ASan detection and run the code in debug mode to reproduce the buffer underflow exception. Click the hyperlink in the stack to locate the error code, or decompile the code to parse the specific code line and further locate the root cause.

```
Reason:GWP-ASAN
*** GWP-ASan detected a memory error ***
Buffer Underflow at 0x5bb1c29ffc (4 bytes to the left of a 4096-byte allocation at 0x5bb1c2a000) by thread 50893 here:
 #0 0x5bb4f8bd58  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbd58) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #1 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #2 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #3 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
0x5bb1c29ffc was allocated by thread 50893 here:
 #0 0x5b01d56308  (/lib/ld-musl-aarch64.so.1+0x157308) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #1 0x5b01d4e304  (/lib/ld-musl-aarch64.so.1+0x14f304) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #2 0x5b01d717ec  (/lib/ld-musl-aarch64.so.1+0x1727ec) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #3 0x5b01dfc4a0  (/lib/ld-musl-aarch64.so.1+0x1fd4a0) (BuildId: 0a18abca27f391c78e76aa767de106a3)
 #4 0x5bb4f8bd18  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbd18) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
 #5 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
 #6 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
 #7 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
*** End GWP-ASan report ***
```

**Solution**

Check the pointer arithmetic operation. Verify the index value and check whether there is a negative index.

**Suggestion**

1. Reduce the use of raw pointers and use iterators or indexes for access instead.

2. Strictly verify that the input offset is within the valid range.

GWP-ASan randomly samples some malloc and new operations and uses the GWP-ASan allocator. When an exception occurs, the program accesses these guard pages to trigger detection. **IsInGwpAsanGuard()** is used to check whether a given pointer is located in the guard page of GWP-ASan. After this function is called, you can be sure that the exception is captured by GWP-ASan and not by the native system allocator. This ensures that the GWP-ASan exception can be reliably reproduced during debugging. Sample code:

```
template<typename T>
static bool IsInGwpAsanGuard(T* ptr)
{
    constexpr size_t lineSize = 512;
    const char* mapsPath = "/proc/self/maps";
    const char* guardTag = "[anon:GWP-ASan Guard Page]";
    struct Range { uintptr_t start, end; };
    static std::vector<Range> ranges;
    static bool initialized = false;

    if (!initialized) {
        FILE* fp = fopen(mapsPath, "r");
        if (!fp) {
            return false;
        }
        char line[lineSize];
        while (fgets(line, sizeof(line), fp)) {
            uintptr_t lineStart;
            uintptr_t lineEnd;
            char dash = '\0';
            if (!strstr(line, guardTag)) {
                continue;
            }
            std::stringstream ss(line);
            if (!(ss >> std::hex >> lineStart >> dash >> lineEnd)) {
                continue;
            }
            if (dash != '-') {
                continue;
            }
            ranges.push_back({lineStart, lineEnd});
        }
        fclose(fp);
        initialized = true;
    }

    // Check whether ptr is within the Guard Page range.
    uintptr_t addr = reinterpret_cast<uintptr_t>(ptr);
    for (const auto& r : ranges) {
        if (addr >= r.start && addr < r.end) {
            return true;
        }
    }
    return false;
}
```

#### Log Specifications and Log Retrieval Methods

For details, see [How to Obtain Logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-guidelines#how-to-obtain-logs) and [GWP-ASan Log Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-guidelines#gwp-asan-log-specifications).
