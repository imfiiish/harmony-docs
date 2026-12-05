---
title: "Use-After-Free Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-memory-uaf-fault-mode
fileName: bpta-stability-memory-uaf-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Out-of-Bounds Address Fault Types"
updated: "2026-11-23 13:53:55"
---
# Use-After-Free Faults

After heap memory deallocation or the end of the stack variable lifecycle, the original pointer becomes invalid. If the program continues to read or write memory using the invalid pointer, it will result in a use-after-free error. Such problems may result in reading incorrect data, causing service exceptions. They may also damage other valid memory, causing the app to crash at other locations later, making it generally difficult to locate the problem. After the detection capability is enabled, the system can detect the exception when accessing invalid memory and record the abnormal access, memory allocation, and memory deallocation call stacks.

Based on typical cases of Hardware-assisted AddressSanitizer (HWASan), AddressSanitizer (ASan), and GWP-ASan Will Provide Allocation SANity (GWP-ASan), this topic describes the log characteristics and locating methods, including:

- Heap-Use-After-Free of HWASan
- Heap-Use-After-Free of ASan
- Heap-Use-After-Free of GWP-ASan
- Local HWASan Variable Accessed After It Is Returned in the Code Block
- Local ASan Variable Accessed After It Is Returned in the Code Block
- Local HWASan Variable Accessed After It Is Returned in the Function

#### Heap-Use-After-Free of HWASan

#### Root Cause

Heap-use-after-free is essentially a memory lifecycle management error. The heap memory is freed, but the program still holds a pointer to the memory and continues to perform read and write operations using the pointer. After [HWASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hwasan#section38898177587) for an app, the pointer tags and memory tags are verified during runtime. Once HWASan detects that the program accesses the heap memory that has been freed, it reports a use-after-free error.

#### Problem Analysis

This type of problem may be caused by the following:

1. The pointer is still used after the memory is freed.

2. Multiple pointers point to the same memory, and one of them continues to access the memory after it is freed by another pointer.

3. The memory is freed in advance due to unclear object ownership.

4. An object that has been released is accessed in an asynchronous callback.

5. The reference count or smart pointer is used incorrectly.

6. Memory access and deallocation occur concurrently due to multi-thread competition.

The analysis process is as follows:

1. View the HWASan fault log and determine the fault type. Check whether the keyword **use-after-free** is contained in the log. If so, it can be preliminarily determined a heap-use-after-free error.
2. Analyze the error stack, deallocation, and allocation stack, and use parsing tools such as llvm-addr2line to locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Restore the lifecycle of the memory object based on the error stack, deallocation stack, and allocation stack to determine the root cause.
4. If the root cause still cannot be located after steps 1 to 3 are performed and the allocation/deallocation stack is not associated with the error stack, check whether the ring buffer is full. HWASan depends on the ring buffer to record the allocation stack. If **malloc()** or **free()** is called frequently, the ring buffer may be full and historical records are overwritten. You are advised to change the upper limit of the ring buffer and reproduce the pressure test.

#### Keywords

For this type of problem, you can determine the fault type based on the keyword **use-after-free**. Pay attention to the error stack and deallocation stack, and restore the lifecycle of the memory object based on the code.

#### Case Analysis

**Case 1:** Direct heap-use-after-free

**Symptom**

HWASan detection is triggered during app running. After heap-use-after-free is detected, the app crashes.

**Problem analysis**

1. View the log content and determine the fault type.
  ```
  Module name:xxxx
  Version:1.0.1
  Pid:8815
  Uid:20020212
  Reason:use-after-free
  ==appspawn==8815==ERROR: HWAddressSanitizer: tag-mismatch on address 0x000100585aa0 at pc 0x005bc94cb204
  READ of size 4 at 0x000100585aa0 tags: da/2f (ptr/mem) in thread 8815
      #0 0x5bc94cb204  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x14b204) (BuildId: 09b439232284296fea0d1ef34ebeae9a9a90bb42)
      #1 0x5babb28070  (/system/lib64/platformsdk/libace_napi.z.so+0x68070) (BuildId: 1c8eca94c70551effe8255c9acf481a8)
   
  [0x000100585aa0,0x000100585ac0) is a small unallocated heap chunk; size: 32 offset: 0, Allocated By 8815
   
  Potential Cause: use-after-free
  0x000100585aa0 (rb[1022999] tags:da) is located 0 bytes inside of 4-byte region [0x000100585aa0,0x000100585aa4)
  freed by thread 8815 here:
      #0 0x5b16a6c77c  (/system/lib64/libclang_rt.hwasan.so+0x2c77c) (BuildId: fbf2bf42dacf79aa5727291d84299c62620655ef)
      #1 0x5bc94cb1e4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x14b1e4) (BuildId: 09b439232284296fea0d1ef34ebeae9a9a90bb42)
      #2 0x5babb28070  (/system/lib64/platformsdk/libace_napi.z.so+0x68070) (BuildId: 1c8eca94c70551effe8255c9acf481a8)
      #3 0x5bc04e5488  (/system/lib64/module/arkcompiler/stub.an+0xe8b488)
      #4 0x5bbfad7d94  (/system/lib64/module/arkcompiler/stub.an+0x47dd94)
   
  previously allocated by thread 8815 here:
      #0 0x5b16a6c3ac  (/system/lib64/libclang_rt.hwasan.so+0x2c3ac) (BuildId: fbf2bf42dacf79aa5727291d84299c62620655ef)
      #1 0x5bc94cb1a0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x14b1a0) (BuildId: 09b439232284296fea0d1ef34ebeae9a9a90bb42)
      #2 0x5babb28070  (/system/lib64/platformsdk/libace_napi.z.so+0x68070) (BuildId: 1c8eca94c70551effe8255c9acf481a8)
      #3 0x5bc04e5488  (/system/lib64/module/arkcompiler/stub.an+0xe8b488)
      #4 0x5bbfad7d94  (/system/lib64/module/arkcompiler/stub.an+0x47dd94)
   
  hwasan_dev_note_heap_rb_distance: 1023000 1023000
  Thread: T0 0x005c00002000 stack: [0x007e56ee2000,0x007e576e1000) sz: 8384512 tls: [0x005b15864cb0,0x005b158653ab) rb:(1023000/1023000/1023000) records(1407139/o:0) tid: 8815
  Searched 1031802 records, find 1 with same addr 0x000100585aa0
  ```
  Evidence 1: The log clearly shows **use-after-free**, indicating that this is a heap-use-after-free issue. **READ of size 4** indicates that thread 8815 performed a 4-byte read operation on the abnormal address, and the allocation, deallocation, and error stacks all occurred in thread 8815. This is a heap-use-after-free issue within the same thread.
  ```
  Reason:use-after-free
  ==appspawn==8815==ERROR: HWAddressSanitizer: tag-mismatch on address 0x000100585aa0 at pc 0x005bc94cb204
  READ of size 4 at 0x000100585aa0 tags: da/2f (ptr/mem) in thread 8815
  ...
  Potential Cause: use-after-free
  0x000100585aa0 (rb[1022999] tags:da) is located 0 bytes inside of 4-byte region [0x000100585aa0,0x000100585aa4)
  freed by thread 8815 here:
  ...
  previously allocated by thread 8815 here:
  ```
  Evidence 2: The log shows that the abnormal address is in a small unallocated heap chunk. This indicates that when the program accesses the address, the corresponding heap memory has been freed. Therefore, it can be further confirmed this is a heap-use-after-free issue.
  ```
  [0x000100585aa0,0x000100585ac0) is a small unallocated heap chunk; size: 32 offset: 0, Allocated By 8815
  ```
2. Analyze the error stack, deallocation stack, and allocation stack to locate the corresponding service code.
  Use parsing tools such as llvm-addr2line to locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/EPtnz-4bTJeXoXAVucuYcA/en-us_image_0000002824004307.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2FC35760A5CF9D2C832D670E5475854845B142648FD3C1B30D8389F88218C83)
  Position 1 corresponds to the allocation stack, where the heap memory is allocated using **new int(42)**. Position 2 corresponds to the deallocation stack, where the heap memory is deallocated using **delete ptr**. Position 3 corresponds to the error stack, where the heap memory is read using **ptr**.
3. Restore the lifecycle of the memory object, and allocation stack to determine the root cause.
  Based on the three stacks, the lifecycle of the memory can be restored as follows: The program first allocates heap memory using new int(42) and stores the address in ptr. Then, the program deallocates the memory using delete ptr. After memory deallocation, ptr still retains the original address and becomes a dangling pointer. The code continues to access the freed memory through *ptr, eventually triggering a use-after-free error.

**Conclusion and summary**

The root cause of this issue is that in **TriggerUseAfterFree()**, after the heap memory pointed to by **ptr** is deallocated, the program still accesses the memory through **ptr**. Due to improper memory lifecycle management, heap-use-after-free occurs.

**Case 2:** A released heap memory object accessed in an asynchronous callback

**Symptom**

HWASan detection is triggered during app running. After heap-use-after-free is detected, the app crashes.

**Problem analysis**

