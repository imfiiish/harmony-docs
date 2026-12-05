---
title: "Repeated Memory Deallocation Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-memory-double-free-fault-mode
fileName: bpta-stability-memory-double-free-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Out-of-Bounds Address Fault Types"
updated: "2026-11-23 13:53:59"
---
# Repeated Memory Deallocation Faults

After a block of heap memory is freed, if the program frees the memory again through the original pointer or another alias pointer, the heap memory will be repeatedly freed. Such problems may corrupt the heap memory management structure, causing an immediate app crash or subsequent random errors at irrelevant locations, making it generally difficult to trace the fault at the scene. After the out-of-bounds address detection capability is enabled, the system can detect the error when repeated deallocation occurs and record the call stacks for memory allocation, first deallocation, and repeated deallocation.

Based on typical cases of Hardware-assisted AddressSanitizer (HWASan), AddressSanitizer (ASan), and GWP-ASan Will Provide Allocation SANity (GWP-ASan), this topic describes the log characteristics and locating methods, including:

- Repeated Heap Memory Deallocation of HWASan
- Repeated Heap Memory Deallocation of ASan
- Repeated Heap Memory Deallocation of GWP-ASan

#### Repeated Heap Memory Deallocation of HWASan

#### Root Cause

Repeated heap memory deallocation is a sub-mode of the HWASan use-after-free error. This means that the same heap memory allocated using **malloc()**, **new()**, c**alloc()**, **realloc()**, or other methods is deallocated again after being deallocated, resulting in repeated heap memory deallocation. This issue is essentially caused by the disordered ownership management of the same memory. Multiple paths, objects, or threads believe they have the permission to deallocate the memory. After [HWASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hwasan#section38898177587) for an app, the HWASan verifies the pointer and memory label during memory deallocation. Once the HWASan detects that the program attempts to deallocate a memory object that has already been deallocated, the app triggers an invalid-free error and exits.

#### Problem Analysis

The possible causes are as follows:

1. After the memory block is deallocated in the context, the pointer variable that stores the address is not cleared. As a result, the deallocation operation is triggered again in the subsequent process.
2. In a shared scenario, the memory address is stored in multiple places. After the memory block is deallocated in the current context, the pointers stored in other places are not cleared. As a result, the deallocation operation is triggered again in other contexts.

The analysis process is as follows:

1. Check the key error fields in the HWASan log to determine the fault type. Check whether the error is use-after-free and **ERROR: HWAddressSanitizer: invalid-free** is contained in the log.
2. Analyze the error stack, determine the exception location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Analyze the allocation stack and the first release stack to identify the memory object that is repeatedly released. Use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Analyze the control flow path of repeated heap memory deallocation based on the memory allocation location, first deallocation location, and abnormal deallocation location.

#### Keywords

The keywords in the log for this type of issue are **use-after-free** and **ERROR: HWAddressSanitizer: invalid-free**. After confirming that the heap memory is repeatedly deallocated, analyze the call stack frame code on the service side first.

#### Case Analysis

**Case 1**: Consecutive repeated deallocation of pointers

**Symptom**

HWASan detection is triggered during app running, the app crashes, and HWASan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: According to the **Reason:use-after-free** and **ERROR: HWAddressSanitizer: invalid-free** fields, the error is repeated deallocation of heap memory.
  ```
  Device info:HUAWEI Pura 90 Pro
  Build info:MLN-AL00 6.1.0.120(SP8C00E120R3P1)
  Fingerprint:9bde5c83036ac7598576c9ebeca297ebd56e9899e7b143b88792579e4e5a5e16
  Timestamp:2026-05-13 21:40:11.951
  Module name:com.example.dfx_test
  Version:1.0.1
  Pid:23641
  Uid:20020216
  Reason:use-after-free
  ==appspawn==23641==ERROR: HWAddressSanitizer: invalid-free on address 0x000400822a80 at pc 0x0067893a3d28 on thread 23641
  tags: cd/94 (ptr/mem)
      #0 0x67893a3d28  (/system/lib64/libclang_rt.hwasan.so+0x23d28) (BuildId: 75d3a57a5341c45a993cce5a48e37c42a9c6157f)
      #1 0x685b024758  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2e4758) (BuildId: dfeb41cd84e19d2f6d0e1b2c4799953839391478)
      #2 0x68397e7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
      #3 0x6856ef29f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
      #4 0x6856546900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
  
  [0x000400822a80,0x000400822b00) is a small unallocated heap chunk; size: 128 offset: 0, Allocated By 23641
  
  Potential Cause: use-after-free
  0x000400822a80 (rb[0] tags:cd) is located 0 bytes inside of 100-byte region [0x000400822a80,0x000400822ae4)
  freed by thread 23641 here:
      #0 0x67893a3d28  (/system/lib64/libclang_rt.hwasan.so+0x23d28) (BuildId: 75d3a57a5341c45a993cce5a48e37c42a9c6157f)
      #1 0x685b024748  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2e4748) (BuildId: dfeb41cd84e19d2f6d0e1b2c4799953839391478)
      #2 0x68397e7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
      #3 0x6856ef29f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
      #4 0x6856546900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
  
  previously allocated by thread 23641 here:
      #0 0x67893a44ac  (/system/lib64/libclang_rt.hwasan.so+0x244ac) (BuildId: 75d3a57a5341c45a993cce5a48e37c42a9c6157f)
      #1 0x685b024708  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2e4708) (BuildId: dfeb41cd84e19d2f6d0e1b2c4799953839391478)
      #2 0x68397e7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
      #3 0x6856ef29f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
      #4 0x6856546900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
  ```
2. Analyze the error stack to determine the location where the error is triggered.
  Evidence 2:
  ```
  ==appspawn==23641==ERROR: HWAddressSanitizer: invalid-free on address 0x000400822a80 at pc 0x0067893a3d28 on thread 23641
  tags: cd/94 (ptr/mem)
      #0 0x67893a3d28  (/system/lib64/libclang_rt.hwasan.so+0x23d28) (BuildId: 75d3a57a5341c45a993cce5a48e37c42a9c6157f)
      #1 (anonymous namespace)::DoubleFree() at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:131)
      #2 0x68397e7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
      #3 0x6856ef29f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
      #4 0x6856546900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
  ```
  Use the llvm-addr2line tool or the stack tracing and analysis tool of DevEco Studio to perform symbolization on the service stack frames in the error stack and locate the specific source code. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The sample code is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/Sv7-qLqCRQ-eIt4y5GsIQw/en-us_image_0000002824005561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA720F02898EC3E5D6D43B970CC95B5D1D52A822CBEECECDC240F37DA641E28A)
  The error stack is located in line 131 of **XsanTest.cpp**. According to the source code, the invalid-free error is triggered when the program calls **free(ptr)**.
