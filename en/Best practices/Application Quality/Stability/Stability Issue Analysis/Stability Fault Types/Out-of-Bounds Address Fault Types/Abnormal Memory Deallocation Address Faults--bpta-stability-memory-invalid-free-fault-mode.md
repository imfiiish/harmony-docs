---
title: "Abnormal Memory Deallocation Address Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-memory-invalid-free-fault-mode
fileName: bpta-stability-memory-invalid-free-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Out-of-Bounds Address Fault Types"
updated: "2026-11-23 13:54:01"
---
# Abnormal Memory Deallocation Address Faults

The start address of a valid heap memory object must be passed for memory deallocation. If the passed address is an offset address, an uninitialized pointer, a wild pointer, or a non-heap memory address, the memory will be illegally deallocated. Such problems may directly trigger a crash in the deallocation API, or may corrupt the heap memory management structure. Subsequently, the problem is exposed during memory allocation or deallocation in other modules, making it difficult to trace the fault at the scene. After the detection capability is enabled, the system can detect errors upon invalid deallocation and record the call stack at the scene.

Based on typical cases of the AddressSanitizer (ASan) and GWP-ASan Will Provide Allocation SANity (GWP-ASan), this topic describes the log characteristics and locating methods for memory deallocation address errors, including:

- Invalid Address for ASan Heap Memory Deallocation
- Invalid Address for GWP-ASan Heap Memory Deallocation

#### Invalid Address for ASan Heap Memory Deallocation

#### Root Cause