1. View the log content and determine the fault type.
  ```
  Module name:com.example.myapplication
  Version:1.0.0
  Pid:13222
  Uid:20020212
  Reason:use-after-free
  ==appspawn==13222==ERROR: HWAddressSanitizer: tag-mismatch on address 0x000201510400 at pc 0x005bbecc3148
  WRITE of size 1 at 0x000201510400 tags: 93/57 (ptr/mem) in thread 13222
      #0 0x5bbecc3148  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xc3148) (BuildId: 3b6dbbd8e245271e9270d5d2958dfcbf0d5cdb9c)
      #1 0x5ba131bd10  (/system/lib64/platformsdk/libuv.so+0x1bd10) (BuildId: 736f600fc1ccf9b9d3388de5ff19abd1)
      #2 0x5ba1331d70  (/system/lib64/platformsdk/libuv.so+0x31d70) (BuildId: 736f600fc1ccf9b9d3388de5ff19abd1)
      #3 0x5ba131ce68  (/system/lib64/platformsdk/libuv.so+0x1ce68) (BuildId: 736f600fc1ccf9b9d3388de5ff19abd1)
  
  [0x000201510400,0x000201510440) is a small unallocated heap chunk; size: 64 offset: 0, Allocated By 13222
  
  hwasan_dev_note_heap_rb_distance: 101763 102300
  Thread: T0 0x005c00002000 stack: [0x007e0eaa9000,0x007e0f2a8000) sz: 8384512 tls: [0x005b156fa8f0,0x005b156fafeb) rb:(102300/102300/102300) records(1286423/o:0) tid: 13222
  
  Potential Cause: use-after-free
  0x000201510400 (rb[101922] tags:93) is located 0 bytes inside of 50-byte region [0x000201510400,0x000201510432)
  freed by thread 13222 here:
      #0 0x5b178acea4  (/system/lib64/libclang_rt.hwasan.so+0x2cea4) (BuildId: 29cd839fde93692a63b6bd1b64b35830f6de6e33)
      #1 0x5bbecb8030  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb8030) (BuildId: 3b6dbbd8e245271e9270d5d2958dfcbf0d5cdb9c)
      #2 0x5ba0e3010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
      #3 0x5bbbf351e8  (/system/lib64/module/arkcompiler/stub.an+0xe8b1e8)
      #4 0x5bbb527dac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
  
  previously allocated by thread 13222 here:
      #0 0x5b178acae0  (/system/lib64/libclang_rt.hwasan.so+0x2cae0) (BuildId: 29cd839fde93692a63b6bd1b64b35830f6de6e33)
      #1 0x5bbecb7f2c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb7f2c) (BuildId: 3b6dbbd8e245271e9270d5d2958dfcbf0d5cdb9c)
      #2 0x5ba0e3010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
      #3 0x5bbbf351e8  (/system/lib64/module/arkcompiler/stub.an+0xe8b1e8)
      #4 0x5bbb527dac  (/system/lib64/module/arkcompiler/stub.an+0x47ddac)
  ```
  Evidence 1: The log clearly shows **use-after-free**, indicating that this is a heap-use-after-free issue. **WRITE of size 1** indicates that thread 13222 performed a 1-byte write operation on the abnormal address, and the memory allocation, deallocation, and abnormal access all occurred in thread 13222.
  ```
  Reason:use-after-free
  ==appspawn==13222==ERROR: HWAddressSanitizer: tag-mismatch on address 0x000201510400 at pc 0x005bbecc3148
  WRITE of size 1 at 0x000201510400 tags: 93/57 (ptr/mem) in thread 13222
  ...
  Potential Cause: use-after-free
  0x000201510400 (rb[101922] tags:93) is located 0 bytes inside of 50-byte region [0x000201510400,0x000201510432)
  freed by thread 13222 here:
  ...
  previously allocated by thread 13222 here:
  ...
  ```
  Evidence 2: The log shows that the abnormal address is in a small unallocated heap chunk. This indicates that when the program performs a write operation, the heap memory has been freed. Therefore, it can be further confirmed that this is a heap-use-after-free issue.
  ```
  [0x000201510400,0x000201510440) is a small unallocated heap chunk; size: 64 offset: 0, Allocated By 13222
  ```
2. Analyze the error stack, deallocation stack, and allocation stack to locate the corresponding service code.
  Use parsing tools such as llvm-addr2line to locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/FBQ4B12MTuaMxmYXohhiqg/en-us_image_0000002795564268.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DDC580E07650E2A725ECFB9B6337179675F1FD9EE68B941C3D7B46BC73141F7)
  Position 1 corresponds to the error stack, where the heap memory is written using **ptr[0] = 42**. Position 2 corresponds to the allocation stack, where the heap memory is allocated using **new char[50]**. An asynchronous task is submitted at position 3. Position 4 corresponds to the deallocation stack, where the heap memory is deallocated using **delete[] buffer**.
3. Restore the lifecycle of the memory object, and allocation stack to determine the root cause.
  The program first allocates 50 bytes of heap memory for the buffer using **new char[50]** and saves the address to **async->data**. Then, the program submits an asynchronous task using **uv_async_send()**. However, the main process does not wait for the asynchronous callback to complete and continues to execute **delete[] buffer** to deallocate the memory. In this case, the asynchronous callback starts execution after memory deallocation. The callback function obtains the invalid address from **handle->data** and continues to write data using **ptr[0] = 42**, ultimately triggering a use-after-free error of HWASan.

**Conclusion and summary**

The root cause of this issue is that after the asynchronous task is submitted using **InjectHeapUseAfterFree()**, the heap memory pointed to by the buffer is deallocated in advance, but the asynchronous callback still holds the address and continues to access it. The execution period of the asynchronous task exceeds the valid lifetime of the buffer, and heap-use-after-free occurs.

**Suggestion**

Common solutions to the heap-use-after-free issue are as follows:

1. Use smart pointers to manage the lifecycle.

2. Implement a **delete** destructor to ensure the pointer is reset.

3. Check whether the object is valid before access.

4. Add a lock or use reference count to prevent multi-thread access.

#### Heap-Use-After-Free of ASan

#### Root Cause