3. Analyze the allocation stack and the first deallocation stack to confirm that the memory object is deallocated repeatedly.
  Evidence 3:
  ```
  Potential Cause: use-after-free
  0x000400822a80 (rb[0] tags:cd) is located 0 bytes inside of 100-byte region [0x000400822a80,0x000400822ae4)
  freed by thread 23641 here:
      #0 0x67893a3d28  (/system/lib64/libclang_rt.hwasan.so+0x23d28) (BuildId: 75d3a57a5341c45a993cce5a48e37c42a9c6157f)
      #1 (anonymous namespace)::DoubleFree() at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:130)
      #2 0x68397e7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
      #3 0x6856ef29f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
      #4 0x6856546900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
  
  previously allocated by thread 23641 here:
      #0 0x67893a44ac  (/system/lib64/libclang_rt.hwasan.so+0x244ac) (BuildId: 75d3a57a5341c45a993cce5a48e37c42a9c6157f)
      #1 (anonymous namespace)::DoubleFree() at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:128)
      #2 0x68397e7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
      #3 0x6856ef29f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
      #4 0x6856546900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
  ```
  Use the llvm-addr2line tool or the stack tracing and analysis tool of DevEco Studio to perform symbolization on the service stack frames in the allocation stack and the first deallocation stack and locate the corresponding source code. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The sample code is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/AOeHCnpSSVqBUU9O0_doLg/en-us_image_0000002824005565.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=E871D28EBC9B681453EBCAE9CA60400E32782A20892FBF8B52533A9E14E2604E)
  The log shows that the memory address **0x000400822a80** is repeatedly deallocated. In the same thread 23641, **DoubleFree** is executed in line 128 of **XsanTest.cpp** to allocate the address, and then **DoubleFree** is executed in line 130 of **XsanTest.cpp** to deallocate the address for the first time. The abnormal address **0x000400822a80** in the log is exactly the start address of the 100-byte memory area [**0x000400822a80**, **0x000400822ae4**). **located 0 bytes inside** indicates that the first address of the memory object is used for the deallocation operation, which is consistent with the memory object allocated and deallocated in the source code.
4. Analyze the control flow path, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/TxlIiNVyQRekIelyaBWcIg/en-us_image_0000002795565538.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2AB97B6453383345EDCDC7092B8824E58448C3F3258C2F3550B94BBB478B36B)
  1. Define the local pointer object ptr in the function, allocate 100-byte memory, and assign the address to ptr.
  2. After ptr is released for the first time, ptr is not set to nullptr.
  3. When ptr is released for the second time, the memory block to which ptr points has already been released, triggering an error.