An invalid address for heap memory deallocation means that an invalid heap memory block address is passed when the heap memory is freed. The root cause is that when the program calls the **free()**, **delete**, or **delete[]** function, an uninitialized pointer (non-zero) or a wild pointer is passed, or the allocated memory block is freed repeatedly. As a result, the memory fails to be freed. After [ASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-asan#section111599216114) for an app, the ASan checks whether the address to be freed is the start address of a valid allocation block based on the metadata of the allocator and whether the memory block has been freed. Once an exception is detected, a bad-free error is triggered and the program exits.

#### Problem Analysis

This type of problem may be caused by the following:

1. A wild pointer is passed, causing a deallocation failure.
2. An uninitialized pointer is passed, causing a deallocation failure.
3. A deallocated memory address is passed, causing a deallocation failure (or a double free error is reported).

The analysis process is as follows:

1. Check the key error fields in the ASan log to determine the fault type and whether the keyword is **bad-free**.
2. Analyze the error stack, determine the exception location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Analyze the allocation stack, determine the allocated memory object where the invalid address is located, and use parsing tools such as llvm-addr2line to locate the definition function of the object that is accessed abnormally. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Analyze the control flow path of the invalid heap memory deallocation address based on the location where the error is triggered and the object that is accessed abnormally.

#### Keywords

The keyword in the log for this type of issue is **bad-free**. After determining the fault type, analyze the invalid memory deallocation stack, the memory allocation stack, and the offset between the invalid deallocation address and the start address of the allocated memory object.

#### Case Analysis

**Case 1**: Invalid heap memory deallocation caused by pointer offset

**Symptom**

When the service code is triggered, the app crashes and exits, and an ASan fault log is generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: According to the
  Reason:bad-free
  and
  ERROR: AddressSanitizer: attempting free on address which was not malloc
  fields, the heap memory deallocation address is invalid.
  ```
  module name:xxx
  Version:1.0.1
  Pid:37322
  Uid:20020216
  Reason:bad-free
  ==appspawn==37322==AddressSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  =================================================================
  ==appspawn==37322==ERROR: AddressSanitizer: attempting free on address which was not malloc()-ed: 0x00260102d044 in thread T0 (xample.dfx_test)
      #0 0x690d8df164  (/system/lib64/libclang_rt.asan.so+0xdf164) (BuildId: e535b144d2e5a0b26e777a78001e130175ae94be)
      #1 0x6abe7480cc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3c80cc) (BuildId: 4df2aaa9582493fb12c1d514bd77091a7113d24f)
      #2 0x6992be7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
  
  0x00260102d044 is located 4 bytes inside of 100-byte region [0x00260102d040,0x00260102d0a4)
  allocated by thread T0 (xample.dfx_test) here:
      #0 0x690d8df2b8  (/system/lib64/libclang_rt.asan.so+0xdf2b8) (BuildId: e535b144d2e5a0b26e777a78001e130175ae94be)
      #1 0x6abe7480bc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3c80bc) (BuildId: 4df2aaa9582493fb12c1d514bd77091a7113d24f)
      #2 0x6992be7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
      #3 0x7fbfa429f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
      #4 0x7fbf096900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
  
  SUMMARY: AddressSanitizer: bad-free (/system/lib64/libclang_rt.asan.so+0xdb870) (BuildId: e535b144d2e5a0b26e777a78001e130175ae94be)
  ```
2. Analyze the error stack to determine the location where the error is triggered.
  Evidence 2:
  ```
  ==appspawn==37322==ERROR: AddressSanitizer: attempting free on address which was not malloc()-ed: 0x00260102d044 in thread T0 (xample.dfx_test)
      #0 0x690d8df164  (/system/lib64/libclang_rt.asan.so+0xdf164) (BuildId: e535b144d2e5a0b26e777a78001e130175ae94be)
      #1 TriggerInvalidFree(napi_env__*, napi_callback_info__*) at (xxx/entry/src/main/cpp/common/xsan/XsanTest.cpp:236)
      #2 0x6992be7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
  ```
  Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #1 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). As shown in the following figure, the error is triggered by the code in line 236 of **XsanTest.cpp**. According to the code, the error is triggered when **free((int *)ptr + 1)** is executed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/3fRhS_fhR32uQ0UjDe4nCg/en-us_image_0000002824004525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=3949558E68860BE0C370C3C04FA026DABA57B04A55D2B25F1EFD659AF7B23166)
3. Analyze the allocation stack to determine the allocated memory object where the invalid address is located.
  Evidence 3: The log shows that the address **0x00260102d044** to be freed is located within an allocated memory object [**0x00260102d040**, **0x00260102d0a4**) of 100 bytes, with an offset of 4 bytes to the right of the object's start address.
  ```
  0x00260102d044 is located 4 bytes inside of 100-byte region [0x00260102d040,0x00260102d0a4)
  allocated by thread T0 (xample.dfx_test) here:
      #0 0x690d8df2b8  (/system/lib64/libclang_rt.asan.so+0xdf2b8) (BuildId: e535b144d2e5a0b26e777a78001e130175ae94be)
      #1 TriggerInvalidFree(napi_env__*, napi_callback_info__*) at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:235)
      #2 0x6992be7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
      #3 0x7fbfa429f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
      #4 0x7fbf096900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
  ```
  Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #1 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The parsing result is shown in the following figure. It can be confirmed that the memory allocation location is in line 235 of the code.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1/v3/_dWam6xiQCS6FU8U-nZl3w/en-us_image_0000002795404552.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=04BAC449E0D3CC0C96E4047CE4DEBF12AD4A7E42232604F9EB852C2226AAC62C)
4. Analyze the control flow path of the invalid heap memory deallocation address, as shown in the following figure.
  1. Define the local pointer object ptr in the function, allocate 100-byte memory, and assign the address to ptr.
  2. The invalid address pointed to by ptr+1 is freed, causing the ASan allocator to detect an error.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/GONyKEAET-y4apYp8YDIxg/en-us_image_0000002795564492.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E5ABE72BC894A24F77583BE414DCDBEFB20CCF66C441D0C0C55F5C6814C2525)

**Conclusion and summary**

Root cause: In the function **TriggerInvalidFree()**, the **free()** function frees the address after the pointer operation offset, instead of the original address returned by **malloc()**.

**Suggestion**

When fixing this type of issue, pay attention to the following:

The allocated address must be same as the freed address. The address to be freed must be the original address returned by **malloc()**. The address after the offset operation cannot be directly freed.

#### Invalid Address for GWP-ASan Heap Memory Deallocation

#### Root Cause