Heap-use-after-free is essentially a memory lifecycle management error. The heap memory is freed, but the program still holds a pointer to the memory and continues to perform read and write operations using the pointer. When [ASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-asan#section111599216114) for an app, the corresponding area is marked as inaccessible during memory deallocation, and the accessibility status of the memory is recorded using the shadow memory. Once ASan detects that the program accesses the heap memory that has been freed, it reports a heap-use-after-free error.

#### Problem Analysis

The common causes of this type of problem are the same as those for [Heap-Use-After-Free of HWASan](#section6313643164617). Generally, it is caused by improper memory lifecycle management and is not described here. For ASan, the analysis process is as follows:

1. View the ASan fault log and determine the fault type. Check whether the keyword **heap-use-after-free** is contained in the log. If so, it is a heap-use-after-free issue.
2. Analyze the error stack, deallocation, and allocation stack, and use parsing tools such as llvm-addr2line to locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Restore the lifecycle of the memory object based on the error stack, deallocation stack, and allocation stack to determine the root cause.
4. Confirm the issue based on the ASan shadow information. The shadow bytes in the ASan log can help determine the memory status of the abnormal address.

#### Keywords

For this type of problem, you can determine the fault type based on the keyword **heap-use-after-free**. Pay attention to the error stack and deallocation stack, and restore the lifecycle of the memory object based on the code.

#### Case Analysis

**Case 1:** Direct heap-use-after-free

**Symptom**

ASan detection is triggered during app running. After heap-use-after-free is detected, the app crashes.

**Problem analysis**

1. View the log content and determine the fault type.
  ```
  Module name:xxxx
  Version:1.0.1
  Pid:12615
  Uid:20020209
  Reason:heap-use-after-free
  ==appspawn==12615==AddressSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  =================================================================
  ==appspawn==12615==ERROR: AddressSanitizer: heap-use-after-free on address 0x005b2e4c5f30 at pc 0x007b53057ae0 bp 0x007e6395c170 sp 0x007e6395c168
  READ of size 4 at 0x005b2e4c5f30 thread T0 (xample.dfx_test)
      #0 0x7b53057adc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x257adc) (BuildId: 6e3d4674182d9620a90dd40754f2a4923bf00313)
      #1 0x7a33328070  (/system/lib64/platformsdk/libace_napi.z.so+0x68070) (BuildId: 1c8eca94c70551effe8255c9acf481a8)
  
  0x005b2e4c5f30 is located 0 bytes inside of 4-byte region [0x005b2e4c5f30,0x005b2e4c5f34)
  freed by thread T0 (xample.dfx_test) here:
      #0 0x59ab2ec368  (/system/lib64/libclang_rt.asan.so+0xec368) (BuildId: d6b3ed928d4dd75066c98e027215a2800cb9c838)
      #1 0x7b53057a80  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x257a80) (BuildId: 6e3d4674182d9620a90dd40754f2a4923bf00313)
      #2 0x7a33328070  (/system/lib64/platformsdk/libace_napi.z.so+0x68070) (BuildId: 1c8eca94c70551effe8255c9acf481a8)
  
  previously allocated by thread T0 (xample.dfx_test) here:
      #0 0x59ab2eb9c8  (/system/lib64/libclang_rt.asan.so+0xeb9c8) (BuildId: d6b3ed928d4dd75066c98e027215a2800cb9c838)
      #1 0x7b530579f4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2579f4) (BuildId: 6e3d4674182d9620a90dd40754f2a4923bf00313)
      #2 0x7a33328070  (/system/lib64/platformsdk/libace_napi.z.so+0x68070) (BuildId: 1c8eca94c70551effe8255c9acf481a8)
  
  SUMMARY: AddressSanitizer: heap-use-after-free (/data/storage/el1/bundle/libs/arm64/libentry.so+0x257adc) (BuildId: 6e3d4674182d9620a90dd40754f2a4923bf00313) 
  Shadow bytes around the buggy address:
    0x001b90705410: fa fa fa fa fa fa fa fa fa fa fa fa fa fa 00 00
    0x001b90705420: fa fa 00 00 fa fa 00 00 fa fa 00 00 fa fa 00 00
    0x001b90705430: fa fa 00 00 fa fa 00 00 fa fa 00 00 fa fa 00 00
    0x001b90705440: fa fa 00 00 fa fa 00 00 fa fa 00 00 fa fa 00 00
    0x001b90705450: fa fa 00 00 fa fa 00 00 fa fa 00 00 fa fa 00 fa
  =>0x001b90705460: fa fa[fd]fa fa fa fa fa fa fa fa fa fa fa fa fa
    0x001b90705470: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
    0x001b90705480: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
    0x001b90705490: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
    0x001b907054a0: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
    0x001b907054b0: fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa fa
  Shadow byte legend (one shadow byte represents 8 application bytes):
    Addressable:           00
    Partially addressable: 01 02 03 04 05 06 07 
    Heap left redzone:       fa
    Freed heap region:       fd
    Stack left redzone:      f1
    Stack mid redzone:       f2
    Stack right redzone:     f3
    Stack after return:      f5
    Stack use after scope:   f8
    Global redzone:          f9
    Global init order:       f6
    Poisoned by user:        f7
    Container overflow:      fc
    Array cookie:            ac
    Intra object redzone:    bb
    ASan internal:           fe
    Left alloca redzone:     ca
    Right alloca redzone:    cb
  ```
  Evidence 1: The log clearly shows **heap-use-after-free**, indicating that this is a heap-use-after-free issue. **READ of size 4** indicates that thread T0 performed a 4-byte read operation on the abnormal address **0x005b2e4c5f30**. The memory allocation, deallocation, and abnormal access all occurred in thread T0.
  ```
  Reason:heap-use-after-free
  ==appspawn==12615==ERROR: AddressSanitizer: heap-use-after-free on address 0x005b2e4c5f30 at pc 0x007b53057ae0 bp 0x007e6395c170 sp 0x007e6395c168
  READ of size 4 at 0x005b2e4c5f30 thread T0 (xample.dfx_test)
  ...
  0x005b2e4c5f30 is located 0 bytes inside of 4-byte region [0x005b2e4c5f30,0x005b2e4c5f34)
  freed by thread T0 (xample.dfx_test) here:
  ...
  previously allocated by thread T0 (xample.dfx_test) here:
  ...
  ```
2. Analyze the error stack, deallocation stack, and allocation stack to locate the corresponding service code.
  Use parsing tools such as llvm-addr2line to locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/9koIa5JFT-ugK3WmJQCIMg/en-us_image_0000002795404338.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=82ACA5F2C07BE6347A83009616A056EDD2A313FCA26829E09F5313AC067DE5B9)
  Position 1 corresponds to the allocation stack, where the heap memory is allocated using **new int(42)**. Position 2 corresponds to the deallocation stack, where the heap memory is deallocated using **delete ptr**. Position 3 corresponds to the error stack, where the heap memory is read using **ptr**.
3. Restore the lifecycle of the memory object, and allocation stack to determine the root cause.
  Based on the three stacks, the lifecycle of the memory can be restored as follows: The program first allocates heap memory using new int(42) and stores the address in ptr. Then, the program deallocates the memory using delete ptr. After memory deallocation, ptr becomes a dangling pointer. The code continues to access the freed memory through *ptr, eventually triggering a heap-use-after-free error of ASan.
4. Confirm the issue based on the ASan shadow information.
  Evidence 2: In the ASan log, the shadow byte corresponding to the abnormal address is fd. According to the shadow byte legend, fd indicates a freed heap region, which means that the heap memory corresponding to the address has been freed. In addition, based on the 1:8 alignment mapping between the pointer and the shadow memory, the 4-byte **int** variable requested in this case is less than 8 bytes. Therefore, it occupies only one fd flag in the shadow memory. Based on the preceding information, it can be further confirmed that this is a heap-use-after-free issue, and the size of the freed memory is less than 8 bytes.
  ```
  Shadow bytes around the buggy address:
    ...
    0x001b90705450: fa fa 00 00 fa fa 00 00 fa fa 00 00 fa fa 00 fa
  =>0x001b90705460: fa fa[fd]fa fa fa fa fa fa fa fa fa fa fa fa fa
    ...
  Shadow byte legend (one shadow byte represents 8 application bytes):
  Freed heap region:       fd
  ```

**Conclusion and summary**

The root cause of this issue is that in **TriggerUseAfterFree()**, after the heap memory pointed to by **ptr** is deallocated, the program still accesses the memory through **ptr**. Due to improper memory lifecycle management, ptr becomes a dangling pointer and continues to be used. As a result, heap-use-after-free occurs.

**Case 2:** A released heap memory object accessed in an asynchronous callback

**Symptom**

ASan detection is triggered during app running. After heap-use-after-free is detected, the app crashes.

**Problem analysis**

1. View the log content and determine the fault type.
  ```
  Module name:com.example.myapplication
  Version:1.0.0
  Pid:21855
  Uid:20020212
  Reason:heap-use-after-free
  ==appspawn==21855==AddressSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  =================================================================
  ==appspawn==21855==ERROR: AddressSanitizer: heap-use-after-free on address 0x005d688b7520 at pc 0x007b877dab18 bp 0x007e4d273ff0 sp 0x007e4d273fe8
  WRITE of size 1 at 0x005d688b7520 thread T0 (e.myapplication)
      #0 0x7b877dab14  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xdab14) (BuildId: 2e4bb9e372cca4f8c8748dc4c7656a43eafb3547)
      #1 0x7a6ae5bd10  (/system/lib64/platformsdk/libuv.so+0x1bd10) (BuildId: 736f600fc1ccf9b9d3388de5ff19abd1)
  
  0x005d688b7520 is located 0 bytes inside of 50-byte region [0x005d688b7520,0x005d688b7552)
  freed by thread T0 (e.myapplication) here:
      #0 0x59e426c48c  (/system/lib64/libclang_rt.asan.so+0xec48c) (BuildId: f56f0195024955df4ca655d4a88c5c0cb1a29e1a)
      #1 0x7b877cfe94  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xcfe94) (BuildId: 2e4bb9e372cca4f8c8748dc4c7656a43eafb3547)
      #2 0x7a69ef010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  
  previously allocated by thread T0 (e.myapplication) here:
      #0 0x59e426bb04  (/system/lib64/libclang_rt.asan.so+0xebb04) (BuildId: f56f0195024955df4ca655d4a88c5c0cb1a29e1a)
      #1 0x7b877cfd70  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xcfd70) (BuildId: 2e4bb9e372cca4f8c8748dc4c7656a43eafb3547)
      #2 0x7a69ef010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  
  SUMMARY: AddressSanitizer: heap-use-after-free (/data/storage/el1/bundle/libs/arm64/libentry.so+0xdab14) (BuildId: 2e4bb9e372cca4f8c8748dc4c7656a43eafb3547) 
  Shadow bytes around the buggy address:
    0x001ba1e22c10: fd fd fd fd fa fa fa fa fd fd fd fd fd fd fd fd
    0x001ba1e22c20: fa fa fa fa fd fd fd fd fd fd fd fd fa fa fa fa
    0x001ba1e22c30: fd fd fd fd fd fd fd fd fa fa fa fa fd fd fd fd
    0x001ba1e22c40: fd fd fd fd fa fa fa fa fd fd fd fd fd fd fd fd
    0x001ba1e22c50: fa fa fa fa fd fd fd fd fd fd fd fd fa fa fa fa
  =>0x001ba1e22c60:[fd]fd fd fd fd fd fd fa fa fa fa fa fd fd fd fd
    0x001ba1e22c70: fd fd fd fd fa fa fa fa fd fd fd fd fd fd fd fd
    0x001ba1e22c80: fa fa fa fa fd fd fd fd fd fd fd fd fa fa fa fa
    0x001ba1e22c90: fd fd fd fd fd fd fd fd fa fa fa fa fd fd fd fd
    0x001ba1e22ca0: fd fd fd fd fa fa fa fa fd fd fd fd fd fd fd fd
    0x001ba1e22cb0: fa fa fa fa fd fd fd fd fd fd fd fd fa fa fa fa
  Shadow byte legend (one shadow byte represents 8 application bytes):
    Addressable:           00
    Partially addressable: 01 02 03 04 05 06 07 
    Heap left redzone:       fa
    Freed heap region:       fd
    Stack left redzone:      f1
    Stack mid redzone:       f2
    Stack right redzone:     f3
    Stack after return:      f5
    Stack use after scope:   f8
    Global redzone:          f9
    Global init order:       f6
    Poisoned by user:        f7
    Container overflow:      fc
    Array cookie:            ac
    Intra object redzone:    bb
    ASan internal:           fe
    Left alloca redzone:     ca
    Right alloca redzone:    cb
  ```
  Evidence 1: The log clearly shows **heap-use-after-free**, indicating that this is a heap-use-after-free issue. **WRITE of size 1** indicates that thread T0 performed a 1-byte write operation on the abnormal address, and the memory allocation, deallocation, and abnormal access all occurred in thread T0.
  ```
  Reason:heap-use-after-free
  ==appspawn==21855==ERROR: AddressSanitizer: heap-use-after-free on address 0x005d688b7520 at pc 0x007b877dab18 bp 0x007e4d273ff0 sp 0x007e4d273fe8
  WRITE of size 1 at 0x005d688b7520 thread T0 (e.myapplication)
  ...
  0x005d688b7520 is located 0 bytes inside of 50-byte region [0x005d688b7520,0x005d688b7552)
  freed by thread T0 (e.myapplication) here:
  ...
  previously allocated by thread T0 (e.myapplication) here:
  ...
  ```
2. Analyze the error stack, deallocation stack, and allocation stack to locate the corresponding service code.
  Use parsing tools such as llvm-addr2line to locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/2VYxvnuKSumlklsxvn3Uxw/en-us_image_0000002795404328.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AA11E0CD718A4CE31D22554C2CF5DE3967CF6C740D62EC11CB56662A8CCE5D2)
  Position 1 corresponds to the error stack, where the heap memory is written using **ptr[0] = 42**. Position 2 corresponds to the allocation stack, where the heap memory is allocated using **new char[50]**. An asynchronous task is submitted at position 3. Position 4 corresponds to the deallocation stack, where the heap memory is deallocated using **delete[] buffer**.