**Conclusion and summary**

This problem occurs because the **DoubleFree** function releases the same heap memory twice. The memory becomes invalid after **free(ptr)** is called for the first time. The subsequent code then releases the memory again by using **ptr** that stores the original address, triggering an error.

**Suggestion**

The logic for repeated deallocation should be deleted to ensure that each heap memory block is released only once by a specific owner. After the deallocation is complete, set the pointer to **nullptr** to reduce the risk of subsequent code using the original address. Note that setting the pointer to null only serves as a defense mechanism and cannot replace the correction of the repeated deallocation process.

**Case 2**: Repeated deallocation caused by confusion between local and global pointer ownership

**Symptom**

HWASan detection is triggered during app running, the app crashes, and HWASan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: According to the **Reason:use-after-free** and **ERROR: HWAddressSanitizer: invalid-free** fields, the error is repeated deallocation of heap memory.
  ```
  Device info:HUAWEI Mate 60 Pro
  Build info:ALN-AL80 6.1.0.117(SP6C00E115R4P9)
  Fingerprint:ffee3be633ec610ed0fbc22f313c40ca7a615188736ae1e27193be3ad8c990af
  Timestamp:2026-07-11 17:26:59.849
  Module name:com.example.dfxdemov2
  Version:1.0.0
  Pid:12312
  Uid:20020196
  Reason:use-after-free
  ==appspawn==12312==ERROR: HWAddressSanitizer: invalid-free on address 0x0004007e0b80 at pc 0x0059a74639d0 on thread 12312
  tags: b5/c8 (ptr/mem)
      #0 0x59a74639d0  (/system/lib64/libclang_rt.hwasan.so+0x239d0) (BuildId: e25762f8b6428463640ec8eb41402ab47437da60)
      #1 0x5a53994750  (/data/storage/el1/bundle/libs/arm64/libsanitizer.so+0x14750) (BuildId: 3e4ca65f32da827dab5a8383d810cf82e341097f)
      #2 0x5a53994690  (/data/storage/el1/bundle/libs/arm64/libsanitizer.so+0x14690) (BuildId: 3e4ca65f32da827dab5a8383d810cf82e341097f)
      #3 0x5a5398afc4  (/data/storage/el1/bundle/libs/arm64/libsanitizer.so+0xafc4) (BuildId: 3e4ca65f32da827dab5a8383d810cf82e341097f)
      #4 0x5a364a67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
      #5 0x5a4e7bf37c  (/system/lib64/module/arkcompiler/stub.an+0xe1537c)
      #6 0x5a4de10904  (/system/lib64/module/arkcompiler/stub.an+0x466904)
  
  [0x0004007e0b80,0x0004007e0c00) is a small unallocated heap chunk; size: 128 offset: 0, Allocated By 12312
  
  Potential Cause: use-after-free
  0x0004007e0b80 (rb[0] tags:b5) is located 0 bytes inside of 100-byte region [0x0004007e0b80,0x0004007e0be4)
  freed by thread 12312 here:
      #0 0x59a74639d0  (/system/lib64/libclang_rt.hwasan.so+0x239d0) (BuildId: e25762f8b6428463640ec8eb41402ab47437da60)
      #1 0x5a53994678  (/data/storage/el1/bundle/libs/arm64/libsanitizer.so+0x14678) (BuildId: 3e4ca65f32da827dab5a8383d810cf82e341097f)
      #2 0x5a5398afc4  (/data/storage/el1/bundle/libs/arm64/libsanitizer.so+0xafc4) (BuildId: 3e4ca65f32da827dab5a8383d810cf82e341097f)
      #3 0x5a364a67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
      #4 0x5a4e7bf37c  (/system/lib64/module/arkcompiler/stub.an+0xe1537c)
      #5 0x5a4de10904  (/system/lib64/module/arkcompiler/stub.an+0x466904)
  
  previously allocated by thread 12312 here:
      #0 0x59a74640b8  (/system/lib64/libclang_rt.hwasan.so+0x240b8) (BuildId: e25762f8b6428463640ec8eb41402ab47437da60)
      #1 0x5a539945fc  (/data/storage/el1/bundle/libs/arm64/libsanitizer.so+0x145fc) (BuildId: 3e4ca65f32da827dab5a8383d810cf82e341097f)
      #2 0x5a5398afc4  (/data/storage/el1/bundle/libs/arm64/libsanitizer.so+0xafc4) (BuildId: 3e4ca65f32da827dab5a8383d810cf82e341097f)
      #3 0x5a364a67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
      #4 0x5a4e7bf37c  (/system/lib64/module/arkcompiler/stub.an+0xe1537c)
      #5 0x5a4de10904  (/system/lib64/module/arkcompiler/stub.an+0x466904)
  ```