GWP-ASan is a lightweight detection mechanism used to detect heap memory errors. The **Invalid Free** error essentially means that when a program calls a function such as **free()**, **delete**, or **delete[]**, to free an address, the input address is not a valid start address of the heap memory. When [GWP-ASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gwpasan-detection#section2735718353) for an app, it samples heap memory allocations during runtime, places the sampled object into a protected memory pool, and records the start address, size, allocation stack, and deallocation stack of the objects. If the address to be freed is outside the scope of the sampled object or is not a valid start address of the object, GWP-ASan generates an **Invalid (Wild) Free** error log.

#### Problem Analysis

This type of problem may be caused by the following:

1. A wild pointer is passed, causing a deallocation failure.
2. An uninitialized pointer is passed, causing a deallocation failure.
3. A deallocated memory address is passed, causing a deallocation failure (or a double free error is reported).

The analysis process is as follows:

1. View the GWP-ASan fault log and check whether the fault type contains the keyword **Invalid (Wild) Free**. If so, the heap memory deallocation address is invalid.
2. Determine the position where the invalid address is freed. **xx byte to the left/right of a xx-byte allocation at xxx** indicates that the invalid address is freed on the left or right of the memory address.
3. Determine the memory allocation stack and memory deallocation stack. Use the llvm-addr2line tool to locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Restore the lifecycle of the pointer, and allocation stack to determine the root cause.

#### Keywords

After confirming that the problem is caused by an invalid heap memory deallocation address, check the invalid address release stack (**Invalid (Wild) Free at**) and allocation stack (**was allocated**), and analyze the call stack code on the service side.

#### Case Analysis

**Case 1**: Invalid heap memory deallocation caused by pointer offset

**Symptom**

When the service code is triggered, the app generates a GWP-ASan fault log, which shows **Invalid (Wild) Free**.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log clearly shows **Invalid (Wild) Free**, indicating that the heap memory deallocation address is invalid.
  ```
  Module name:xxx
  Version:1.0.0
  Pid:24914
  Uid:20020211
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
  Reason:GWP-ASAN
  *** End GWP-ASan report ***
  ```
2. Determine the position where the invalid address is freed.
  Evidence 2:
  ```
  Invalid (Wild) Free at 0x5bb1c18fef (1 byte to the left of a 16-byte allocation at 0x5bb1c18ff0) by thread 39823 here:
  ```
  **1 byte to the left of** indicates that the invalid free address is 1 byte to the left of the memory start address **0x5bb1c18ff0**, that is, **0x5bb1c18fef**. **1 byte to the right of** indicates that the invalid free address is 1 byte to the right of the memory start address.
3. Confirm the invalid address deallocation stack (**Invalid (Wild) Free at**) and allocation stack (**was allocated**), and parse the corresponding code.
  Evidence 3:
  ```
  Invalid (Wild) Free at 0x5bb1c18fef (1 byte to the left of a 16-byte allocation at 0x5bb1c18ff0) by thread 39823 here:
   #0 0x5b01d4e57c  (/lib/ld-musl-aarch64.so.1+0x14f57c) (BuildId: 0a18abca27f391c78e76aa767de106a3)
   #1 0x5bb59cbb4c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbb4c) (BuildId: c9afeef4cf1ebf1e492c5886301054bc0f959cfe)
   #2 0x5b8e730a20  (/system/lib64/platformsdk/libace_napi.z.so+0x70a20) (BuildId: c902a8d91b50f7a25686415edf933520)
   #3 0x5ba828d1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8c1e8)
   #4 0x5ba787edac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
  ```
  Use the llvm-addr2line tool to parse the stack. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). As shown in the following figure, position 1 is the top of the memory allocation stack, and position 2 is the top of the invalid address deallocation stack.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/rfgH1oLrQ1i5aJqlSfNguQ/en-us_image_0000002824004523.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D22D48D621BDB5AF0388B1F6894BDAEB53FAAF73DDDF399BED7227F419959E79)
4. Restore the lifecycle of the memory object, and allocation stack to determine the root cause.
  After parsing the code, it is determined that **p** allocates 16-byte memory with the start address **0x5bb1c18ff0**. However, the address released is an invalid address that is 1 byte to the left of the start address of **p**, that is, **0x5bb1c18fef**, not the original address returned.

**Conclusion and summary**

Root cause: In the **InvalidFreeLeft()** function, **free()** passes an invalid address after the offset instead of the original address returned by **malloc()**. As a result, the address to be freed is invalid.

**Suggestion**

When fixing this type of issue, pay attention to the following:

1. The allocated address must be same as the freed address, and the original address must be freed.
2. Use cursor as the moving pointer. The ownership pointer owner cannot be moved.