3. Restore the lifecycle of the memory object, and allocation stack to determine the root cause.
  The program first allocates 50 bytes of heap memory for the buffer using **new char[50]** and saves the address to **async->data**. Then, the program submits an asynchronous task using **uv_async_send()**. However, the main process does not wait for the asynchronous callback to complete and continues to execute **delete[] buffer** to deallocate the memory. In this case, the asynchronous callback performs execution after memory deallocation. The callback obtains the invalid address from **handle->data** and continues to write data using **ptr[0] = 42**, ultimately triggering a heap-use-after-free error of ASan.
4. Confirm the issue based on the ASan shadow information.
  Evidence 2: Similar to the previous case, the fd in the shadow byte indicates that the corresponding heap memory has been freed. In this case, the size of the freed memory is 50 bytes. Therefore, multiple consecutive fd flags are displayed in the shadow memory, indicating that this is a heap-use-after-free issue.
  ```
  Shadow bytes around the buggy address:
    0x001ba1e22c50: fa fa fa fa fd fd fd fd fd fd fd fd fa fa fa fa
  =>0x001ba1e22c60:[fd]fd fd fd fd fd fd fa fa fa fa fa fd fd fd fd
  ```

**Conclusion and summary**

The root cause of this issue is that after the heap memory is allocated to the buffer and an asynchronous task is submitted in **InjectHeapUseAfterFree()**, the main process deallocates the memory in advance. During the execution of the asynchronous callback, the released address is still accessed through **handle->data**. Due to improper management of the asynchronous task and memory lifecycle, heap-use-after-free occurs.

**Suggestion**

Common solutions to this issue are as follows:

1. Use smart pointers to manage the lifecycle.

2. Implement a **delete** destructor to ensure the pointer is reset.

3. Check whether the object is valid before access.

4. Add a lock or use reference count to prevent multi-thread access.

#### Heap-Use-After-Free of GWP-ASan

#### Root Cause

Heap-use-after-free is essentially a memory lifecycle management error. The heap memory is freed, but the program still holds a pointer to the memory and continues to perform read and write operations using the pointer. After [GWP-ASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-gwpasan-detection#section2735718353) for an app, GWP-ASan samples some heap memory allocations and places the sampled objects in protected memory areas. When the program accesses a released sampling object, GWP-ASan reports a use-after-free error.

#### Problem Analysis

The common causes of this type of problem are the same as those for [Heap-Use-After-Free of HWASan](#section6313643164617). Generally, it is caused by improper memory lifecycle management and is not described here. For GWP-ASan, the analysis process is as follows:

1. View the GWP-ASan fault log and determine the fault type. Check whether the keyword **Use After Free** is contained in the log. If so, heap-use-after-free occurs.
2. Analyze the error stack, deallocation, and allocation stack, and use parsing tools such as llvm-addr2line to locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Restore the lifecycle of the memory object based on the error stack, deallocation stack, and allocation stack to determine the root cause.

#### Keywords

For this type of problem, you can determine the fault type based on the keyword **Use After Free**. Pay attention to the error stack and deallocation stack, and restore the lifecycle of the memory object based on the code.

#### Case Analysis

**Case 1:** Direct heap-use-after-free

**Symptom**

GWP-ASan detection is triggered during app running. After heap-use-after-free is detected, the app crashes.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log clearly shows
  Use After Free
  , indicating that this is a heap-use-after-free issue. The abnormal address
  0x5afbce5000
  is located at the start of a 1024-byte memory area. Abnormal access, memory deallocation, and memory allocation all occurred in thread 52565.
  ```
  Module name:xxx
  Version:1.0.0
  Pid:24914
  Uid:20020211
  Reason:GWP-ASAN
  *** GWP-ASan detected a memory error ***
  Use After Free at 0x5afbce5000 (0 bytes into a 1024-byte allocation at 0x5afbce5000) by thread 52565 here:
  #0 0x5c55449468 (/data/storage/el1/bundle/libs/arm64/libsample.so+0x9468) (BuildId: 827c80263a1368b40c38b440d4d6c5b50bf3e133)
  #1 0x5ad6ae83b0 (/system/lib64/platformsdk/libace_napi.z.so+0x683b0) (BuildId: efc6ef6c37febf0b0a555a447a57f397)
  #2 0x5af239e9e8 (/system/lib64/module/arkcompiler/stub.an+0xe949e8)
  #3 0x5af198fda8 (/system/lib64/module/arkcompiler/stub.an+0x485da8)
  0x5afbce5000 was deallocated by thread 52565 here:
  #0 0x5a4b18e984 (/lib/ld-musl-aarch64.so.1+0x156984) (BuildId: 91116d590983090e9c440b80f23c4b2b)
  #1 0x5a4b186cb0 (/lib/ld-musl-aarch64.so.1+0x14ecb0) (BuildId: 91116d590983090e9c440b80f23c4b2b)
  #2 0x5c5544944c (/data/storage/el1/bundle/libs/arm64/libsample.so+0x944c) (BuildId: 827c80263a1368b40c38b440d4d6c5b50bf3e133)
  #3 0x5ad6ae83b0 (/system/lib64/platformsdk/libace_napi.z.so+0x683b0) (BuildId: efc6ef6c37febf0b0a555a447a57f397)
  #4 0x5af239e9e8 (/system/lib64/module/arkcompiler/stub.an+0xe949e8)
  #5 0x5af198fda8 (/system/lib64/module/arkcompiler/stub.an+0x485da8)
  0x5afbce5000 was allocated by thread 52565 here:
  #0 0x5a4b18e984 (/lib/ld-musl-aarch64.so.1+0x156984) (BuildId: 91116d590983090e9c440b80f23c4b2b)
  #1 0x5a4b186980 (/lib/ld-musl-aarch64.so.1+0x14e980) (BuildId: 91116d590983090e9c440b80f23c4b2b)
  #2 0x5a4b1a9668 (/lib/ld-musl-aarch64.so.1+0x171668) (BuildId: 91116d590983090e9c440b80f23c4b2b)
  #3 0x5a4b2333c8 (/lib/ld-musl-aarch64.so.1+0x1fb3c8) (BuildId: 91116d590983090e9c440b80f23c4b2b)
  #4 0x5c554493e8 (/data/storage/el1/bundle/libs/arm64/libsample.so+0x93e8) (BuildId: 827c80263a1368b40c38b440d4d6c5b50bf3e133)
  #5 0x5ad6ae83b0 (/system/lib64/platformsdk/libace_napi.z.so+0x683b0) (BuildId: efc6ef6c37febf0b0a555a447a57f397)
  #6 0x5af239e9e8 (/system/lib64/module/arkcompiler/stub.an+0xe949e8)
  #7 0x5af198fda8 (/system/lib64/module/arkcompiler/stub.an+0x485da8)
  * End GWP-ASan report *
  ```
2. Analyze the error stack, deallocation stack, and allocation stack to locate the corresponding service code.
  Use parsing tools such as llvm-addr2line to locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/cXya8fXwRPiyHDCcUE1Vrg/en-us_image_0000002823964319.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=61165F9D45602A53ED2BBE2278534D87C2C3980DC01C50E107D0A5558B2EA431)
  Position 1 corresponds to the allocation stack, where 1024 bytes of heap memory is allocated using **malloc(1024)**. Position 2 corresponds to the deallocation stack, where the memory is deallocated using **free(ptr)**. Position 3 corresponds to the error stack, where the memory that has been deallocated is accessed again using **ptr[0] = 1**.
3. Restore the lifecycle of the memory object, and allocation stack to determine the root cause.
  According to the parsed stack, when ptr is initialized, malloc allocates 1024 bytes of memory and hands it over to the ptr pointer for management. Then, free is called to deallocate the memory. However, after memory deallocation, the service code accesses the released memory space through the **ptr** pointer, which triggers a use-after-free error of GWP-ASan.

**Conclusion and summary**

The root cause of this issue is that in the **GwpAsanTestUseAfterFree()** function, after the heap memory pointed to by **ptr** is deallocated, the program still accesses the memory through **ptr**. Due to improper memory lifecycle management, heap-use-after-free occurs.

**Case 2:** A released heap memory object accessed in an asynchronous callback

**Symptom**

GWP-ASan detection is triggered during app running. After heap-use-after-free is detected, the app crashes.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: The log clearly shows
  Use After Free
  , indicating that this is a heap-use-after-free issue. The log shows that the abnormal address
  0x5ab7f93fc0
  is located at the start of a 50-byte heap memory area. Memory allocation, deallocation, and abnormal access all occurred in thread 34817.
  ```
  Module name:com.example.myapplication
  Version:1.0.0
  Pid:34817
  Uid:20020212
  Reason:GWP-ASAN
  *** GWP-ASan detected a memory error ***
  Use After Free at 0x5ab7f93fc0 (0 bytes into a 50-byte allocation at 0x5ab7f93fc0) by thread 34817 here:
   #0 0x5aba3e39bc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xa39bc) (BuildId: 106e8994db1f366b03c66ab2356cc206aea70c15)
   #1 0x5a974dbd10  (/system/lib64/platformsdk/libuv.so+0x1bd10) (BuildId: 736f600fc1ccf9b9d3388de5ff19abd1)
   #2 0x5a974f1d70  (/system/lib64/platformsdk/libuv.so+0x31d70) (BuildId: 736f600fc1ccf9b9d3388de5ff19abd1)
   #3 0x5a974dce68  (/system/lib64/platformsdk/libuv.so+0x1ce68) (BuildId: 736f600fc1ccf9b9d3388de5ff19abd1)
   #4 0x5a962779e4  (/system/lib64/platformsdk/libruntime.z.so+0x779e4) (BuildId: 6503ae1fa1ed696b6edbe90490f3e1d1)
  0x5ab7f93fc0 was deallocated by thread 34817 here:
   #0 0x5a0945b1c4  (/lib/ld-musl-aarch64.so.1+0x1571c4) (BuildId: 6cb4f500aa5397373710021216afb05c)
   #1 0x5a094534f0  (/lib/ld-musl-aarch64.so.1+0x14f4f0) (BuildId: 6cb4f500aa5397373710021216afb05c)
   #2 0x5aba3e0238  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xa0238) (BuildId: 106e8994db1f366b03c66ab2356cc206aea70c15)
   #3 0x5a90ff010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
   #4 0x5aaf68c1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8b1e8)
  0x5ab7f93fc0 was allocated by thread 34817 here:
   #0 0x5a0945b1c4  (/lib/ld-musl-aarch64.so.1+0x1571c4) (BuildId: 6cb4f500aa5397373710021216afb05c)
   #1 0x5a094531c0  (/lib/ld-musl-aarch64.so.1+0x14f1c0) (BuildId: 6cb4f500aa5397373710021216afb05c)
   #2 0x5a094765c0  (/lib/ld-musl-aarch64.so.1+0x1725c0) (BuildId: 6cb4f500aa5397373710021216afb05c)
   #3 0x5a0950102c  (/lib/ld-musl-aarch64.so.1+0x1fd02c) (BuildId: 6cb4f500aa5397373710021216afb05c)
   #4 0x5aba272648  (/data/storage/el1/bundle/libs/arm64/libc++_shared.so+0xb2648) (BuildId: d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
   #5 0x5aba3e016c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xa016c) (BuildId: 106e8994db1f366b03c66ab2356cc206aea70c15)
   #6 0x5a90ff010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
   #7 0x5aaf68c1e8  (/system/lib64/module/arkcompiler/stub.an+0xe8b1e8)
  *** End GWP-ASan report ***
  ```
2. Analyze the error stack, deallocation stack, and allocation stack to locate the corresponding service code.
  Use parsing tools such as llvm-addr2line to locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). See the following figure for details.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/hnPyI-rRT42LfIj7XJdvBg/en-us_image_0000002823964327.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5208E1D40E1B86CE1751B2003D5D790D4C46A12AD180D93DBD654574EA8BE66A)
  In position 1, 50-byte heap memory is allocated using **new char[UAF_ALLOC_SIZE]**. In position 2, an asynchronous task is submitted. In position 3, the heap memory is deallocated using **delete[]**. In position 4, the error stack is displayed. In the asynchronous callback, the freed memory is accessed again using **ctx->freed_ptrs[i][0] = 42**.