2. Analyze the error stack to determine the location where the error is triggered.
  Evidence 2:
  ```
  ==appspawn==12312==ERROR: HWAddressSanitizer: invalid-free on address 0x0004007e0b80 at pc 0x0059a74639d0 on thread 12312
  tags: b5/c8 (ptr/mem)
      #0 0x59a74639d0  (/system/lib64/libclang_rt.hwasan.so+0x239d0) (BuildId: e25762f8b6428463640ec8eb41402ab47437da60)
      #1 (anonymous namespace)::ClearSharedBuffer() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:202)
      #2 (anonymous namespace)::DoubleFreeShared() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:217)
      #3 (anonymous namespace)::TriggerHWAsanDoubleShared(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:223)
  ```
  Use the llvm-addr2line tool or the stack tracing and analysis tool of DevEco Studio to perform symbolization on the error stack and locate the corresponding source code. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The sample code is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/Jz497TZeRmCC_4tmvRa8HQ/en-us_image_0000002795405598.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=23C361E12F50D5E7269D0D2815A86A1BE01A36732DE7DBCE5CB5AF95746BF5A4)
  According to the source code analysis, an error is triggered when the program executes **free(g_sharedPtr)**. Although **g_sharedPtr** is not **nullptr**, the heap memory it points to has been released in the previous process.
3. Analyze the allocation stack and the first deallocation stack to confirm that the memory object is deallocated repeatedly.
  Evidence 3:
  ```
  Potential Cause: use-after-free
  0x0004007e0b80 (rb[0] tags:b5) is located 0 bytes inside of 100-byte region [0x0004007e0b80,0x0004007e0be4)
  freed by thread 12312 here:
      #0 0x59a74639d0  (/system/lib64/libclang_rt.hwasan.so+0x239d0) (BuildId: e25762f8b6428463640ec8eb41402ab47437da60)
      #1 (anonymous namespace)::DoubleFreeShared() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:215)
      #2 (anonymous namespace)::TriggerHWAsanDoubleShared(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:223)
      #3 0x5a364a67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
      #4 0x5a4e7bf37c  (/system/lib64/module/arkcompiler/stub.an+0xe1537c)
      #5 0x5a4de10904  (/system/lib64/module/arkcompiler/stub.an+0x466904)
  
  previously allocated by thread 12312 here:
      #0 0x59a74640b8  (/system/lib64/libclang_rt.hwasan.so+0x240b8) (BuildId: e25762f8b6428463640ec8eb41402ab47437da60)
      #1 (anonymous namespace)::DoubleFreeShared() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:210)
      #2 (anonymous namespace)::TriggerHWAsanDoubleShared(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:223)
      #3 0x5a364a67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
      #4 0x5a4e7bf37c  (/system/lib64/module/arkcompiler/stub.an+0xe1537c)
      #5 0x5a4de10904  (/system/lib64/module/arkcompiler/stub.an+0x466904)
  ```
  Use the llvm-addr2line tool or the stack tracing and analysis tool of DevEco Studio to perform symbolization on the allocation stack and the first deallocation stack and locate the corresponding source code. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The sample code is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/_l0ooePkRfWwEECiNeNTqA/en-us_image_0000002795565530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=E820A4524EC5AA2615C734845CAF815347D6794096572857ACC773357D97F308)
  The log shows that thread12312 allocates 100-byte memory in the **DoubleFreeShared** function of **sanitizer.cpp:210** and saves the address to both the local pointer **ptr** and the global pointer **g_sharedPtr**. In line 215 of the code, the memory is deallocated for the first time through **ptr**, but **g_sharedPtr** is not updated synchronously. In the subsequent process, the same memory is deallocated again through **g_sharedPtr**, triggering a repeated deallocation exception. The abnormal address **0x0004007e0b80** in the log is exactly the start address of the 100-byte memory area [**0x0004007e0b80**, **0x0004007e0be4**). **located 0 bytes inside** indicates that the first address of the memory object is used for the deallocation operation, which is consistent with the memory object allocated and deallocated in the source code.
4. Analyze the control flow path, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/AUIYPxcwRQSnXKBrDxUHKQ/en-us_image_0000002795405594.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=B62BC3D3D8B1ABEC4C2F6B9C9593314025B34BDB741C239590E62C6ADF254394)
  1. Request 100-byte heap memory and assign the address to the local pointer ptr.
  2. Assign the address stored in ptr to the global pointer g_sharedPtr. In this case, the two pointers point to the same memory block.
  3. Call free(ptr) to free the memory for the first time. g_sharedPtr still stores the original address.
  4. Call ClearSharedBuffer() and then call free(g_sharedPtr) to free the same memory again, triggering a repeated deallocation exception.