3. Restore the lifecycle of the memory object based on the error stack, deallocation stack, and allocation stack to determine the root cause.
  The program first allocates 50 bytes of heap memory for **ctx->freed_ptrs[i]** and saves the related context to **async->data**. Then, the program submits an asynchronous task by calling **uv_async_send()**. However, the main process does not wait for the asynchronous callback to complete and continues to release the memory using **delete[] ctx->freed_ptrs[i]**. In this case, the asynchronous callback is executed after memory deallocation. Then, the program continues to access the freed memory using **ctx->freed_ptrs[i][0] = 42**, triggering a use-after-free error of GWP-ASan.

**Conclusion and summary**

The root cause of this issue is that **InjectHeapUseAfterFree()** deallocates the heap memory pointed to by **ctx->freed_ptrs** before the asynchronous task is submitted. However, the asynchronous callback still accesses the deallocated memory when it is executed. Due to improper management of the asynchronous task execution period and heap memory lifecycle, heap-use-after-free occurs.

**Suggestion**

Common solutions to this issue are as follows:

1. Use smart pointers to manage the lifecycle.

2. Implement a **delete** destructor to ensure the pointer is reset.

3. Check whether the object is valid before access.

4. Add a lock or use reference count to prevent multi-thread access.

#### Local HWASan Variable Accessed After It Is Returned in the Code Block

#### Root Cause

A local variable is accessed after it is returned in the code block, which is a specific scenario of use-after-free. The program defines a local variable in the code block and stores its address in an object outside the code block. After exiting the code block, the stored address is dereferenced, resulting in invalid access. After [HWASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hwasan#section38898177587) for an app, the pointer and memory tags are verified during runtime. Once HWASan detects that the program accesses a stack object whose lifetime has ended through an invalid pointer, it reports a stack tag-mismatch error.

#### Problem Analysis

This type of problem may be caused by the following:

1. Assign the address of an object in the code block to an address object in the function. After the variable is returned in the code block, the stored address is dereferenced.

2. Assign the address of an object in the code block to a global address object. After the variable is returned in the code block, the stored address is dereferenced.

3. Assign the address of an object in the code block to an address object in the heap. After the variable is returned in the code block, the stored address is dereferenced.

The currently integrated Clang version is 15.0. By default, the function of detecting access to local variables after they are returned in the code block is disabled.

In this case, you need to add the definition of **-mllvm -hwasan-use-after-scope** to the **CMakeLists.txt** file of the app. For details, see the following:

set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -g -fno-omit-frame-pointer -mllvm -hwasan-use-after-scope")

set(CMAKE_C_FLAGS "${CMAKE_C_FLAGS} -g -fno-omit-frame-pointer -mllvm -hwasan-use-after-scope")

The analysis process is as follows:

1. View the HWASan fault log and determine the fault type. Check whether the keyword **stack tag-mismatch** is included. If so, it can be determined that the local variable is accessed after it is returned in the code block.
2. Analyze the error stack, determine the exception location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Analyze the allocation stack, determine the object that is accessed abnormally, and use parsing tools such as llvm-addr2line to locate the definition function of the object that is accessed abnormally. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Analyze the control flow path based on the location where the error is triggered and the object that is accessed abnormally.

#### Keywords

For this type of problem, you can determine the fault type by using **stack tag-mismatch**. Analyze the call stack frame code on the service side first.

#### Case Analysis

**Case 1:** Local stack address escaping to the function scope pointer

**Symptom**

HWASan detection is triggered during app running, the app crashes, and HWASan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: According to the
  Reason:stack tag-mismatch
  and
  ERROR: HWAddressSanitizer: tag-mismatch
  fields, it can be confirmed that the local variable is accessed after it is returned in the code block/function.
  ```
  Module name:com.example.dfx_test
  Version:1.0.1
  Pid:16130
  Uid:20020216
  Reason:stack tag-mismatch
  ==appspawn==16130==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007f8600d250 at pc 0x005abe7302a0
  READ of size 4 at 0x007f8600d250 tags: 8b/00 (ptr/mem) in thread 16130
      #0 0x5abe7302a0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2f02a0) (BuildId: ba730004c176bffdb10c8e510527cb70c544f362)
      #1 0x5a983a7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
   
  Cause: stack tag-mismatch
  Address 0x007f8600d250 is located in stack of thread 16130
  Thread: T0 0x005b00002000 stack: [0x007f8581b000,0x007f8601a000) sz: 8384512 tls: [0x0059eabc8370,0x0059eabc8a6b) rb:(1698890/10230000) records(1698890/o:0) tid: 16130
  Previously allocated frames:
    record_addr:0x5a95cbc458 record:0xd3f005abe7301d0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2f01d0) (BuildId: ba730004c176bffdb10c8e510527cb70c544f362)
    record_addr:0x5a95cbc450 record:0x151b005abe53c340  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xfc340) (BuildId: ba730004c176bffdb10c8e510527cb70c544f362)
  ```
2. Analyze the error stack to locate the specific service code line.
  Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #0 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  ==appspawn==16130==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007f8600d250 at pc 0x005abe7302a0
  READ of size 4 at 0x007f8600d250 tags: 8b/00 (ptr/mem) in thread 16130
      #0 TriggerStackUseAfterScope(napi_env__*, napi_callback_info__*) at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:163)
      #1 0x5a983a7c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
  ```
  The parsing result shows that the code in line 163 of **XsanTest.cpp** triggers an access error.
3. Analyze the allocation stack to determine the object that triggers the access error.
  When analyzing the abnormal access to HWASan stack variables, you can locate the function stack frame to which the abnormal address belongs based on the stack opening history in
  Previously allocated frames
  . Key logs are as follows:
  ```
  Cause: stack tag-mismatch
  Address 0x007f8600d250 is located in stack of thread 16130
  Thread: T0 0x005b00002000 stack: [0x007f8581b000,0x007f8601a000) sz: 8384512 tls: [0x0059eabc8370,0x0059eabc8a6b) rb:(1698890/10230000) records(1698890/o:0) tid: 16130
  Previously allocated frames:
    record_addr:0x5a95cbc458 record:0x0d3f005abe7301d0  (TriggerStackUseAfterScope(napi_env__*, napi_callback_info__*) at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:153))
    record_addr:0x5a95cbc450 record:0x151b005abe53c340  (Init(napi_env__*, napi_value__*) at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/napi_init.cpp:8038))
  ```
  In this case, first obtain the last five bits of the error address **0x007f8600d250** to get the relative offset **0x0d250** in the stack. Then, compare the upper five bits of the stack pointer offset in each record from top to bottom in the list of previously allocated frames to find the first record whose offset is greater than the target offset. In this case,**0x0d3f0** is matched, corresponding to **record:0x0d3f005abe7301d0**. After parsing the function symbol corresponding to the record, **TriggerStackUseAfterScope()** is located, indicating that the abnormal stack object is defined in this function.
4. Analyze the control flow path, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/RAFU9b-kRMWkI_nIyfXlNw/en-us_image_0000002824004313.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=F067CDEA247ECD0D97848863A2A7338D1306731652FC713471E51ACDDBAA4DD7)
  1. Define the local pointer ptr in the function.
  2. In the code block, define the local array local.
  3. In the code block, assign the address of element 0 in the local array local to the pointer object ptr.
  4. After the code block is exited, the lifecycle of the local object ends, but ptr still stores the original address. In this case, the memory of the original local object is accessed through ptr by dereferencing it, which eventually triggers an error.

**Conclusion and summary**

The root cause of this problem is that **TriggerStackUseAfterScope()** saves the address of the local array **local** in the code block to **ptr**. After the **local** variable leaves its scope, its lifetime ends. However, the program continues to access the original address through **ptr**, which eventually triggers an error when the local variable is accessed after the code block returns.

**Case 2**: Local stack address escaping to the global pointer

**Symptom**

HWASan detection is triggered during app running, the app crashes, and HWASan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: According to the
  Reason:stack tag-mismatch
  and
  ERROR: HWAddressSanitizer: tag-mismatch
  fields, it can be confirmed that the local variable is accessed after it is returned in the code block/function.
  ```
  Module name:com.example.myapplication
  Version:1.0.0
  Pid:17842
  Uid:20020212
  Reason:stack tag-mismatch
  ==appspawn==17842==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007e91bf5c74 at pc 0x005ae14f67ec
  READ of size 4 at 0x007e91bf5c74 tags: 7c/00 (ptr/mem) in thread 17842
      #0 0x5ae14f67ec  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb67ec) (BuildId: 7227991c2d807faa9d3b6cc9fb12e36c33809a79)
      #1 0x5ae14f8448  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb8448) (BuildId: 7227991c2d807faa9d3b6cc9fb12e36c33809a79)
      #2 0x5ac617010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  
  Cause: stack tag-mismatch
  Address 0x007e91bf5c74 is located in stack of thread 17842
  Thread: T0 0x005b00002000 stack: [0x007e91404000,0x007e91c03000) sz: 8384512 tls: [0x005a37c2a8f0,0x005a37c2afeb) rb:(102300/102300/102300) records(1361309/o:0) tid: 17842
  Previously allocated frames:
    record_addr:0x5abd2f43e0 record:0xf5ca005ae14f6728  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb6728) (BuildId: 7227991c2d807faa9d3b6cc9fb12e36c33809a79)
    record_addr:0x5abd2f43d8 record:0x2c005ae14f6c18  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb6c18) (BuildId: 7227991c2d807faa9d3b6cc9fb12e36c33809a79)
    record_addr:0x5abd2f43d0 record:0xfdf3005ae14f6a98  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb6a98) (BuildId: 7227991c2d807faa9d3b6cc9fb12e36c33809a79)
  Searched 110585 records, find 0 with same addr 0x007e91bf5c74
  ```
2. Analyze the error stack to locate the specific service code line.
  Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #0 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  ==appspawn==17842==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007e91bf5c74 at pc 0x005ae14f67ec
  READ of size 4 at 0x007e91bf5c74 tags: 7c/00 (ptr/mem) in thread 17842
      #0 stackUseAfterScope() at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:383)
      #1 InjectStackUseAfterScope(napi_env__*, napi_callback_info__*) at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:387)
      #2 0x5ac617010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  ```
  The parsing result shows that **napi_init.cpp:383** triggers an error.
3. Analyze the allocation stack to determine the object that triggers the access error.
  According to the stack opening record analysis method in case 1, the service address **libentry.so+0xb6728** is matched in this case. Use the llvm-addr2line tool for parsing:
  ```
  llvm-addr2line -Cfpie libentry.so 0xb6728
  stackUseAfterScope() at .../entry/src/main/cpp/napi_init.cpp:378
  ```
  The parsing result is located at **napi_init.cpp:378**, which corresponds to the stack opening position of the **stackUseAfterScope(**) function. This indicates that the abnormal stack object is defined in this function.
4. Analyze the control flow path, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/2jL5qxRhS4ylAEMqQj0ITQ/en-us_image_0000002823964317.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3762D2F3EB7580939EC9F6A13809DB2FC4ECE049882CBD249361E597FBDB76A)
  1. Define the global pointer gp.
  2. In the code block, define the local array x.
  3. In the code block, assign the address of element 1 in the local array to the pointer object gp.
  4. After the code block is exited, the lifecycle of the x object ends, but gp still stores the original address. Outside the code block, the memory of the original x object is still accessed through gp, which eventually triggers an error.

**Conclusion and summary**

The root cause of this problem is that **stackUseAfterScope()** saves the address of the local array **x** in the code block to the global pointer **gp**. After the code block is exited, the lifecycle of the **x** object ends. However, the program still accesses **x** through **gp**, which eventually triggers an error when the local variable is accessed after the code block returns.

**Case 3**: Local Stack Address Escaping to the Heap Memory Pointer

**Symptom**

HWASan detection is triggered during app running, the app crashes, and HWASan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: According to the
  Reason:stack tag-mismatch
  and
  ERROR: HWAddressSanitizer: tag-mismatch
  fields, it can be confirmed that the local variable is accessed after it is returned in the code block/function.
  ```
  Module name:com.example.myapplication
  Version:1.0.0
  Pid:13787
  Uid:20020212
  Reason:stack tag-mismatch
  ==appspawn==13787==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007e979e7c74 at pc 0x005a9a8f6804
  READ of size 4 at 0x007e979e7c74 tags: 65/00 (ptr/mem) in thread 13787
      #0 0x5a9a8f6804  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb6804) (BuildId: 8d87f2817f6214700df8eaa59edf0b36b4bd3bcf)
      #1 0x5a9a8f8460  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb8460) (BuildId: 8d87f2817f6214700df8eaa59edf0b36b4bd3bcf)
      #2 0x5a802b010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  
  Cause: stack tag-mismatch
  Address 0x007e979e7c74 is located in stack of thread 13787
  Thread: T0 0x005b00002000 stack: [0x007e971f6000,0x007e979f5000) sz: 8384512 tls: [0x0059f108f8f0,0x0059f108ffeb) rb:(102300/102300/102300) records(1385661/o:0) tid: 13787
  Previously allocated frames:
    record_addr:0x5a76579b28 record:0xe7ca005a9a8f6728  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb6728) (BuildId: 8d87f2817f6214700df8eaa59edf0b36b4bd3bcf)
    record_addr:0x5a76579b20 record:0xf18d005a9a8ff9cc  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xbf9cc) (BuildId: 8d87f2817f6214700df8eaa59edf0b36b4bd3bcf)
  ```
2. Analyze the error stack to locate the specific service code line.
  Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #0 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  ==appspawn==13787==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007e979e7c74 at pc 0x005a9a8f6804
  READ of size 4 at 0x007e979e7c74 tags: 65/00 (ptr/mem) in thread 13787
      #0 stackUseAfterScope() at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:384)
      #1 InjectStackUseAfterScope(napi_env__*, napi_callback_info__*) at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:389)
      #2 0x5a802b010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  ```
  The parsing result shows that **napi_init.cpp:384** triggers an error.
3. Analyze the allocation stack to determine the object that triggers the access error.
  According to the stack opening record analysis method in case 1, the service address **libentry.so+0xb6728** is matched in this case. Use the llvm-addr2line tool for parsing:
  ```
  llvm-addr2line -Cfpie libentry.so 0xb6728
  stackUseAfterScope() at .../entry/src/main/cpp/napi_init.cpp:378
  ```
  The parsing result is located at **napi_init.cpp:378**, which corresponds to the stack opening position of the **stackUseAfterScope(**) function. This indicates that the abnormal stack object is defined in this function.