**Conclusion and summary**

This problem occurs because the same heap memory address is stored in both the local pointer **ptr** and the global pointer **g_sharedPtr**. After the code uses **ptr** to deallocate the memory, the subsequent clearing process uses **g_sharedPtr** to free the same memory again, triggering a repeated deallocation error. The root cause of the problem is that the ownership and deallocation responsibilities of the shared memory are not clearly defined, and the memory is deallocated at multiple locations.

**Suggestion**

1. The ownership and deallocation responsibilities of the memory should be clearly defined. A fixed object, module, or process should be responsible for deallocation, and other locations should only store non-owning pointers. Repeated deallocation operations must be avoided.
2. For memory whose address is stored at multiple locations, you are advised to use smart pointers such as std::shared_ptr. The reference counting mechanism can be used to manage the memory lifecycle in a unified manner, reducing the risks of dangling pointers and repeated deallocation.

#### Repeated Heap Memory Deallocation of ASan

#### Root Cause

Repeated heap memory deallocation is a heap memory error. It occurs when the same heap memory allocated using functions such as **malloc()**, **new()**, **calloc()**, or **realloc()** is deallocated twice. This type of problem is essentially caused by the program's poor management of ownership over the same memory. As a result, multiple paths, objects, or threads all believe they have the permission to deallocate the memory. When [ASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-asan#section111599216114) for an app, ASan records the allocation and deallocation status of the heap memory. Once the ASan detects that the program attempts to free memory that has already been freed, it reports a double-free error, causing the app to exit.

#### Problem Analysis

The common causes of this type of problem are similar to those of repeated HWASan heap memory deallocation, including repeated deallocation in the current context and repeated deallocation of the same memory at multiple locations in a shared ownership scenario.

The analysis process is as follows:

1. Check the key error fields in the ASan log to determine the fault type and whether the log contains **ERROR: AddressSanitizer: attempting double-free**.
2. Analyze the error stack, determine the exception location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Analyze the allocation stack and the first release stack to identify the memory object that is repeatedly released. Use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Analyze the control flow path of repeated heap memory deallocation based on the memory allocation location, first deallocation location, and abnormal deallocation location.

#### Keywords

The keyword in the log for this type of issue is **ERROR: AddressSanitizer: attempting double-free**. After confirming that the heap memory is repeatedly deallocated, analyze the call stack frame code on the service side first.

#### Case Analysis

This case and the basic case of repeated deallocation of HWASan heap memory use the same service scenario, where the same pointer is repeatedly deallocated. This section focuses on the ASan log structure and fault locating method. Repeated service scenarios are not described in detail.

**Case 1**: Consecutive repeated deallocation of pointers

**Symptom**

When ASan detection is triggered during app running, the app exits unexpectedly and an ASan fault log is generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1:
  ERROR: AddressSanitizer: attempting double-free
  is shown in the log, indicating that the heap memory is repeatedly deallocated.
  ```
  Device info:HUAWEI Mate 60 Pro
  Build info:ALN-AL80 6.1.0.117(SP6C00E115R4P9)
  Fingerprint:4c9c51573fda8b7b4535ec66d0af36df6301ed65b03b7bdd210e34b2ce7eda21
  Timestamp:2026-07-13 12:13:42.076
  Module name:com.example.dfxdemov2
  Version:1.0.0
  Pid:32132
  Uid:20020196
  Reason:double-free
  ==appspawn==37068==ERROR: AddressSanitizer: attempting double-free on 0x0060dbf47d00 in thread T0 (ample.dfxdemov2):
      #0 0x5a5a7db870  (/system/lib64/libclang_rt.asan.so+0xdb870) (BuildId: f1131caa0ec57e4ec243cecbebedd1c7d6759f8d)
      #1 (anonymous namespace)::DoubleFree() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:185)
      #2 (anonymous namespace)::TriggerAsanDouble(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:192)
      #3 0x7ae7fe67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
  
  0x0060dbf47d00 is located 0 bytes inside of 100-byte region [0x0060dbf47d00,0x0060dbf47d64)
  freed by thread T0 (ample.dfxdemov2) here:
      #0 0x5a5a7db870  (/system/lib64/libclang_rt.asan.so+0xdb870) (BuildId: f1131caa0ec57e4ec243cecbebedd1c7d6759f8d)
      #1 (anonymous namespace)::DoubleFree() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:184)
      #2 (anonymous namespace)::TriggerAsanDouble(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:192)
      #3 0x7ae7fe67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
      #4 0x7e1f53b37c  (/system/lib64/module/arkcompiler/stub.an+0xe1537c)
      #5 0x7e1eb8c904  (/system/lib64/module/arkcompiler/stub.an+0x466904)
  
  previously allocated by thread T0 (ample.dfxdemov2) here:
      #0 0x5a5a7db9b8  (/system/lib64/libclang_rt.asan.so+0xdb9b8) (BuildId: f1131caa0ec57e4ec243cecbebedd1c7d6759f8d)
      #1 (anonymous namespace)::DoubleFree() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:182)
      #2 (anonymous namespace)::TriggerAsanDouble(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:192)
      #3 0x7ae7fe67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
      #4 0x7e1f53b37c  (/system/lib64/module/arkcompiler/stub.an+0xe1537c)
      #5 0x7e1eb8c904  (/system/lib64/module/arkcompiler/stub.an+0x466904)
  
  SUMMARY: AddressSanitizer: double-free (/system/lib64/libclang_rt.asan.so+0xdb870) (BuildId: f1131caa0ec57e4ec243cecbebedd1c7d6759f8d)
  ```