4. Analyze the control flow path, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/Oz_DBS5ZSVemrgHoGx2wlg/en-us_image_0000002795404332.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=712C051CE20954C2A52D34D79D25D77D810691AE8B5CA3A20D46850B3277015B)
  1. Define the pointer heapP and allocate heap memory using new int[100].
  2. In the code block, define the local array x.
  3. Assign the offset address of the local array x to heapP. In this case, heapP points to the stack object x.
  4. After the code block is exited, the lifecycle of the object x ends, but heapP still stores the address of the original object x. Outside the code block, this address is still accessed through heapP, which eventually triggers an error.

**Conclusion and summary**

The root cause of this issue is that **stackUseAfterScope()** assigns the address of the local array **x** in the code block to **heapP**. After the code block is exited, the lifecycle of the **x** object ends. However, the program still accesses **x** through **heapP**, which eventually triggers an error when the local variable is accessed after the code block returns.

**Suggestion**

To fix such issues, ensure that the usage scope of a pointer does not exceed the lifecycle of the object it points to. You are advised not to store the address of a local object outside its scope for further use. If only the data in the object is required in subsequent processes, you can copy the data to an object with a longer lifecycle before the lifecycle of the local object ends. If the object still needs to be accessed through its address, adjust the storage location and lifecycle of the object to ensure that the object remains valid throughout the access period.

#### Local ASan Variable Accessed After It Is Returned in the Code Block

#### Root Cause

A local variable is accessed after it is returned in the code block, which is a specific scenario of use-after-free. The program defines a local variable in the code block and stores its address in an object outside the code block. After exiting the code block, the stored address is dereferenced, resulting in invalid access. When [ASan is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-asan#section111599216114) for an app, ASan records the accessibility status of the stack memory using the shadow memory. After the lifecycle of a local object ends, ASan marks the corresponding memory area as inaccessible. If the program continues to access this area, ASan reports a stack-use-after-scope error.

#### Problem Analysis

The common causes of this type of problem are the same as those of [the local HWASan variable accessed after it is returned in the code block](#section96190175307). For ASan, the analysis process is as follows:

1. View the ASan fault log and determine the fault type. Check whether the keyword **stack-use-after-scope** is contained in the log. If si, the local variable is accessed after it is returned in the code block.
2. Analyze the error stack, determine the exception location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Analyze the allocation stack, determine the object that is accessed abnormally, and use parsing tools such as llvm-addr2line to locate the definition code line of the object that is accessed abnormally. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Analyze the control flow path based on the location where the error is triggered and the object that is accessed abnormally.

#### Keywords

For this type of problem, you can determine the fault type based on the keyword **stack-use-after-scope**. Analyze the call stack frame code on the service side first.

#### Case Analysis

**Case 1:** Local stack address escaping to the function scope pointer

**Symptom**

ASan detection is triggered during app running, the app crashes, and ASan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: According to the
  Reason:stack-use-after-scope
  and
  ERROR: AddressSanitizer: stack-use-after-scope
  fields, it can be confirmed that the problem is caused by the access to a local variable after it is returned in the code block.
  ```
  Module name:com.example.dfx_test
  Version:1.0.1
  Pid:8891
  Uid:20020216
  Reason:stack-use-after-scope
  ==appspawn==8891==AddressSanitizer: WARNING: unexpected format specifier in printf interceptor: %{ (reported once per process)
  =================================================================
  ==appspawn==8891==ERROR: AddressSanitizer: stack-use-after-scope on address 0x007eb11c5140 at pc 0x007bb094730c bp 0x007eb11c5110 sp 0x007eb11c5108
  READ of size 4 at 0x007eb11c5140 thread T0 (xample.dfx_test)
  #0 0x7bb0947308  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3c7308) (BuildId: 1aedcc153af985e5f50c68ceb079a93278e4cff6)
  #1 0x7a89327c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
  #2 0x7eb39029f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
  #3 0x7eb2f56900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
  
  Address 0x007eb11c5140 is located in stack of thread T0 (xample.dfx_test) at offset 32 in frame
  #0 0x7bb09470d4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x3c70d4) (BuildId: 1aedcc153af985e5f50c68ceb079a93278e4cff6)
  
  This frame has 2 object(s):
  [32, 432) 'local' (line 157) <== Memory access at offset 32 is inside this variable
  [496, 504) 'resultValue' (line 165)
  SUMMARY: AddressSanitizer: stack-use-after-scope (/data/storage/el1/bundle/libs/arm64/libentry.so+0x558a4) (BuildId: 0d123cf983620aabe17337ef99fa0f85e9107521)
  ```
2. Analyze the error stack to determine the location where the error is triggered.
  Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #0 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  ==appspawn==8891==ERROR: AddressSanitizer: stack-use-after-scope on address 0x007eb11c5140 at pc 0x007bb094730c bp 0x007eb11c5110 sp 0x007eb11c5108
  READ of size 4 at 0x007eb11c5140 thread T0 (xample.dfx_test)
  #0 TriggerStackUseAfterScope(napi_env__*, napi_callback_info__*) at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:162)
  #1 0x7a89327c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
  #2 0x7eb39029f4  (/system/lib64/module/arkcompiler/stub.an+0xe179f4)
  #3 0x7eb2f56900  (/system/lib64/module/arkcompiler/stub.an+0x46b900)
  ```
  The parsing result shows that the code in line 162 of **XsanTest.cpp** triggers an access error.
3. Analyze the allocation stack to determine the object that triggers the access error.
  ```
  Address 0x007eb11c5140 is located in stack of thread T0 (xample.dfx_test) at offset 32 in frame
  #0 TriggerStackUseAfterScope(napi_env__*, napi_callback_info__*) at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:152)
  
  This frame has 2 object(s):
  [32, 432) 'local' (line 157) <== Memory access at offset 32 is inside this variable
  [496, 504) 'resultValue' (line 165)
  ```
  The log shows that the abnormal address is located at the position with an offset of 32 bits from the current function stack frame. This position corresponds to the local array **local**, which is defined at line 157 of **XsanTest.cpp**. Therefore, it can be confirmed that the object that triggers the abnormal access is **local**.
4. Analyze the control flow path, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/paMoYjCkSxqCbJ0Qhj36BQ/en-us_image_0000002795404336.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=48C27F7AE7F8695689EDB858AE384EF2E5207D6272B14E250D343F95BE24D08B)
  1. Define the local pointer object ptr in the function.
  2. In the code block, define the local array local.
  3. In the code block, assign the address of element 0 of local to ptr.
  4. After the code block is exited, the lifecycle of local ends, but ptr still stores the original address. The program continues to access the memory of the original local object through ptr, eventually triggering an error.

**Conclusion and summary**

**TriggerStackUseAfterScope()** saves the address of the local array **local** in the code block to the pointer **ptr** within the function. After the lifecycle of **local** ends, the program continues to access the original address through **ptr**, eventually triggering a stack-use-after-scope error.

**Suggestion**

To fix such issues, ensure that the usage scope of a pointer does not exceed the lifecycle of the object it points to. Do not store the address of a local object outside its scope for further use. If only the data in the object is required in subsequent processes, you can copy the data to an object with a longer lifecycle before the lifecycle of the local object ends. If the object still needs to be accessed through its address, adjust the storage location and lifecycle of the object to ensure that the object remains valid throughout the access period.

#### Local HWASan Variable Accessed After It Is Returned in the Function

#### Root Cause

A local variable is accessed after it is returned in the function, which is a specific scenario of use-after-free. The program defines a local variable in the function and stores its address in an object outside the function. After exiting the function, the stored address is dereferenced, resulting in the local variable being accessed after the function returns. After [HWASan detection is enabled](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hwasan#section38898177587) for an app, the pointer and memory tags are verified during runtime. Once HWASan detects that the program accesses a local stack object whose lifetime has ended through an invalid pointer, it reports a stack tag-mismatch error.

#### Problem Analysis

This type of problem may be caused by the following:

1. Assign the address of an object in the function to a global address object. After the function returns, the stored address is dereferenced.

2. Assign the address of an object in the function to an address object in the heap. After the function returns, the stored address is dereferenced.

The analysis process is as follows:

1. View the HWASan fault log and determine the fault type. Check whether **stack tag-mismatch** is included. If so, it can be determined that the local variable is accessed after it is returned in the function.
2. Analyze the error stack, determine the exception location, and use parsing tools such as llvm-addr2line to locate the specific code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Analyze the allocation stack, determine the object that is accessed abnormally, and use parsing tools such as llvm-addr2line to locate the definition function of the object that is accessed abnormally. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
4. Analyze the control flow path based on the location where the error is triggered and the object that is accessed abnormally.

#### Keywords

For this type of problem, you can determine the fault type by using **stack tag-mismatch**. Analyze the call stack frame code on the service side first.

#### Case Analysis

**Case 1**: Dangling access caused by the local variable address escaping to the global pointer

**Symptom**

HWASan detection is triggered during app running, the app crashes, and HWASan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: According to the
  Reason:stack tag-mismatch
  and
  ERROR: HWAddressSanitizer: tag-mismatch
  fields, it can be confirmed that the local variable is accessed after it is returned in the code block/function.
  ```
  Module name:com.example.dfx_test
  Version:1.0.1
  Pid:9344
  Uid:20020216
  Reason:stack tag-mismatch
  ==appspawn==9344==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007fa9b7e350 at pc 0x006439324550
  WRITE of size 1 at 0x007fa9b7e350 tags: 38/00 (ptr/mem) in thread 9344
  #0 0x6439324550  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2e4550) (BuildId: d6ebc1eaa4f97a70f8594308b76c3aa7daa9af72)
  #1 0x6317227c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
  
  Cause: stack tag-mismatch
  Address 0x007fa9b7e350 is located in stack of thread 9344
  Thread: T0 0x005a00002000 stack: [0x007fa938c000,0x007fa9b8b000) sz: 8384512 tls: [0x0059670c4370,0x0059670c4a6b) rb:(1707495/10230000) records(1707495/o:0) tid: 9344
  Previously allocated frames:
  record_addr:0x59feb689c0 record:0x7e37006439324400  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2e4400) (BuildId: d6ebc1eaa4f97a70f8594308b76c3aa7daa9af72)
  record_addr:0x59feb689b8 record:0x7e3f0064393244c0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0x2e44c0) (BuildId: d6ebc1eaa4f97a70f8594308b76c3aa7daa9af72)
  record_addr:0x59feb689b0 record:0x861b00643913bbac  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xfbbac) (BuildId: d6ebc1eaa4f97a70f8594308b76c3aa7daa9af72)
  ```
2. Analyze the error stack to determine the location where the error is triggered.
  Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #0 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  ==appspawn==9344==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007fa9b7e350 at pc 0x006439324550
  WRITE of size 1 at 0x007fa9b7e350 tags: 38/00 (ptr/mem) in thread 9344
  #0 TriggerStackUseAfterReturn(napi_env__*, napi_callback_info__*) at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:186)
  #1 0x6317227c90  (/system/lib64/platformsdk/libace_napi.z.so+0x67c90) (BuildId: 76bc1ed675edcc5f429a976d6c9b955d)
  ```
  The parsing result shows that the abnormal access occurs in line 186 of **XsanTest.cpp** of the **TriggerStackUseAfterReturn()** function.