2. Analyze the error stack to determine the location where the error is triggered.
  Evidence 2:
  ```
  ==appspawn==37068==ERROR: AddressSanitizer: attempting double-free on 0x0060dbf47d00 in thread T0 (ample.dfxdemov2):
      #0 0x5a5a7db870  (/system/lib64/libclang_rt.asan.so+0xdb870) (BuildId: f1131caa0ec57e4ec243cecbebedd1c7d6759f8d)
      #1 (anonymous namespace)::DoubleFree() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:185)
      #2 (anonymous namespace)::TriggerAsanDouble(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:192)
  ```
  Use the llvm-addr2line tool, the stack tracing and analysis tool of DevEco Studio, or other similar tools to perform symbolization on the service stack frames in the error stack and locate the specific source code. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/qfjs2m0FTt-O6jBTBlR7Ww/en-us_image_0000002795405588.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDA5C6F2871B883AF2EBF429B0F7ABE4C8EDBCBF11CA91A045E29DE947F5BD85)
  The error stack is located at **sanitizer.cpp:185**. According to the source code, the ASan double-free error is triggered when the program calls **free(ptr)** for the second time in this line.
3. Analyze the allocation stack and the first deallocation stack to confirm that the memory object is deallocated repeatedly.
  Evidence 3:
  ```
  0x0060dbf47d00 is located 0 bytes inside of 100-byte region [0x0060dbf47d00,0x0060dbf47d64)
  freed by thread T0 (ample.dfxdemov2) here:
      #0 0x5a5a7db870  (/system/lib64/libclang_rt.asan.so+0xdb870) (BuildId: f1131caa0ec57e4ec243cecbebedd1c7d6759f8d)
      #1 (anonymous namespace)::DoubleFree() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:184)
      #2 (anonymous namespace)::TriggerAsanDouble(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:192)
      #3 0x7ae7fe67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
      #4 0x7e1f53b37c  (/system/lib64/module/arkcompiler/stub.an+0xe1537c)
      #5 0x7e1eb8c904  (/system/lib64/module/arkcompiler/stub.an+0x466904)
  
  previously allocated by thread T0 (ample.dfxdemov2) here:
      #0 0x5a5a7db9b8  (/system/lib64/libclang_rt.asan.so+0xdb9b8) (BuildId: f1131caa0ec57e4ec243cecbebedd1c7d6759f8d)
      #1 (anonymous namespace)::DoubleFree() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:182)
      #2 (anonymous namespace)::TriggerAsanDouble(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:192)
      #3 0x7ae7fe67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
      #4 0x7e1f53b37c  (/system/lib64/module/arkcompiler/stub.an+0xe1537c)
      #5 0x7e1eb8c904  (/system/lib64/module/arkcompiler/stub.an+0x466904)
  ```
  Use the llvm-addr2line tool perform symbolization on the service stack frames in the allocation stack and the first deallocation stack and locate the corresponding source code. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The sample code is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/xfGQWwWaTASiZ5mU_88_Mg/en-us_image_0000002795405596.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=3316EBE01618513DBA2FBDE9ABC9D2280DE6BE604231CF6CA7D86F152A750E55)
  The log shows that the 100-byte heap memory at address **0x0060dbf47d00** was allocated at **sanitizer.cpp:182** and first deallocated at **sanitizer.cpp:184**. Then, the code deallocates the memory again at **sanitizer.cpp:185** using the same pointer, triggering a repeated deallocation error.
4. Analyze the control flow path, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/FGqEgzeHSjSJ_XwEltLJMQ/en-us_image_0000002824005567.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE20A1066656877C3BEC8A1B6785E5B3FA37D9E48175ECF8BB89F5E962F9D23B)
  1. Define the local pointer object ptr in the function, allocate 100-byte memory, and assign the address to ptr.
  2. After ptr is released for the first time, ptr is not set to nullptr.
  3. When ptr is released for the second time, the memory block to which ptr points has already been released, triggering an error.

**Conclusion and summary**

This problem occurs because the **DoubleFree** function releases the same heap memory twice. The root cause of this case is the same as that of the basic HWASan case. The difference is that ASan directly reports the **attempting double-free** error, while HWASan reports the **invalid-free** error.

**Suggestion**

The logic for repeated deallocation should be deleted to ensure that each heap memory block is released only once by a specific owner. After the deallocation is complete, set the pointer to **nullptr** to reduce the risk of subsequent code using the original address. Note that setting the pointer to null only serves as a defense mechanism and cannot replace the correction of the repeated deallocation process.

#### Repeated Heap Memory Deallocation of GWP-ASan

#### Root Cause

This type of problem is essentially caused by a memory ownership or lifecycle management error, resulting in the same memory being repeatedly deallocated by the same execution path, multiple objects, or multiple threads. After [GWP-ASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gwpasan-detection#section2735718353) for an app, heap memory allocations are sampled during runtime. When the target memory allocation is captured by the sampling and enters the protected memory pool, GWP-ASan records the allocation and deallocation information of the memory. Once the GWP-ASan detects that the program attempts to free memory that has already been freed, it reports a double-free error. Note that the GWP-ASan only detects heap memory objects that are captured by the sampling. Therefore, the same issue may need to be detected through multiple runs or stress tests.

#### Problem Analysis

The common causes of this type of problem are the same as those of repeated heap memory deallocation detected by HWASan and ASan. For GWP-ASan, the analysis process is as follows:

1. Check the key error fields in the log to determine the fault type. Check whether a double-free error occurs.
2. Analyze the error stack, determine the exception location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Analyze the allocation stack and the first release stack to identify the memory object that is repeatedly released. Use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Analyze the control flow path of repeated heap memory deallocation based on the memory allocation location, first deallocation location, and abnormal deallocation location.

#### Keywords

The keyword in the log for this type of issue is **Double Free**. After confirming that the heap memory is repeatedly deallocated, analyze the call stack frame code on the service side first.

#### Case Analysis

This case is the same as the basic case in the document about repeated deallocation of HWASan and ASan heap memory. In both cases, the same pointer is repeatedly deallocated in the current context. This section focuses on the GWP-ASan log structure and fault locating method. Repeated service scenarios are not described in detail.

**Case 1**: Consecutive repeated deallocation of pointers

**Symptom**

When GWP-ASan detection is triggered during app running, the app exits unexpectedly and a GWP-ASan fault log is generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log contains **Double Free at 0x5bfb35f000 (a 64-byte allocation) by thread 28195 here**, indicating that the heap memory is repeatedly freed. The memory address involved in the error is **0x5bfb35f000**, and the requested size is 64 bytes.
  ```
  *** GWP-ASan detected a memory error ***
  Double Free at 0x5bfb35f000 (a 64-byte allocation) by thread 28195 here:
   #0 0x5b4b83dda4  (/lib/ld-musl-aarch64.so.1+0x14bda4) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #1 (anonymous namespace)::DoubleFreeGWPASan() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:238)
   #2 (anonymous namespace)::TriggerGWPASanDouble(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:244)
   #3 0x5bdafe67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
  0x5bfb35f000 was deallocated by thread 28195 here:
   #0 0x5b4b83e394  (/lib/ld-musl-aarch64.so.1+0x14c394) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #1 0x5b4b83dd6c  (/lib/ld-musl-aarch64.so.1+0x14bd6c) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #2 (anonymous namespace)::DoubleFreeGWPASan() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:237)
   #3 (anonymous namespace)::TriggerGWPASanDouble(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:244)
   #4 0x5bdafe67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
  0x5bfb35f000 was allocated by thread 28195 here:
   #0 0x5b4b83e394  (/lib/ld-musl-aarch64.so.1+0x14c394) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #1 0x5b4b83dad0  (/lib/ld-musl-aarch64.so.1+0x14bad0) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #2 0x5b4b860168  (/lib/ld-musl-aarch64.so.1+0x16e168) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #3 0x5b4b8e8e88  (/lib/ld-musl-aarch64.so.1+0x1f6e88) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #4 (anonymous namespace)::DoubleFreeGWPASan() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:233)
   #5 (anonymous namespace)::TriggerGWPASanDouble(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:244)
   #6 0x5bdafe67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
  *** End GWP-ASan report ***
  ```
2. Analyze the error stack to determine the location where the error is triggered.
  Evidence 2:
  ```
  Double Free at 0x5bfb35f000 (a 64-byte allocation) by thread 28195 here:
   #0 0x5b4b83dda4  (/lib/ld-musl-aarch64.so.1+0x14bda4) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #1 (anonymous namespace)::DoubleFreeGWPASan() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:238)
  ```
  Use the llvm-addr2line tool or the stack tracing and analysis tool of DevEco Studio to perform symbolization on the error stack and locate the corresponding source code. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The sample code is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/7wskfsvoQaGs9M7n0jc4Lg/en-us_image_0000002795565532.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA079FF93245280288CFD124381A588B449C578E23C05F549539BD7E76260A49)
  According to the source code, the double-free error of GWP-ASan is triggered when the program calls **free(p)** for the second time in this line.