3. Analyze the allocation stack to determine the object that triggers the access error.
  ```
  Cause: stack tag-mismatch
  Address 0x007fa9b7e350 is located in stack of thread 9344
  Thread: T0 0x005a00002000 stack: [0x007fa938c000,0x007fa9b8b000) sz: 8384512 tls: [0x0059670c4370,0x0059670c4a6b) rb:(1707495/10230000) records(1707495/o:0) tid: 9344
  Previously allocated frames:
  record_addr:0x59feb689c0 record:0x7e37006439324400  (LeafFuncOfTriggerStackUseAfterReturn() at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:176))
  record_addr:0x59feb689b8 record:0x7e3f0064393244c0  (TriggerStackUseAfterReturn(napi_env__*, napi_callback_info__*) at (G:/2D-DFXDemo-master/2D-DFXDemo-master/dfx_test/entry/src/main/cpp/common/xsan/XsanTest.cpp:184))
  ```
  Note: The memory address **0x007fa9b7e350** is overwritten. This stack object is defined in **LeafFuncOfTriggerStackUseAfterReturn()**.
4. Analyze the control flow path, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/e385mMaGQoSAKuoN3qK6fA/en-us_image_0000002824004299.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=A457DDB9E877323CCA02852C3086D4DAD27F66FB10A9942C586586871A03F177)
  1. TriggerStackUseAfterReturn() calls LeafFuncOfTriggerStackUseAfterReturn().
  2. LeafFuncOfTriggerStackUseAfterReturn() defines the local variable local_buffer in the function stack.
  3. The address of local_buffer is saved to the global pointer g_ptr.
  4. After LeafFuncOfTriggerStackUseAfterReturn() returns, the lifecycle of local_buffer ends, but g_ptr still stores the original address. TriggerStackUseAfterReturn() continues to access the stack memory where the original local_buffer is located through g_ptr, triggering an error.

**Conclusion and summary**

The root cause of this issue is that **LeafFuncOfTriggerStackUseAfterReturn()** saves the address of the local variable **local_buffer** to the global pointer **g_ptr**. After the function returns, the lifecycle of **local_buffer** ends. However, the program still accesses the original address through **g_ptr**, triggering an error when the local variable is accessed after the function returns.

**Case 2**: Dangling access caused by the local variable address escaping to the heap memory pointer

**Symptom**

HWASan detection is triggered during app running, the app crashes, and HWASan fault logs are generated.

**Problem analysis**

1. View the log content and determine the fault type.
  Evidence 1: According to the
  Reason:stack tag-mismatch
  and
  ERROR: HWAddressSanitizer: tag-mismatch
  fields, it can be confirmed that the local variable is accessed after it is returned in the code block/function.
  ```
  Module name:com.example.myapplication
  Version:1.0.0
  Pid:58020
  Uid:20020212
  Reason:stack tag-mismatch
  ==appspawn==58020==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007e82b6aaa4 at pc 0x00640b8b69b4
  READ of size 4 at 0x007e82b6aaa4 tags: 2f/00 (ptr/mem) in thread 58020
      #0 0x640b8b69b4  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb69b4) (BuildId: 0e5868d2ef93f14bc169442f3d39d4bb4dc7e3b8)
      #1 0x640b8b8618  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb8618) (BuildId: 0e5868d2ef93f14bc169442f3d39d4bb4dc7e3b8)
      #2 0x59f827010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  
  
  Cause: stack tag-mismatch
  Address 0x007e82b6aaa4 is located in stack of thread 58020
  Thread: T0 0x005a00002000 stack: [0x007e82379000,0x007e82b78000) sz: 8384512 tls: [0x005966ea98f0,0x005966ea9feb) rb:(102300/102300/102300) records(1330721/o:0) tid: 58020
  Previously allocated frames:
    record_addr:0x59ec538178 record:0x6ac400640b8b682c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb682c) (BuildId: 0e5868d2ef93f14bc169442f3d39d4bb4dc7e3b8)
    record_addr:0x59ec538170 record:0x6aca00640b8b692c  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb692c) (BuildId: 0e5868d2ef93f14bc169442f3d39d4bb4dc7e3b8)
    record_addr:0x59ec538168 record:0x752c00640b8b6f20  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb6f20) (BuildId: 0e5868d2ef93f14bc169442f3d39d4bb4dc7e3b8)
    record_addr:0x59ec538160 record:0x72f300640b8b6da0  (/data/storage/el1/bundle/libs/arm64/libentry.so+0xb6da0) (BuildId: 0e5868d2ef93f14bc169442f3d39d4bb4dc7e3b8)
  Searched 109570 records, find 0 with same addr 0x007e82b6aaa4
  ```
2. Analyze the error stack to locate the specific service code line.
  Use the llvm-addr2line tool or DevEco Studio's built-in stack tracing and analysis tool to parse the symbols of call stack #0 and locate the specific service code line. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  ==appspawn==58020==ERROR: HWAddressSanitizer: tag-mismatch on address 0x007e82b6aaa4 at pc 0x00640b8b69b4
  READ of size 4 at 0x007e82b6aaa4 tags: 2f/00 (ptr/mem) in thread 58020
      #0 StackUseAfterReturn() at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:356)
      #1 InjectStackUseAfterReturn(napi_env__*, napi_callback_info__*) at (C:/Users/Desktop/C/entry/src/main/cpp/napi_init.cpp:361)
      #2 0x59f827010c  (/system/lib64/platformsdk/libace_napi.z.so+0x7010c) (BuildId: 226dc0ffc65e2899a5e810b4acb58e65)
  ```
  The parsing result shows that the access error occurs in line **napi_init.cpp:356** of the **StackUseAfterReturn()** function.
3. Analyze the allocation stack to determine the object that triggers the access error.
  Parse the stack opening records in **Previously allocated frames**. In this case, the service address **libentry.so+0xb682c** is matched. Use the llvm-addr2line tool for parsing:
  ```
  llvm-addr2line -Cfpie libentry.so 0xb682c
  FunctionThatEscapesLocalObject() at .../entry/src/main/cpp/napi_init.cpp:348
  ```
  The parsing result is used to locate the stack opening position of **FunctionThatEscapesLocalObject()**, indicating that the abnormal stack object is defined in this function.
4. Analyze the control flow path, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/AO4YHVCDTX2JuoBOXj98kw/en-us_image_0000002795404334.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=782F20D67BF49AC5E10CAA54149F25D312EBB6F550C000A1145A67F2B4699100)
  1. Define a local pointer ptr in StackUseAfterReturn() and allocate heap memory using new int so that ptr initially points to the heap object.
  2. Call FunctionThatEscapesLocalObject() and pass the address of ptr. Define a local array local in the function.
  3. Assign the address of element 1 in local to ptr. In this case, ptr now points to the local stack object local.
  4. After FunctionThatEscapesLocalObject() returns, the lifetime of local ends, but ptr still holds the original address. Then, StackUseAfterReturn() continues to access the memory of the original local object through *ptr, eventually triggering an error.

**Conclusion and summary**

The root cause of this issue is that **FunctionThatEscapesLocalObject()** saves the address of the local array **local** in the function to the caller's pointer **ptr**. After the function returns, the lifetime of **local** ends, but the program continues to access the original address through **ptr**. As a result, an error occurs when the local variable is accessed after the function returns.

**Suggestion**

Do not save the address of a local object in a function to a location outside the function and continue to use the address after the function returns. If only the data in the object is required in subsequent processes, copy the data to an object with a longer lifetime before the function returns. If the object needs to be accessed through its address after the function returns, store the object in the heap memory and ensure that the object's lifetime covers the entire access process by managing its ownership and release time .