3. Analyze the allocation stack and the first deallocation stack to confirm that the memory object is deallocated repeatedly.
  Evidence 3:
  ```
  0x5bfb35f000 was deallocated by thread 28195 here:
   #0 0x5b4b83e394  (/lib/ld-musl-aarch64.so.1+0x14c394) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #1 0x5b4b83dd6c  (/lib/ld-musl-aarch64.so.1+0x14bd6c) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #2 (anonymous namespace)::DoubleFreeGWPASan() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:237)
   #3 (anonymous namespace)::TriggerGWPASanDouble(napi_env__*, napi_callback_info__*) at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:244)
   #4 0x5bdafe67c0  (/system/lib64/platformsdk/libace_napi.z.so+0x667c0) (BuildId: 007d3dfdfbceca6f770655c180be87b0)
  0x5bfb35f000 was allocated by thread 28195 here:
   #0 0x5b4b83e394  (/lib/ld-musl-aarch64.so.1+0x14c394) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #1 0x5b4b83dad0  (/lib/ld-musl-aarch64.so.1+0x14bad0) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #2 0x5b4b860168  (/lib/ld-musl-aarch64.so.1+0x16e168) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #3 0x5b4b8e8e88  (/lib/ld-musl-aarch64.so.1+0x1f6e88) (BuildId: 35422f66114500c7d794bf84b3fd302b)
   #4 (anonymous namespace)::DoubleFreeGWPASan() at (C:/Users/DevEcoStudioProjects/DFXDemoV2/entry/src/main/cpp/sanitizer.cpp:233)
  ```
  Use the llvm-addr2line tool or the stack tracing and analysis tool of DevEco Studio to perform symbolization on the allocation stack and the first deallocation stack and locate the corresponding source code. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). The sample code is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/I8SjH7QGRIOjFO-MJSu8UQ/en-us_image_0000002823965585.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=90628A0565F0EC210A78B4F967C0927450E90DAD48E28F0A340C30BB27B5A798)
  The log shows that thread 28195 allocates 64-byte heap memory at **sanitizer.cpp:233**, with the address being **0x5bfb35f000**. After the memory is captured by the GWP-ASan sampling, it is freed for the first time at **sanitizer.cpp:237** and then freed again at **sanitizer.cpp:238**, triggering a double free error.
4. Analyze the control flow path, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/praJCNOOSFKgbwpA3k_lug/en-us_image_0000002824005573.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A9A31114EED6DCBFE99C4842A36A41109C301335E765532F22ABEA314DEBC21)
  1. Define the local pointer object ptr in the function, allocate 64-byte memory, and assign the address to ptr.
  2. After ptr is released for the first time, ptr is not set to nullptr.
  3. When ptr is released for the second time, the memory block to which ptr points has already been released, triggering an error.

**Conclusion and summary**

This problem occurs because the same heap memory is deallocated twice consecutively. The memory becomes invalid after **free(ptr)** is called for the first time. The subsequent code then releases the memory again by using **ptr** that stores the original address, triggering an error. The root cause of this case is the same as that of the basic HWASan and ASan cases. The difference is that GWP-ASan uses a sampling detection mechanism. It records and reports repeated deallocation issues only after the target memory is captured by the sampling and enters the protected memory pool.

**Suggestion**

The logic for repeated deallocation should be deleted to ensure that each heap memory block is released only once by a specific owner. After the deallocation is complete, set the pointer to **nullptr** to reduce the risk of subsequent code using the original address. Note that setting the pointer to null only serves as a defense mechanism and cannot replace the correction of the repeated deallocation process.
