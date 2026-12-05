---
title: "SIGSEGV Invalid Memory Access"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-cppcrash-sigsegv-fault-mode
fileName: bpta-stability-cppcrash-sigsegv-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > CppCrash Fault Types"
updated: "2026-11-23 13:53:47"
---
# SIGSEGV Invalid Memory Access

#### SEGV_MAPERR: Non-existent Memory Address

#### Root Cause

SEGV_MAPERR is a specific error code in the SIGSEGV (segmentation fault) signal, and its full name is Segmentation Violation - Map Error.

SEGV_MAPERR indicates that the program attempts to access an address that is not mapped to physical or virtual memory space. The program attempts to read or write a memory address, but the operating system detects that the address is not within the valid memory range of the current process.

#### Problem Analysis

Analysis process:

1. **Fault type identification:** Identify the fault type based on information such as the **Reason** field.
2. **Call stack analysis:** Further identify the cause of the problem based on information such as the call stack and registers to narrow down the analysis scope.
3. **Code analysis:** Locate the specific code line of the corresponding call stack, identify the cause of the exception in the code based on the code context, and make modifications accordingly.
4. **More logs:** You can use more logs to assist in fault locating and reproduce the fault scenario.

Common fault types are as follows:

1. Null pointer dereference
  This is the most common cause. When the pointer value is **NULL(0x0)** or a small address close to 0, attempting to read or write this address triggers this error.
  **Example:** For details, see case 1 below.
  ```
  int *ptr = nullptr;
  int value = *ptr; // crash: SEGV_MAPERR, fault addr 0x0
  ```
  **Features:** The fault address in the **Reason** field of the fault log is usually a very small value such as **0x0**, **0x4**, or **0x8**, and the message "probably caused by NULL pointer dereference" is also displayed.
2. Memory corruption
  When a memory corruption occurs and the address pointed to by the pointer is corrupted, if the corrupted pointer points to a fully-unmapped (non-existent) memory area, the error "SEGV_MAPERR" is reported. If the pointer points to an existing area but the permission is insufficient or the data is damaged, other errors (such as "SEGV_ACCERR") may be reported or a logic error may occur instead of an immediate crash.
  1. Dangling pointer or use-after-free
    The memory pointed to by the pointer has been freed or deleted, or the object has been destroyed, but the pointer is not set to null. The address is accessed again later.
    **Example:** For details, see case 2 below.
    ```
     int tmp = 1;
     int **p = new int*[10];
     *p = &tmp;
     delete [] p;
     **p = 2;
    ```
    **Features:** The last accessed pointer address usually starts with 6b. For example, x1:6b6b1e7f9352c001/x9:6b6b1e7f9352c001.
  2. Out-of-bounds access
    When an array is accessed, the index exceeds the allocated range, and the out-of-bounds address falls into an unallocated memory page.
    **Example:** For details, see case 4 below.
    ```
     char buff[1] = {0};
     buff[1] = 'a';  // Array out-of-bounds access,may not cause a crash.
     buff[100000000] = 'a';  // Accessing an array with an out-of-bounds index and an excessively large index will cause a crash.
    ```
    **Note:** If the out-of-bounds address is still within the valid stack or heap memory range, the system may not crash immediately or may exhibit data errors. In this scenario, it is recommended to use ASan to detect memory errors. However, if the out-of-bounds access is significant and touches an unmapped page, SEGV_MAPERR will be reported.
  3. Dynamic library released in advance
    The dynamic library is released by **dlclose** in advance. After the release, when a function in the dynamic library is called, the function pointer points to an invalid address, triggering SEGV_MAPERR. This is also a special type of use-after-free (UAF) issue.
    **Example:** For details, see case 6 below.
    ```
      void *handle = dlopen(path, RTLD_LAZY); // Loading dynamic libraries
      Add func = (Add)dlsym(handle, "add"); // Find the symbol
      dlclose(handle); // Release dynamic library
      func(); // Calling a Function in a Dynamic Library After the Library Is Released
    ```
    **Features:** The top of the stack is not mapped. The stack pointer does not fall into the executable segment of any dynamic library.
3. Stack overflow
  The stack space is exhausted due to excessive recursion or large local variables, and unmapped memory outside the stack boundary is accessed.
  **Example:** For details, see case 5 below.
  ```
  static void RecursiveFunction(int depth)
  {
      char buffer[1024];
      memset(buffer, 0, sizeof(buffer));
      if (depth < 10000) {
          RecursiveFunction(depth + 1);
      }
  }
  ```
  **Features:** The address of the operation when the fault occurs is not within the stack space. Generally, the **Reason** field contains "current thread stack low address = 0x000000xxxxxxxx, probably caused by stack-buffer-overflow". The faulty call stack caused by recursive calls also displays a maximum of 255 stack layers.
4. Multiple threads on a VM
  Since JavaScript is a single-threaded language, any JavaScript object can only be operated on the thread where it is created. Violating this rule can lead to multi-threading safety issues.
  **Example:** For details, see case 7 below.
  ```
      callNativeFunc(); // Saving the JS object on the native side.
      ...
      destroyJsobj(); // The JS object has been destroyed.
      ...
      callNativeFunc(); // The saved JS object is used by other threads.
  ```
  **Features:** The top of the stack is a library that operates on JavaScript objects, such as **libark_jsruntime.so**, **stub.an**, and **libace_napi.z.so**.
5. The STL library is non-thread-safe
  In scenarios where multiple threads operate on an STL container (such as **vector**, **map**, or **set**), exceptions may occur due to competition because the STL container is non-thread-safe.
  **Example:** For details, see case 3 below.
  ```
  std::vector<int> sharedVector = std::vector<int>();
  
  auto task = [&] {
      int counter = 0;
      while (true) {
          sharedVector.push_back(counter++);
      }
  };
  
  std::thread writerThread1(task);
  std::thread writerThread2(task);
  ```
  **Features:** The top of the stack is performing container operations.
6. Untrusted stack
  After the LR register on the stack is corrupted, the current function exits. When the function needs to return to the position where it was called to continue execution, the LR register saved on the stack is read to perform a jump. At this point, the address is invalid, triggering a crash. In this scenario, the stack frames 00 and 01 in the fault log are untrusted. 00 and 01 are trusted because they read the PC and LR from the current register.
  **Example:** For details, see case 8 below.
  ```
  void Func()
  {
      char buff[16];
      memset(buff, 0x41, 64); // Write cache, stack stepping
      return; // crash
  }
  ```
  **Features:** The "Failed to unwind stack, try to get unreliable call stack from #03 by reparsing thread stack" message is displayed in **LastFatalMessage**.

#### Keywords

Check whether the CppCrash fault log contains the following keywords:

- probably caused by NULL pointer dereference: null pointer dereference. Note that this message may also appear in other scenarios, for example, when multiple threads are running on a VM.
- 6b: UAF. The accessed register value starts with 6b.
- current thread stack low address = 0x000000xxx, probably caused by: stack overflow. The memory outside the stack is accessed.
- Not mapped: The dynamic library is uninstalled, and the address to be executed is not in the valid executable segment memory address.
- Failed to unwind stack, try to get unreliable call stack from #03 by reparsing thread stack: The stack is untrusted.

#### Case Analysis

**Case 1: null pointer dereference**

**Fault construction**

Use the following code to construct a fault in the native project of DevEco Studio:

```
napi_value TriggerInvalidMemoryMAPERR(napi_env env, napi_callback_info info)
{
    char *p = nullptr;
    p[1] = 1;
    return nullptr;
}
```

The following is an example of the fault log generated by the preceding function:

```
...
Reason:Signal:SIGSEGV(SEGV_MAPERR)@0x0000000000000001  probably caused by NULL pointer dereference
Fault thread info:
Tid:64855, Name:ppcrashanalysis
#00 pc 00000000000f3484 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerInvalidMemoryMAPERR(napi_env__*, napi_callback_info__*)+28)(0a973579a606828fd6f3e99787bb7e4c444f8464)
#01 pc 000000000005f7b0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(7fd796b76701cf17dca125280fa3cefd)
...
Registers:
x0:0000000000000000 x1:0000007e2ec711c0 x2:00000059e1c9f6c0 x3:0001000000000000
x4:00000013fffc1b50 x5:0000007e2ec711d0 x6:000000000000000d x7:000000000000000a
x8:0000000000000001 x9:0000000000000000 x10:0000000000000000 x11:0000000000010000
x12:0000000000000008 x13:0000000000000018 x14:00000000ffffffff x15:00000000000001e6
x16:00000059e1ce2b68 x17:00000059d8dd0504 x18:00000000000001d0 x19:00000059f3a4c000
x20:00000059eefaa100 x21:0000005b5e1b3468 x22:0000007e2ec711c0 x23:0000000000000000
x24:0000000000000122 x25:00000059e1ce5738 x26:0000007e2ec70fb0 x27:00000059d333e340
x28:0000000000000000 x29:0000007e2ec71140
lr:00000059e1c9f7b4 sp:0000007e2ec70ef0 pc:0000005b5e1b3484
pstate:0000000080001000 esr:0000000000000001
```

**Fault analysis**

1. Identify the fault type.
  Check **Reason**. The fault address is the minimum value **0x1**, and the message "probably caused by NULL pointer dereference" is displayed. Therefore, the fault is caused by null pointer dereference.
2. Analyze the call stack.
  Based on the call stack, decompile frame 00 (obtain the binary file that is not symbolized from the **entry\build\default\intermediates\cmake\default\obj\arm64-v8a** directory).
  ```
  .text:00000000000F347C                 ADRP            X8, #qword_1A0B50@PAGE
  .text:00000000000F3480                 LDR             X8, [X8,#qword_1A0B50@PAGEOFF]
  .text:00000000000F3484                 LDR             X8, [X8]
  .text:00000000000F3488                 STUR            X8, [X29,#-8]
  ```
  According to the assembly code, the problem occurs in LDR X8, [X8], where the value of the X8 register is accessed. In this case, the value of the X8 register is 01, which is a dereference of a null pointer. **When there are multiple pointers in the code line, you can read the assembly code to identify the pointer that causes the access exception.**
3. Analyze the code.
  Use the llvm-addr2line tool to parse the 00000000000f3484 offset address by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). (In this example, you can also use the direct redirection function of DevEco Studio fault logs.) The result points to **p[1] = 1** in the example, which confirms the conclusion of the call stack analysis. In actual practices, the issue may not be as obvious as in the example. You need to check the lifecycle of the pointer.
4. View more logs.
  In the current example, no additional logs are required for analysis. During actual issue analysis, you can analyze the lifecycle of the pointer based on the logs.

Conclusion: The crash is caused by dereferencing a null pointer.

**Suggestions**

- Troubleshooting suggestions
  - Check whether the lifecycle of the pointer is appropriate by chaining services.
  - Check whether multiple variables hold the same raw pointer. In this scenario, you can use shared_ptr.
  - Check whether there is a risk of concurrent access by multiple threads. In this scenario, proper lock protection must be implemented for shared resources.
  - If the issue cannot be located using the preceding methods, use the ASan version to reproduce the issue.
- Coding suggestions
  - Check the validity of a pointer before using it.
  - Avoid using raw pointers. Use the RAII mechanism of C++ for lifecycle management.
  - Do not copy or save a raw pointer in multiple locations.
  - After memory deallocation, manually assign the nullptr value to a manually managed pointer.

**Case 2: UAF issue analysis**

**Fault construction**

Use the following code to construct a fault in the native project of DevEco Studio:

```
napi_value TriggerInvalidMemoryMAPERRUAF(napi_env env, napi_callback_info info)
{
    int tmp = 1;
    int **p = new int* [10];
    *p = &tmp;
    delete [] p;
    **p = 2; // 2 : value
    return nullptr;
}
```

The following is an example of the fault log generated by the preceding function:

```
...
Reason:Signal:SIGSEGV(SEGV_MAPERR)@0x006b1e7f9352c001 
Fault thread info:
Tid:54719, Name:ppcrashanalysis
#00 pc 00000000000f36a8 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerInvalidMemoryMAPERRUAF(napi_env__*, napi_callback_info__*)+108)(61595c468ddd8bf122407e3c291e4d1b07fbcacf)
#01 pc 000000000005f7b0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(7fd796b76701cf17dca125280fa3cefd)
...
Registers:
x0:00000059d3a02400 x1:6b6b1e7f9352c001 x2:00000059e1c9f6c0 x3:0001000000000000
x4:00000013fffc1b50 x5:0000007e2ec711c0 x6:000000000000000d x7:000000000000000a
x8:0000000000000002 x9:6b6b1e7f9352c001 x10:6b6b000000000000 x11:00000059f47e87a0
x12:0000000000000008 x13:0000000000000018 x14:00000000ffffffff x15:0000000000000000
x16:0000005a062f4b20 x17:00000059d31baa04 x18:00000000000001d0 x19:00000059f3a4c000
x20:00000059eefaa100 x21:0000005b5c93363c x22:0000007e2ec711b0 x23:0000000000000000
x24:0000000000000172 x25:00000059e1ce5738 x26:0000007e2ec70fa0 x27:00000059d333e340
x28:1000000200000000 x29:0000007e2ec70ef0
lr:0000005b5c933698 sp:0000007e2ec70ec0 pc:0000005b5c9336a8
pstate:0000000020001000 esr:006b1e7f9352c001
```

**Fault analysis**

1. Identify the fault type.
  Check **Reason**. Only the fault address is displayed, and no other information is displayed. Check the fault address 0x006b1e7f9352c001 in the register. The register contains **x1:6b6b1e7f9352c001/x9:6b6b1e7f9352c001**, both starting with 6b. Therefore, it is determined that the fault is caused by UAF.
2. Analyze the call stack.
  Decompile the 00 frame based on the call stack. (Obtain the binary file with symbols from the **entry\build\default\intermediates\cmake\default\obj\arm64-v8a** directory.)
  ```
  .text:00000000000F369C                 LDR             X8, [SP,#0x40+var_30]
  .text:00000000000F36A0                 LDR             X9, [X8]
  .text:00000000000F36A4                 MOV             W8, #2
  .text:00000000000F36A8                 STR             W8, [X9]
  .text:00000000000F36AC                 BRK             #1
  ```
  According to the assembly code, you can see that the problem lies in STR W8, [X9]. This indicates that the value pointed to by the x9 register needs to be accessed. The value of the X9 register starts with 6b, indicating that the memory has been released. For details about the explanation of 6b, see [Crash Fault Caused by Memory Problems](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cppcrash-guidelines#crash-fault-caused-by-memory-problems).
3. Analyze the code.
  Use the llvm-addr2line tool to parse the 00000000000f36a8 offset address by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). (In this example, you can also use the direct redirection function of DevEco Studio fault logs.) The result points to **p = 2** in the example, which confirms the conclusion of the call stack analysis.
4. View more logs.
  In actual problem analysis, you can use the HiLog logs to connect service processes, analyze the pointer lifecycle, and locate the position where the pointer is improperly released.

Conclusion: The crash is triggered when the released memory is accessed. You need to check related pointers to ensure a valid lifecycle and prevent UAF issues.

**Suggestions**

- Troubleshooting suggestions
  - Check whether the lifecycle of the pointer is appropriate by chaining services.
  - Check whether there is a time sequence issue and whether the pointer has been released in advance.
  - Check whether multiple variables hold the same raw pointer.
  - Check whether there is a risk of concurrent access by multiple threads. In this scenario, proper lock protection must be implemented for shared resources.
  - If the issue cannot be located using the preceding methods, use the ASan version to reproduce the issue.
- Coding suggestions
  - Use the RAII mechanism of C++ for lifecycle management.
  - After memory deallocation, manually assign the nullptr value to a manually managed pointer.
  - Use smart pointers for memory management.

**Case 3: non-thread-safe STL container**

**Fault construction**

Use the following code to construct a fault in the native project of DevEco Studio:

```
napi_value TriggerStlContainerRace(napi_env env, napi_callback_info info)
{
    volatile bool stopThreads = false;
    std::vector<int> sharedVector = std::vector<int>();
    
    std::thread writerThread1([&] {
        int counter = 0;
        while (!stopThreads) {
            sharedVector.push_back(counter++);
        }
    });
    
    std::thread writerThread2([&] {
        int counter = 0;
        while (!stopThreads) {
            sharedVector.push_back(counter++);
        }
    });
    
    sleep(5); // 5 : wait time
    
    stopThreads = true;
    writerThread2.join();
    writerThread1.join();
    return nullptr;
}
```

The preceding sample code cannot stably generate SIGSEGV(SEGV_MAPERR). Due to the randomness of multi-thread concurrency, there is a possibility that other types of faults such as SIGSEGV(SEGV_ACCERR) are generated.

The following is an example of the SIGSEGV(SEGV_MAPERR) fault log generated by the preceding code:

```
Reason:Signal:SIGSEGV(SEGV_MAPERR)@0xfffffffffffff9d0 
Fault thread info:
Tid:11840, Name:ppcrashanalysis
#00 pc 0000000000145170 /system/lib/ld-musl-aarch64.so.1(memcpy+432)(b542f5b9ca34c1f117b06c04e67f8604)
#01 pc 0000000000013a00 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#02 pc 0000000000013794 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#03 pc 0000000000013618 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#04 pc 00000000000134fc /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#05 pc 00000000000132c0 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#06 pc 0000000000012a2c /data/storage/el1/bundle/libs/arm64/libentry.so(std::__n1::vector<int, std::__n1::allocator<int>>::__swap_out_circular_buffer(std::__n1::__split_buffer<int, std::__n1::allocator<int>&>&)+136)(75af9681c85ad20a8b6b2c7088a4428784459547)
#07 pc 00000000000125c4 /data/storage/el1/bundle/libs/arm64/libentry.so(void std::__n1::vector<int, std::__n1::allocator<int>>::__push_back_slow_path<int>(int&&)+172)(75af9681c85ad20a8b6b2c7088a4428784459547)
#08 pc 0000000000012418 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#09 pc 0000000000012388 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547) // sharedVector->push_back(counter++);
#10 pc 00000000000122ec /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#11 pc 00000000000122c8 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#12 pc 00000000000120a0 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#13 pc 00000000001e02cc /system/lib/ld-musl-aarch64.so.1(start+240)(b542f5b9ca34c1f117b06c04e67f8604)
Registers:
x0:0000005bc0e00f60 x1:0000000000000000 x2:fffffffffffff9e0 x3:0000000000000000
x4:fffffffffffff9e0 x5:0000005bc0e00940 x6:0000005bc0e00940 x7:000032c17916f69b
x8:fffffffffffffe78 x9:0000000000000004 x10:fffffffffffffe78 x11:0000005bc0d7e610
x12:0000000000000000 x13:0000005b0cb4f000 x14:0000005bc0e00f60 x15:0000000000000000
x16:0000005d1dd1d000 x17:0000005b0c874fc0 x18:00000000000001d0 x19:0000005bbfa06908
x20:0000005bbfa068f8 x21:0000005b0cc23000 x22:0000000000000000 x23:0000005bbf904000
x24:0000005bbfa06938 x25:0000005bbfa06918 x26:0000005bbfa06908 x27:0000005bbfa068f8
x28:0000005b0c944518 x29:0000005bbfa06340
lr:0000005d1dd13a04 sp:0000005bbfa062e0 pc:0000005b0c875170
pstate:0000000000001000 esr:0000000092000004
Other thread info:
...
Tid:11841, Name:ppcrashanalysis
#00 pc 0000000000012890 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#01 pc 00000000000145a8 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#02 pc 000000000001456c /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#03 pc 000000000001453c /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)  // sharedVector.push_back();
#04 pc 00000000000144c4 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#05 pc 00000000000144a0 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#06 pc 0000000000014278 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#07 pc 00000000001e02cc /system/lib/ld-musl-aarch64.so.1(start+240)(b542f5b9ca34c1f117b06c04e67f8604)
```

**Fault analysis**

1. Identify the fault type.
  According to the analysis of the **Reason** field, the fault address 0xfffffffffffff9d0 is not a valid memory address. The top of the stack is **memcpy**, indicating that an abnormal pointer is passed to memcpy.
2. Analyze the call stack.
  Analyze the call stack of the faulty thread to determine the cause of the abnormal pointer transfer. Use the llvm-addr2line tool to parse the offset address by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344) (or use the stack frame jump function of DevEco Studio). The analysis shows that frame 09 is performing the push_back operation on the vector. Therefore, the access issue is likely caused by the vector memory being corrupted. The STL container is not thread-safe. By checking the call stacks of other threads, it is found that thread 11841 is also accessing the vector. It is inferred that the issue is caused by concurrent access.
3. Analyze the code.
  By analyzing the code, it is found that the faulty thread and the thread in step 2 are accessing the same vector. It can be confirmed that the memory issue is caused by concurrent access to the vector.
4. View more logs.
  In actual services, you can sort out the service process based on the logs to assist in problem analysis.

Conclusion: The crash is caused by concurrent operations on the non-thread-safe STL vector container.

**Suggestions**

- Troubleshooting suggestions
  - In actual problem analysis, there is a high probability that the stack of another thread operating the vector cannot be captured because the first site of the problem is not available when the problem is triggered. In this case, use the ASan version to reproduce the problem and capture the stack to locate the problem.
  - If the top of the stack is operating the STL container, check the code to see whether the problem is caused by concurrent access.
- Coding suggestions
  - STL containers are non-thread-safe. When concurrent access is required, lock protection is required to prevent concurrency.

**Case 4: out-of-bounds array**

**Fault construction**

Use the following code to construct a fault in the native project of DevEco Studio:

```
napi_value TriggerArrayOverflow(napi_env env, napi_callback_info info)
{
    constexpr size_t size = 10;
    int *arr = new int[size];
    const uint32_t bigSize = 100000000;
    arr[bigSize] = 42; // 42 : value
    delete[] arr;
    return nullptr;
}
```

The following is an example of the fault log generated by the preceding function:

```
...
Reason:Signal:SIGSEGV(SEGV_MAPERR)@0x0000005b7ab10b50 
Fault thread info:
Tid:38172, Name:ppcrashanalysis
#00 pc 00000000000f34a8 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerArrayOverflow(napi_env__*, napi_callback_info__*)+56)(cfc15fd6462d53ec7e8602acf4618f454b5475bc)
#01 pc 000000000005f7b0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(7fd796b76701cf17dca125280fa3cefd)
...
Registers:
x0:0000005b62d98750 x1:6b6b1e7d05f5c0f1 x2:00000059e1c9f6c0 x3:0001000000000000
x4:00000013fffc1b50 x5:0000007e2ec711d0 x6:000000000000000d x7:000000000000000a
x8:000000000000002a x9:0000005b62d98750 x10:0000000017d78400 x11:0000005b62d98750
x12:0000000000000008 x13:0000000000000018 x14:00000000ffffffff x15:0000000000000000
x16:0000005a07034b18 x17:00000059d31ba800 x18:00000000000001d0 x19:00000059f3a4c000
x20:00000059eefaa100 x21:0000005b5e473470 x22:0000007e2ec711c0 x23:0000000000000000
x24:0000000000000122 x25:00000059e1ce5738 x26:0000007e2ec70fb0 x27:00000059d333e340
x28:0000000000000000 x29:0000007e2ec70f00
lr:0000005b5e473494 sp:0000007e2ec70ed0 pc:0000005b5e4734a8
pstate:0000000060001000 esr:0000005b7ab10b50
...
Maps:
...
5b62521000-5b63321000 rw-p 00000000 [anon:native_heap:jemalloc]
5b63321000-5b646cb000 r--p 00000000 /system/fonts/HarmonyOS_Sans_SC.ttf
5b646cb000-5b656cb000 rw-p 00000000 [anon:native_heap:jemalloc]
7e2e47d000-7e2e47f000 ---p 00000000 [guard]
7e2e47f000-7e2ec7d000 rw-p 00000000 [stack]
```

**Fault analysis**

1. Identify the fault type.
  Check the fault address 0x0000005b7ab10b50 in the **Reason** field. No related record is found in the register except the ESR register. No directly associated memory segment is found in Maps. Therefore, the fault type is not determined for the time being.
2. Analyze the call stack.
  Decompile the 00 frame using the **llvm-objdump.exe -C -S -l -d libentry.so | c++filt.exe > obj.asm** command based on the call stack. (Obtain the binary file with symbols from the **entry\build\default\intermediates\cmake\default\obj\arm64-v8a** directory.)
  ```
  00000000000f3470 <TriggerArrayOverflow(napi_env__*, napi_callback_info__*)>:
  ; TriggerArrayOverflow(napi_env__*, napi_callback_info__*)():
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:81
  ; napi_value TriggerArrayOverflow(napi_env env, napi_callback_info info) {
  f3470: d10103ff     	sub	sp, sp, #64
  f3474: a9037bfd     	stp	x29, x30, [sp, #48]
  f3478: 9100c3fd     	add	x29, sp, #48
  f347c: f81f83a0     	stur	x0, [x29, #-8]
  f3480: f81f03a1     	stur	x1, [x29, #-16]
  f3484: d2800148     	mov	x8, #10
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:83
  ;     constexpr size_t size = 10;
  f3488: f9000fe8     	str	x8, [sp, #24]
  f348c: d2800500     	mov	x0, #40
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:84
  ;     int *arr = new int[size];
  f3490: 940274f4     	bl	0x190860 <_Znam@plt>
  f3494: f9000be0     	str	x0, [sp, #16]
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:86
  ;     arr[100000000] = 42;
  f3498: f9400be9     	ldr	x9, [sp, #16]
  f349c: d290800a     	mov	x10, #33792
  f34a0: f2a2faea     	movk	x10, #6103, lsl #16
  f34a4: 52800548     	mov	w8, #42
  f34a8: b82a6928     	str	w8, [x9, x10]
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:87
  ;     delete[] arr;
  f34ac: f9400be8     	ldr	x8, [sp, #16]
  f34b0: f90007e8     	str	x8, [sp, #8]
  f34b4: f1000108     	subs	x8, x8, #0
  f34b8: 1a9f17e8     	cset	w8, eq
  f34bc: 370000a8         tbnz	w8, #0, 0xf34d0 <TTriggerArrayOverflow(napi_env__*, napi_callback_info__*)+0x60>
  f34c0: 14000001          b	0xf34c4 <TTriggerArrayOverflow(napi_env__*, napi_callback_info__*)+0x54>
  f34c4: f94007e0     	ldr	x0, [sp, #8]
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:87
  ;     delete[] arr;
  f34c8: 940274fa     	bl	0x1908b0 <_ZdaPv@plt>
  f34cc: 14000001         b	0xf34d0 <TTriggerArrayOverflow(napi_env__*, napi_callback_info__*)+0x60>
  f34d0: aa1f03e0     	mov	x0, xzr
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:88
  ;     return nullptr;
  f34d4: a9437bfd     	ldp	x29, x30, [sp, #48]
  f34d8: 910103ff     	add	sp, sp, #64
  f34dc: d65f03c0     	ret
  ```
  The fault instruction is str w8, [x9, x10]. Copy the value of **w8** to the memory address where [x9, x10] is located, that is, x9 + x10 = 0x5B7AB10B50. Check the Maps content. The address does not fall within any address segment, and the closest address is the **native_heap** segment. Analyze the assembly code. x9 is the stack memory allocated by **new**, and the segment pointed to by the x9 register falls within the 5b62521000-5b63321000 rw-p 00000000 [anon:native_heap:jemalloc] segment, which is as expected. Accessing x9 + x10 is to access a segment of memory with x9 as the base address. The crash is caused by an attempt to access an invalid address. In this example, x10 is excessively large, which is obviously an excessively large invalid index.
3. Analyze the code.
  Use the llvm-addr2line tool to parse the 00000000000f34a8 offset address by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). (In this example, you can also use the direct redirection function of DevEco Studio fault logs.) The result points to the **arr[bigSize] = 42** code line in the example. Here, array access is performed. By analyzing the preceding and following code, it can be determined that this is an access to an out-of-bounds array, which is consistent with the analysis result in step 2. Therefore, it can be determined that the current problem is out-of-bounds array access.
4. View more logs.
  In actual services, if the array is a variable-length array, you need to determine whether out-of-bounds access occurs based on logs.

Conclusion: The crash is caused by out-of-bounds array access.

**Suggestions**

- Troubleshooting suggestions
  - Check whether out-of-bounds access occurs on the index.
- Coding suggestions
  - Perform boundary check before accessing an array.
  - When using the for loop in C++, pay special attention to the iteration operations such as deletion.
    ```
        void Func()
        {
            std::vector<int> c{0, 1, 2, 3, 4, 5, 6, 7, 8, 9};
            // Positive example
            for (std::vector<int>::iterator it = c.begin(); it != c.end();)
            {
                if (*it % 2 == 0) {
                    it = c.erase(it);
                } else {
                    ++it;
                }
            }
            // counter example
            for (std::vector<int>::iterator it = c.begin(); it != c.end(); ++it)
            {
                if (*it % 2 == 0) {
                    it = c.erase(it);
                }
            }
        }
    ```

**Case 5: stack overflow**

**Fault construction**

Use the following code to construct a fault in the native project of DevEco Studio:

```
static void RecursiveFunction(int depth)
{
    char buffer[1024];
    memset_s(buffer, sizeof(buffer), 0, sizeof(buffer));
    if (depth < 10000) { // 10000 : depth
        RecursiveFunction(depth + 1);
    }
}

napi_value TriggerStackOverflow(napi_env env, napi_callback_info info)
{
    RecursiveFunction(0);
    return 0;
}
```

The following is an example of the fault log generated by the preceding function:

```
...
Reason:Signal:SIGSEGV(SEGV_MAPERR)@0x0000007e6f57afb4  current thread stack low address = 0x0000007e6f57b000, probably caused by stack-buffer-overflow
Fault thread info:
Tid:13753, Name:ppcrashanalysis
#00 pc 000000000000c50c /data/storage/el1/bundle/libs/arm64/libentry.so(4077e1c7e7f6d108a2601e77d5e88f16386c1416)
#01 pc 000000000000c540 /data/storage/el1/bundle/libs/arm64/libentry.so(4077e1c7e7f6d108a2601e77d5e88f16386c1416)
#02 pc 000000000000c540 /data/storage/el1/bundle/libs/arm64/libentry.so(4077e1c7e7f6d108a2601e77d5e88f16386c1416)
#03 pc 000000000000c540 /data/storage/el1/bundle/libs/arm64/libentry.so(4077e1c7e7f6d108a2601e77d5e88f16386c1416)
...
#254 pc 000000000000c540 /data/storage/el1/bundle/libs/arm64/libentry.so(4077e1c7e7f6d108a2601e77d5e88f16386c1416)
#255 pc 000000000000c540 /data/storage/el1/bundle/libs/arm64/libentry.so(4077e1c7e7f6d108a2601e77d5e88f16386c1416)
...
Registers:
x0:0000000000001e5a x1:0000000000000000 x2:ffffffffffffffe8 x3:0000007e6f57b780
x4:0000007e6f57b7e8 x5:0000000000000004 x6:0000000080000000 x7:7f7f7f7f7f7f7f7f
x8:83777015dae2003f x9:0000000000002710 x10:6b6b000000000000 x11:0000005c8fd7d100
x12:0000000000000000 x13:aaaaaaaa00000000 x14:000000003b9ac9ff x15:0000000000000000
x16:0000005b356d45c8 x17:0000005a842d01c0 x18:00000000000001d0 x19:0000005b2615c000
x20:0000005b21692c00 x21:0000007e6fd6cfa0 x22:0000005b356ca250 x23:0000000000000000
x24:0000000000000122 x25:0000005b105d9d88 x26:0000007e6fd6cd90 x27:0000005a8468a5d0
x28:0000005b0d99f2d8 x29:0000007e6f57b3c0
lr:0000005b356cc544 sp:0000007e6f57afb0 pc:0000005b356cc50c
pstate:0000000080001000 esr:0000000092000047
...
FaultStack:
...
    0000007e6f57afa0 ffffffffffffffff
    0000007e6f57afa8 ffffffffffffffff
sp0:0000007e6f57afb0 ffffffffffffffff
    0000007e6f57afb8 ffffffffffffffff
    0000007e6f57afc0 ffffffffffffffff
    0000007e6f57afc8 ffffffffffffffff
    0000007e6f57afd0 ffffffffffffffff
    0000007e6f57afd8 ffffffffffffffff
    0000007e6f57afe0 ffffffffffffffff
    0000007e6f57afe8 ffffffffffffffff
    0000007e6f57aff0 ffffffffffffffff
    0000007e6f57aff8 ffffffffffffffff
    0000007e6f57b000 0000000000000000
    0000007e6f57b008 0000000000000000
    0000007e6f57b010 0000000000000000
    0000007e6f57b018 0000000000000000
    0000007e6f57b020 0000000000000000
    0000007e6f57b028 0000000000000000
    0000007e6f57b030 0000000000000000
    0000007e6f57b038 0000000000000000
    0000007e6f57b040 0000000000000000
...
Maps:
...
5c9688f000-5c9708f000 rw-p 00000000 [anon:ffrt_coroutine_stack]
7e6f579000-7e6f57b000 ---p 00000000 [guard]
7e6f57b000-7e6fd79000 rw-p 00000000 [stack]
```

**Fault analysis**

1. Identify the fault type.
  According to the **Reason** field, the current problem may be stack overflow. Further check shows that the fault address 0x0000007e6f57afb4 is not within the stack range 7e6f57b000-7e6fd79000 rw-p 00000000 [stack]. Therefore, the problem is caused by stack overflow. According to the call stack, recursive calls occur, which is often a cause of stack overflow. Therefore, it can be confirmed that the current problem is stack overflow.
2. Analyze the call stack.
  Based on the call stack, decompile frame 00 (obtain the binary file with symbols from the **entry\build\default\intermediates\cmake\default\obj\arm64-v8a** directory).
  ```
  .text:000000000000C4EC _ZL17RecursiveFunctioni                 ; CODE XREF: StackOverflow(napi_env__ *,napi_callback_info__ *)+48�p
  .text:000000000000C4EC                                         ; RecursiveFunction(int)+54
  .text:000000000000C4EC
  .text:000000000000C4EC var_41C         = -0x41C
  .text:000000000000C4EC var_418         = -0x418
  .text:000000000000C4EC var_10          = -0x10
  .text:000000000000C4EC var_8           = -8
  .text:000000000000C4EC var_s0          =  0
  .text:000000000000C4EC
  .text:000000000000C4EC                 STP             X29, X30, [SP,#-0x10+var_10]! ; Alternative name is '$x.181'
  .text:000000000000C4F0                 STR             X28, [SP,#0x10+var_s0]
  .text:000000000000C4F4                 MOV             X29, SP
  .text:000000000000C4F8                 SUB             SP, SP, #0x410
  .text:000000000000C4FC                 ADRP            X8, #qword_14350@PAGE
  .text:000000000000C500                 LDR             X8, [X8,#qword_14350@PAGEOFF]
  .text:000000000000C504                 LDR             X8, [X8]
  .text:000000000000C508                 STUR            X8, [X29,#var_8]
  .text:000000000000C50C                 STR             W0, [SP,#0x420+var_41C]
  .text:000000000000C510                 ADD             X0, SP, #0x420+var_418
  .text:000000000000C514                 MOV             W1, WZR
  ```
  The fault instruction is STR W0, [SP, #0x420+var_41C], which is used to push the value of the W8 register to the stack. The fault address is 0x0000007e6f57afb4, which is not within the stack space range of 7e6f57b000-7e6fd79000. This is a stack overflow issue.
3. Analyze the code.
  By examining the code at the top of the stack, it is found that the **RecursiveFunction** function is called recursively. In addition, the function has a local variable with a size of 1024. When a recursive call occurs, the stack push operation quickly consumes the stack space, resulting in a stack overflow.
4. View more logs.
  In actual services, you need to analyze the cause of recursion based on the logs. Why is the recursion not terminated? If the analysis shows that recursion is necessary, you need to modify the recursive function to prevent continuous allocation of stack memory and instead use heap memory.

Conclusion: The stack overflow is caused by the rapid consumption of stack memory due to recursive calls.

**Suggestions**

- Troubleshooting suggestions
  - Check whether the recursive calls are appropriate for the service.
  - Check whether it is appropriate to continuously allocate large blocks of stack memory for the service.
- Coding suggestions
  - Avoid improper recursive calls and set appropriate conditions to terminate recursion.
  - Avoid allocating large blocks of stack memory in functions. If large memory is required, use heap memory instead. For memory that can be reused, use parameter reference passing for sharing.
  - In signal processing functions, the stack space is relatively small (typically 24 KB). Do not use excessively large stack memory in signal processing functions. Overly complex code implementation is not recommended to prevent deep function nesting.

**Case 6: dynamic library released in advance**

**Fault construction**

Use the following code to construct a fault in the native project of DevEco Studio:

```
using Add = int (*)(int, int);
napi_value CallMathAdd(napi_env env, napi_callback_info info)
{
    size_t argc = 3;
    napi_value args[3] = {nullptr};
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
    int value0;
    napi_get_value_int32(env, args[0], &value0);
    int value1;
    napi_get_value_int32(env, args[1], &value1);
    size_t length = 0;
    napi_status status = napi_get_value_string_utf8(env, args[2], nullptr, 0, &length);
    if (status != napi_ok) {
        return nullptr;
    }
    char *path = new char[length + 1];
    memset_s(path, length + 1, 0, length + 1);
    napi_get_value_string_utf8(env, args[2], path, length + 1, &length); // 2 : argv
    void *handle = dlopen(path, RTLD_LAZY);
    if (handle == nullptr) {
        OH_LOG_ERROR(LOG_APP, "[%s@%d] dlopen failed:%s", __func__, __LINE__, dlerror());
        return nullptr;
    }
    napi_value result = nullptr;
    Add addFunc = reinterpret_cast<Add>(dlsym(handle, "add")); // Get function address from dynamic library
    if (addFunc == nullptr) {
        OH_LOG_ERROR(LOG_APP, "[%s@%d] dlsym failed:%s", __func__, __LINE__, dlerror());
        return nullptr;
    }
    dlclose(handle); // Release dynamic library
    int ret = addFunc(value0, value1); // Call function after dynamic library is released
    status = napi_create_int32(env, ret, &result);
    delete[] path;
    if (status != napi_ok) {
        return nullptr;
    }
    return result;
}
```

In addition, the dynamic library dependency and path are required. For details about how to import the dynamic library, see [Calling dlopen to Reference an .so Library](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/integrate-third-party-dlls#calling-dlopen-to-reference-an-so-library).

The following is an example of the fault log generated by the preceding function:

```
...
Reason:Signal:SIGSEGV(SEGV_MAPERR)@0x0000007adc3817ac 
Fault thread info:
Tid:27689, Name:ppcrashanalysis
#00 pc 0000007adc3817ac Not mapped
#01 pc 000000000000eef0 /data/storage/el1/bundle/libs/arm64/libentry.so(6648c6a709ee9454c89f7a4f24629f08350ffcad)
#02 pc 000000000005f820 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(3469b98d825ff0165844454647e06a37)
#03 pc 0000000000e8b488 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
#04 pc 000000000047e868 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis3Imm8V8V8V8V8StwCopy+460)
...
Registers:
x0:0000000000000001 x1:0000000000000002 x2:0000000000000000 x3:ffffffffffffffff
x4:0000000000000000 x5:0000000000000000 x6:725e6865625e7368 x7:7f7f7f7f7f7f7f7f
x8:0000007adc3817ac x9:0000007fa6c883d0 x10:0000000000000000 x11:00000059b44eab30
x12:00000059b44eab30 x13:0000000000000000 x14:0000000000000000 x15:0000000000000000
x16:0000007adc382a80 x17:00000059b444af6c x18:00000000000001d0 x19:0000007fa6c88420
x20:0000006db7186080 x21:0000007adeb4e81c x22:0000007fa6c888b0 x23:0000000000000000
x24:0000000000000002 x25:00000079bc065838 x26:0000007fa6c886a0 x27:00000059b44ea340
x28:0000002f4f6c70d0 x29:0000007fa6c885e0
lr:0000007adeb4eef4 sp:0000007fa6c88340 pc:0000007adc3817ac
pstate:0000000020001800 esr:0000000082000007
...
Maps:
...
7adaea0000-7adc24a000 r--p 00000000 /system/fonts/HarmonyOS_Sans_SC.ttf
7adc24a000-7adc24c000 ---p 00000000 [anon:guard:27776]
7adc24c000-7adc34d000 rw-p 00000000 [anon:stack:27776]
7adc450000-7adcc50000 rw-p 00000000 [anon:ffrt_coroutine_stack]
7adcc50000-7adcc52000 ---p 00000000 [anon:guard:27778]
7adcc52000-7adcd53000 rw-p 00000000 [anon:stack:27778]
...
```

**Fault analysis**

1. Identify the fault type.
  The **Reason** field provides only the fault address 0x0000007adc3817ac. This address is the function address of frame 00, which is displayed as "Not mapped". Based on this information, it can be preliminarily determined that the issue is caused by the unloading of the dynamic library.
2. Analyze the call stack.
  Based on the call stack, decompile frame 01 (obtain the binary file with symbols from the **entry\build\default\intermediates\cmake\default\obj\arm64-v8a** directory).
  ```
  .text:000000000000EEE0
  .text:000000000000EEE0 loc_EEE0                                ; CODE XREF: NAPI_Global_CallMathAdd(napi_env__ *,napi_callback_info__ *)+688
  .text:000000000000EEE0                                         ; NAPI_Global_CallMathAdd(napi_env__ *,napi_callback_info__ *):loc_EED
  .text:000000000000EEE0                 LDR             X8, [X19,#0x48]
  .text:000000000000EEE4                 LDR             W0, [X19,#0x34]
  .text:000000000000EEE8                 LDR             X9, [X19,#0xF0]
  .text:000000000000EEEC                 LDR             W1, [X9]
  .text:000000000000EEF0                 BLR             X8
  .text:000000000000EEF4                 STR             W0, [X19,#0x164]
  .text:000000000000EEF8                 LDR             W7, [X19,#0x164]
  .text:000000000000EEFC                 MOV             W0, WZR
  ```
  According to the preceding assembly code, the statement that triggers the fault is BLR X8, which redirects the code to the address of the X8 register. This is a function call. Directly view the code.
3. Analyze the code.
  Use the llvm-addr2line tool to parse the 000000000000eef0 offset address by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). (In this example, you can also use the direct redirection function of DevEco Studio fault logs.) The result points to **int ret = addFunc(value0, value1)** in the example. Based on the assembly code in step 2, it can be determined that an exception occurs when the function pointer of the dynamic library is called. Based on the context of the code, it can be determined that the dynamic library where the function is located has been closed using **dlclose**.
4. View more logs.
  In actual issue analysis, you can analyze the lifecycle of the dynamic library based on the logs.

Conclusion: The dynamic library is released in advance. As a result, a crash occurs when a function in the dynamic library is called.

**Suggestions**

- Troubleshooting suggestions
  - Check the lifecycle management of the dynamic library in the service and ensure that functions in the library are not called after the dynamic library is released.
  - Check whether multiple threads are operating the same dynamic library and whether improper dynamic library management is performed.
- Coding suggestions
  - Pay attention to the lifecycle management of the dynamic library to prevent improper release, especially multi-thread concurrency issues.
  - You can use singleton to manage and release the dynamic library in a unified manner.
  - After the dynamic library is opened, do not save or transfer the function pointer. If you need to save or transfer the function pointer, ensure that the dynamic library is valid.

**Case 7: multiple threads on a VM**

**Fault construction**

Use the following code to construct a fault in the native project of DevEco Studio:

Provide the code for saving and using the JavaScript object on the Node-API side.

```
static napi_env global_env = nullptr;
napi_value SaveEnv(napi_env env, napi_callback_info info)
{
    global_env = env; // Save JS environment
    return nullptr;
}

napi_value UseEnv(napi_env env, napi_callback_info info)
{
    // Use saved JS environment
    size_t parameterCount = 1;
    napi_value parameters[1] = {0};
    napi_value thisVar = nullptr;
    void *data = nullptr;
    if (napi_get_cb_info(global_env, info, &parameterCount, parameters, &thisVar, &data) != napi_ok) {
        return nullptr;
    }
    
    napi_ref callbackRef = nullptr;
    if (napi_create_reference(global_env, parameters[0], 1, &callbackRef) != napi_ok) {
        return nullptr;
    }
    napi_value callbackFunc = nullptr;
    if (napi_get_reference_value(global_env, callbackRef, &callbackFunc) != napi_ok) {
        return nullptr;
    }
    napi_value recv = nullptr;
    if (napi_get_undefined(global_env, &recv) != napi_ok) {
        return nullptr;
    }
    napi_value result = nullptr;
    napi_value callbackValues[] = { nullptr };
    if (napi_call_function(global_env, recv, callbackFunc, sizeof(callbackValues) / sizeof(napi_value), callbackValues,
                           &result) != napi_ok) {
        return nullptr;
    }
    if (napi_delete_reference(global_env, callbackRef) != napi_ok) {
        return nullptr;
    }
    return nullptr;
}
```

Provide the worker thread on the ETS side to call the Node-API to save the JS object.

```
import dfxNapi from 'libentry.so';

import type { MessageEvents, ErrorEvent } from '@kit.ArkTS';
import { worker } from '@kit.ArkTS';
import { hilog } from '@kit.PerformanceAnalysisKit';

const ARRAY_FILL_VALUE: number = 3;
const LOG_DOMAIN: number = 0x0000;
const LOG_TAG: string = 'WorkerManager';

// Creates a worker thread object for communicating with the sink main thread.
const workerPort = worker.workerPort;

// Information received by the worker thread from the host main thread.
workerPort.onmessage = (e: MessageEvents): void => {
  dfxNapi.SaveEnv();

  // The worker thread sends information to the host main thread.
  const view = new Int8Array().fill(ARRAY_FILL_VALUE);
  workerPort.postMessage(view);
};

// Callback function for the error occurred in the worker thread.
workerPort.onerror = (err: ErrorEvent): void => {
  hilog.error(LOG_DOMAIN, LOG_TAG, 'worker.ets onerror' + err.message);
};
```

Provide the code for using the JavaScript object saved on the Node-API side after the worker thread is destroyed.

```
private MultiThread(): void {
  // Create a Worker object in the host thread.
  const workerInstance = new worker.ThreadWorker('entry/ets/workers/worker.ets');
  // The host thread passes information to the worker thread.
  const buffer = new ArrayBuffer(BUFFER_SIZE);
  workerInstance.postMessage(buffer);
  // The sink main thread receives information from the worker thread.
  workerInstance.onmessage = (e: MessageEvents): void => {
    // Destroy the Worker object.
    workerInstance.terminate();

    dfxNapi.UseEnv(() => {
      hilog.info(LOG_DOMAIN, 'DFX', `create_object callback`);
    });
  };
  // After calling terminate, execute onexit.
  workerInstance.onexit = (): void => {
    hilog.error(LOG_DOMAIN, LOG_TAG, 'main thread terminate');
  };

  workerInstance.onAllErrors = (err: ErrorEvent): void => {
    hilog.error(LOG_DOMAIN, LOG_TAG, 'main error message ' + err.message);
  };
}
```

Worker configuration declaration:

```
// entry\build-profile.json5
{
  "buildOption": {
    "sourceOption": {
      "workers": [
        "./src/main/ets/workers/save_env_worker.ets",
      ]
    },
  }
}
```

The following is an example of the fault log generated by the preceding code:

```
...
Reason:Signal:SIGSEGV(SEGV_MAPERR)@0x00000000000001f0  probably caused by NULL pointer dereference
Fault thread info:
Tid:28546, Name:ppcrashanalysis
#00 pc 000000000021ac18 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::ConstantPool::GetStringFromCache(panda::ecmascript::JSThread*, panda::ecmascript::JSTaggedValue, unsigned int)+2032)(ac2f8c031d558352edfdc1f1e48a80da)
#01 pc 000000000021a358 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::RuntimeStubs::GetStringFromCache(unsigned long, unsigned int, unsigned long)+108)(ac2f8c031d558352edfdc1f1e48a80da)
#02 pc 0000000000e88be8 /system/lib64/module/arkcompiler/stub.an(RTStub_CallRuntime+40)
#03 pc 0000000000495c2c /system/lib64/module/arkcompiler/stub.an(BCStub_HandleLdaStrId16StwCopy+56)
#04 at anonymous entry (entry/src/main/ets/pages/tests/CppCrash.ets:105:17)
#05 pc 0000000000430e34 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::InterpreterAssembly::Execute(panda::ecmascript::EcmaRuntimeCallInfo*)+744)(ac2f8c031d558352edfdc1f1e48a80da)
#06 pc 0000000000430070 /system/lib64/platformsdk/libark_jsruntime.so(panda::FunctionRef::CallForNapi(panda::ecmascript::EcmaVM const*, panda::JSValueRef*, panda::JSValueRef* const*, int)+512)(ac2f8c031d558352edfdc1f1e48a80da)
#07 pc 000000000007d170 /system/lib64/platformsdk/libace_napi.z.so(napi_call_function+208)(2cab84cf077802c8dfd884592bd4324c)
#08 pc 000000000000e8f0 /data/storage/el1/bundle/libs/arm64/libentry.so(75af9681c85ad20a8b6b2c7088a4428784459547)
#09 pc 0000000000068180 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+288)(2cab84cf077802c8dfd884592bd4324c)
...
Registers:
x0:0000000000000000 x1:6b6b32c1793a854b x2:0000000000000016 x3:0000005b9bc842c2
x4:0000005c16cc458f x5:000000243ff33986 x6:6f5f657461657263 x7:6163207463656a62
x8:0000000000000000 x9:0000000000000000 x10:0000000000000000 x11:0000005bc0cc7a90
x12:207463656a626f5f x13:6b6361626c6c6163 x14:0000000000353f8a x15:0000000088e112c3
x16:0000005b9c6b60b8 x17:0000005b0c911efc x18:00000000000001d0 x19:0000005bbf9f3440
x20:0000005bbfa4c020 x21:000000243ff36030 x22:000000243ff33960 x23:0000005bbfa4c028
x24:0000005c16cc4579 x25:0000000000000000 x26:000000243ff33968 x27:00000000000026d0
x28:0000005bbf91b000 x29:0000007e3364c9c0
lr:0000005b9bd1aa68 sp:0000007e3364c830 pc:0000005b9bd1ac18
pstate:0000000080001000 esr:0000000092000007
```

**Fault analysis**

1. Identify the fault type.
  According to the analysis of the **Reason** field and the analysis process in case 1, this is a null pointer dereference issue.
2. Analyze the call stack.
  According to the call stack analysis, the top of the stack is **libark_jsruntime.so** and **stub.an**. It is suspected that the issue is caused by cross-thread access to the JavaScript object. For details, see [Common Multithreading Safety Issues](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ark-runtime-detection#section19357830121120).
3. Analyze the code.
  Use the redirection function of DevEco Studio to view the service code. Frame 04 is the callback function passed in **dfxNapi.create_object**, and frame 08 is the native layer using **napi_call_function** to call the JavaScript function. All of these are operations on the JavaScript object. By analyzing the code, it is found that the env is used across threads. By [enabling multi-thread check](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ark-runtime-detection#section7199344111510) to reproduce the problem, it can be confirmed that the problem is caused by cross-thread operations in the runtime context.
4. View more logs.
  Analyze the fault scenario based on the logs, which can be used to reproduce the problem.

Conclusion: The crash is caused by the null pointer dereference due to cross-thread access to the JavaScript object.

**Suggestions**

- Troubleshooting suggestions
  - If the top of the stack is a library that operates on JavaScript objects, such as libark_jsruntime.so or stub.an, the problem may be caused by cross-thread operations in the runtime context. In this case, enable multi-thread check to reproduce and locate the problem.
- Coding suggestions
  - Check whether it is necessary to store JavaScript objects on the native side and whether they will be used across threads. Avoid cross-thread access during runtime.

**Case 8: untrusted Stack**

**Fault construction**

Use the following code to construct a fault in the native project of DevEco Studio:

```
napi_value TriggerLinkRegisterCorruption(napi_env env, napi_callback_info info)
{
    char buff[16];
    int errLen = 64;
    for (int i = 0; i < errLen; i++) {
        buff[i] = 0x41;
    }
    
    return nullptr;
}
```

The following is an example of the fault log generated by the preceding code:

```
Reason:Signal:SIGSEGV(SEGV_MAPERR)@000000000000000000  probably caused by NULL pointer dereference
LastFatalMessage:Failed to unwind stack, try to get unreliable call stack from #03 by reparsing thread stack.
Fault thread info:
Tid:43116, Name:ppcrashanalysis
#00 pc 00000000000b67b8 /system/lib/ld-musl-aarch64.so.1(__stack_chk_fail+4)(5dd0bdf5d51c963c76026832aa3dc923)
#01 pc 0000000000019fd0 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerLinkRegisterCorruption(napi_env__*, napi_callback_info__*)+148)(ad2906eca13ac73d769c2624db5d4df3dc84efec)
#02 pc 000041414141413d Not mapped
#03 pc 00000000001c87f4 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::BaseHeap::OnAllocateEvent(panda::ecmascript::EcmaVM*, panda::ecmascript::TaggedObject*, unsigned long)+76)(6ef29d235261e68a70bf017016103242)
#04 pc 000000000024b128 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::ObjectFactory::NewResolvedIndexBindingRecord(panda::ecmascript::JSHandle<panda::ecmascript::SourceTextModule> const&, int)+952)(6ef29d235261e68a70bf017016103242)
#05 pc 000000000024b134 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::ObjectFactory::NewResolvedIndexBindingRecord(panda::ecmascript::JSHandle<panda::ecmascript::SourceTextModule> const&, int)+964)(6ef29d235261e68a70bf017016103242)
#06 pc 0000000000006608 /system/lib64/chipset-sdk-sp/libhitrace_meter.so((anonymous namespace)::AddHitraceMeterMarker((anonymous namespace)::TraceMarker&)+840)(3842f4e7841926eb2c408c7e5e70d456)
#07 pc 0000000000006724 /system/lib64/chipset-sdk-sp/libhitrace_meter.so((anonymous namespace)::AddHitraceMeterMarker((anonymous namespace)::TraceMarker&)+1124)(3842f4e7841926eb2c408c7e5e70d456)
#08 pc 00000000001bacc8 /system/lib64/platformsdk/libark_jsruntime.so(panda::JsiRuntimeCallInfo::GetData()+144)(6ef29d235261e68a70bf017016103242)
...
Registers:
x0:0000005ae7eb9100 x1:0000007f898814a0 x2:0000005ad709db70 x3:0001000000000000
x4:0000000000000003 x5:0000007f898814b0 x6:000000000000000d x7:00000000ffffffff
x8:0000000000000000 x9:4141414141414141 x10:0000000000010000 x11:00000021cff02000
x12:0000000000000008 x13:0000000000001b00 x14:00000000000001e9 x15:0000000000000018
x16:0000005afda098c0 x17:0000005a4d6ef7b4 x18:00000000000001d3 x19:0000005aec9dd000
x20:0000005ae7eb9100 x21:0000005afd9d9f3c x22:0000007f898814a0 x23:0000000000000000
x24:0000000000000136 x25:0000005ad70e6c20 x26:0000007f89881290 x27:0000005a4d858850
x28:0000000000000000 x29:0000007f898811e0
lr:0000005afd9d9fd4 sp:0000007f898811b0 pc:0000005a4d6ef7b8
pstate:0000000020001000 esr:0000000092000047
...
```

**Fault analysis**

1. Identify the fault type.
  The "Failed to unwind stack, try to get unreliable call stack from #03 by reparsing thread stack" message is displayed in **LastFatalMessage**. It can be determined that this is an untrusted stack issue, which is caused by the lr register on the stack being corrupted.
2. Analyze the call stack.
  Analyze the call stack. Only frames 00 and 01 are trusted, so let's start with these two frames. Frame 00 is cfi detection, which fails, and frame 01 is the service code. Decompile frame 01 using the **llvm-objdump.exe -C -S -l -d libentry.so | c++filt.exe > obj.asm** command. (Obtain the binary file with symbols from the **entry\build\default\intermediates\cmake\default\obj\arm64-v8a** directory.)
  ```
  0000000000019f3c <TriggerLinkRegisterCorruption(napi_env__*, napi_callback_info__*)>:
  ; TriggerLinkRegisterCorruption(napi_env__*, napi_callback_info__*)():
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:111
  ; {
     19f3c: d10103ff     	sub	sp, sp, #64
     19f40: a9037bfd     	stp	x29, x30, [sp, #48]
     19f44: 9100c3fd     	add	x29, sp, #48
     19f48: 90000188     	adrp	x8, 0x49000 <UseEnv(napi_env__*, napi_callback_info__*)>
     19f4c: f943b908     	ldr	x8, [x8, #1904]
     19f50: f9400108     	ldr	x8, [x8]
     19f54: f81f83a8     	stur	x8, [x29, #-8]
     19f58: f9000be0     	str	x0, [sp, #16]
     19f5c: f90007e1     	str	x1, [sp, #8]
     19f60: 52800808     	mov	w8, #64
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:113
  ;     int errLen = 64;
     19f64: b90007e8     	str	w8, [sp, #4]
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:114
  ;     for (int i = 0; i < errLen; i++) {
     19f68: b90003ff     	str	wzr, [sp]
     19f6c: 14000001     	b	0x19f70 <TriggerLinkRegisterCorruption(napi_env__*, napi_callback_info__*)+0x34>
     19f70: b94003e8     	ldr	w8, [sp]
     19f74: b94007e9     	ldr	w9, [sp, #4]
     19f78: 6b090108     	subs	w8, w8, w9
     19f7c: 1a9fb7e8     	cset	w8, ge
     19f80: 37000188     	tbnz	w8, #0, 0x19fb0 <TriggerLinkRegisterCorruption(napi_env__*, napi_callback_info__*)+0x74>
     19f84: 14000001     	b	0x19f88 <TriggerLinkRegisterCorruption(napi_env__*, napi_callback_info__*)+0x4c>
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:115
  ;         buff[i] = 0x41;
     19f88: b98003e9     	ldrsw	x9, [sp]
     19f8c: 910063e8     	add	x8, sp, #24
     19f90: 8b090109     	add	x9, x8, x9
     19f94: 52800828     	mov	w8, #65
     19f98: 39000128     	strb	w8, [x9]
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:116
  ;     }
     19f9c: 14000001     	b	0x19fa0 <TriggerLinkRegisterCorruption(napi_env__*, napi_callback_info__*)+0x64>
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:114
  ;     for (int i = 0; i < errLen; i++) {
     19fa0: b94003e8     	ldr	w8, [sp]
     19fa4: 11000508     	add	w8, w8, #1
     19fa8: b90003e8     	str	w8, [sp]
     19fac: 17fffff1     	b	0x19f70 <TriggerLinkRegisterCorruption(napi_env__*, napi_callback_info__*)+0x34>
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:118
  ;     return nullptr;
     19fb0: f85f83a9     	ldur	x9, [x29, #-8]
     19fb4: 90000188     	adrp	x8, 0x49000 <UseEnv(napi_env__*, napi_callback_info__*)+0x6c>
     19fb8: f943b908     	ldr	x8, [x8, #1904]
     19fbc: f9400108     	ldr	x8, [x8]
     19fc0: eb090108     	subs	x8, x8, x9
     19fc4: 1a9f17e8     	cset	w8, eq
     19fc8: 37000068     	tbnz	w8, #0, 0x19fd4 <TriggerLinkRegisterCorruption(napi_env__*, napi_callback_info__*)+0x98>
     19fcc: 14000001     	b	0x19fd0 <TriggerLinkRegisterCorruption(napi_env__*, napi_callback_info__*)+0x94>
     19fd0: 9400b328     	bl	0x46c70 <__stack_chk_fail@plt>
     19fd4: aa1f03e0     	mov	x0, xzr
  ; D:/workspace/DevEcoStudioProjects/BestPracticeSnippets/CppCrashAnalysis/entry/src/main/cpp/sigsegv/sigsegv.cpp:118
  ;     return nullptr;
     19fd8: a9437bfd     	ldp	x29, x30, [sp, #48]
     19fdc: 910103ff     	add	sp, sp, #64
     19fe0: d65f03c0     	ret
  ```
  According to the assembly code, 19fd0 is used to redirect to the cfi check, and the function ends and returns immediately after the cfi check. The top of the crash stack indicates that the cfi check fails. In this case, the backward cfi check fails, that is, the return address is invalid. This confirms that the lr register on the stack is corrupted.
3. Analyze the code.
  Use the llvm-addr2line tool to parse the 0000000000019fd0 offset address by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). (In this example, you can also use the direct redirection function of DevEco Studio fault logs.) The result points to the line where the **return** function is located, which also indicates that the backward cfi check is being performed, as analyzed in step 2.
  Continue to analyze the function implementation. **char buff[16]** allocates 16-byte stack memory, but **memset** modifies 64 KB of memory. The stack memory layout grows downwards. Therefore, the memory address of the buffer is smaller than the address of the register pushed to the stack when the function is called. When an out-of-bounds write operation is performed, the memory on the stack is modified, causing the fault.

Conclusion: Improper cache operations cause the stack to be corrupted, affecting the lr register and resulting in the fault. Based on the assembly code in step 2, the memory layout when the fault occurs is as follows.

| Memory Address | Stored Content |
| --- | --- |
| sp + #48 | x29,x30 |
| sp + #24 | Buffer **buff** |
| sp + #16 | Parameter 1 of the function |
| sp + #8 | Parameter 2 of the function |
| sp | Top of the stack |

According to the memory layout diagram, when the buffer and the subsequent 64 bytes are operated, the content of the x29 and x30 registers cached on the stack is overwritten. As a result, the function stack is corrupted.

**Suggestions**

- Troubleshooting suggestions
  - Stack frames 02 and later are untrusted. Exercise caution.
  - If the stack is untrusted, check whether the faulty function has any overflow operations on the stack cache.
- Coding suggestions
  - Boundary determination is required for memory access such as array access. Out-of-bounds access is prohibited.

#### Common Error-Prone Code Prevention Suggestions

- Perform validity check on all external data. Typical scenarios are as follows:
  - Used as an array index: If untrusted data is used as an array index, the array's upper bound may be exceeded, causing invalid memory access.
  - Used as a memory offset address: Using untrusted data as the pointer offset for memory access may result in invalid memory access and cause further damages, for example, arbitrary address read and write.
  - Used as a memory allocation size parameter: Zero-byte allocation may cause invalid memory access; an unrestricted memory allocation size leads to excessive resource consumption.
  - Used as a loop condition: If untrusted data is used as a loop condition, problems such as buffer overflow, out-of-bounds read and write, and infinite loop may occur.
  - Used as a memory copy length: Buffer overflows may occur.
- Use references instead of pointers when function parameters need to be passed as single objects.
- References are safer than pointers because they are definitely not null and do not point to other targets, rendering null pointer check unnecessary.
- If the object referenced by a parameter is not modified within a function, declare the parameter as a const reference.
- After a movement operation, do not read the value of the moved object.
- Ensure that objects have been initialized before being used.
- Verify the requested memory size before requesting memory.
- When the requested memory size is an external input, it must be verified to prevent the request for zero-length memory or excessive and illegal memory requests.
- Do not separately pass a pointer with an array parameter.
- When the function parameter type is array (not array reference) or pointer, the array that is being passed into a function is degraded to a pointer. As a result, the array length information is lost, causing potential out-of-bounds read/write issues.
- Do not return the address of a local variable outside of its scope.
- If an object is referenced outside of its lifecycle, the behavior is undefined.
- When a lambda escapes the current scope, do not capture local variables by reference.
- If a lambda is not limited to local use (for example, when it is transferred to the outside of a function or to another thread), do not capture local variables by reference. Capturing by reference in a lambda means to store a reference to a local object. If the lifecycle of the lambda is longer than that of local variables, memory may be insecure.
- Assign a new value to variables pointing to resource handles or descriptors immediately after free.
- Variables pointing to resource handles or descriptors include pointers, file descriptors, socket descriptors, and other variables pointing to resources.
- Select the value type, smart pointer, raw pointer, or reference appropriately.
- The type system is an important feature provided by C++. It should be used to express intent and manage resources more clearly and conveniently.

#### SEGV_ACCERR: Inaccessible Memory Address

#### Root Cause

SIGSEGV is a signal received when a process in the system accesses invalid memory. Based on the **si_code** field in the **C++ siginfo_t** struct, there are two types:

1. SEGV_MAPERR: The address is not mapped, that is, the virtual address is not within any virtual memory area (VMA) (such as a null pointer or a wild pointer).
2. SEGV_ACCERR: The address has been mapped, but the current operation violates the access permission of the memory area.

Core mechanism of SEGV_ACCERR:

When performing address translation, the memory management unit (MMU) of the CPU checks the permission bits (such as R/W, U/S, and XD/NX) in the page table entry (PTE). When a program attempts to perform any of the following operations, the MMU triggers a page fault. After capturing the page fault, the operating system sends SIGSEGV to the process and sets **si_code** to **SEGV_ACCERR**.

Key difference: SEGV_ACCERR indicates that the address exists but the permission is insufficient. This is usually not directly caused by a null pointer, but by deeper logical errors such as type conversion errors, writes to the constant area, code snippet corruption, or triggering of security mechanisms.

#### Problem Analysis

The possible causes are as follows:

1. Writing to read-only memory: For example, modifying the text segment, rodata segment, string literals, or regions specified as PROT_READ during mmap.
2. Executing non-executable memory: Modern operating systems typically enable No-eXecute (NX) or Data Execution Prevention (DEP). This error is triggered if the program jumps to a non-executable area such as the stack, heap, or data segment to execute instructions.
3. Accessing memory protected by the kernel: For example, continuing to access memory after mprotect has set the page permission to PROT_NONE.
4. Writing to read-only mappings: For example, when the mmap operation is performed for a file, MAP_PRIVATE is used, but the mapping content is modified. (Attempting to write to a read-only page before copy-on-write is triggered. Although copy-on-write usually handles this, if the page itself is mapped as read-only and does not have the write permission, the first write will also trigger protection.)
5. Memory corruption: Program execution exceptions caused by errors such as memory read/write out-of-bounds usually result in random crash call stacks. When a process crashes, it is not the first site of the problem. In this case, you can use detection tools such as HWASan for analysis. For details about the analysis method, see Detecting Address Sanitizer.

The analysis process is as follows:

1. **Identify the type:** First, check whether the crash signal is **SIGSEGV** and whether **si_code** is **SEGV_ACCERR**. This directly indicates the nature of the problem. Focus on the fault address (**fault addr**) and the code location (**backtrace**) that causes the crash. This is the physical starting point for locating the problem.
2. **Analyze the call stack:** Locate the call stack of the abnormal memory access, and then go to the service code stack frame based on the stack frame crash file name to view the crashed function.
3. **Analyze the code:** Use the llvm-addr2line tool to locate the specific service code line based on the call stack file and address offset. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the possible logic issues based on the code context. Perform reverse analysis from the crash point to determine the source of the data, whether mmap mapping is involved, whether the corresponding file is concurrently modified, and whether system logs are available if the issue is related to hardware.
4. **View more logs:** Reproduce more fault scene information based on other information in the crash log file and HiLog logs, and locate the fault.

#### Keywords

Check whether the CppCrash fault log contains the following keywords:

- SEGV_ACCERR

#### Case Analysis

**Case 1: crash triggered by modifying a string**

**Symptom**

After the service code is triggered to modify the character string, the app exits and a crash file is generated.

**Fault analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1:
  ```
  Device info:HUAWEI Mate 70 Pro
  Build info:PLR 6.1.0.125(SP29log)cust preload version format error
  DeviceDebuggable:Yes
  Fingerprint:fe6457dbb0d76ebeeb3acbc90ff0b14d65ae5afd7cba2f4aa9c76a2769b49628
  Module name:com.samples.cppcrashanalysis
  ReleaseType:debug
  CpuAbi:arm64-v8a
  Version:1.0.0
  VersionCode:1000000
  IsSystemApp:No
  PreInstalled:No
  Foreground:Yes
  Page switch history:
    14:27:08.858 /ets/pages/Index:SegvAccerr
    14:27:07.136 /ets/pages/Index:SigSegv
    14:27:04.111 :enters foreground
  Timestamp:2026-06-09 14:27:10.674
  Pid:8180
  Uid:20020200
  Process name:com.samples.cppcrashanalysis
  Process life time:8s
  Process Memory(kB): 189358(Rss)
  Device Memory(kB): Total 15833180, Free 2103052, Available 8339456
  Reason:Signal:SIGSEGV(SEGV_ACCERR)@0x0000005a34709a6a 
  Fault thread info:
  Tid:8180, Name:ppcrashanalysis
  #00 pc 0000000000012c34 /data/storage/el1/bundle/libs/arm64/libentry.so(AccessString(napi_env__*, napi_callback_info__*)+56)(bd43f4c571612e25c0819eb45ff336341094211d)
  #01 pc 0000000000060430 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(b4e45f188949f6fb66e496b653c33e6c)
  #02 pc 0000000000e179f4 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #03 pc 0000000000582bf0 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+396)
  #04 at callback entry (entry/src/main/ets/pages/sigsegv/segv_accerr.ets:21:21)
  #05 at anonymous entry (entry/src/main/ets/component/EntryList.ets:58:24)
  #06 pc 00000000001c0098 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::InterpreterAssembly::Execute(panda::ecmascript::EcmaRuntimeCallInfo*)+268)(bcdaa6dbb0e0ac023c972db186c60b63)
  #07 pc 00000000002b3b2c /system/lib64/platformsdk/libark_jsruntime.so(panda::FunctionRef::Call(panda::ecmascript::EcmaVM const*, panda::Local<panda::JSValueRef>, panda::Local<panda::JSValueRef> const*, int)+412)(bcdaa6dbb0e0ac023c972db186c60b63)
  #08 pc 0000000000985668 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsiFunction::Call(OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>, int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*) const+276)(d0768bdee195ff44343b1c7006b2f0dc)
  #09 pc 00000000009ac394 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsFunctionBase::ExecuteJS(int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*)+416)(d0768bdee195ff44343b1c7006b2f0dc)
  #10 pc 000000000112eb6c /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsClickFunction::Execute(OHOS::Ace::GestureEvent&)+3392)(d0768bdee195ff44343b1c7006b2f0dc)
  Registers:
  x0:0000005a1fb9f900 x1:0000007e7cdb9630 x2:0000005a107a0340 x3:00000000000001cd
  x4:000000178ffc1b50 x5:0000007e7cdb9640 x6:000000000000000d x7:00000000000001bc
  x8:0000000000000048 x9:0000005a34709a6a x10:0000000000010000 x11:00000020bfd8ef88
  x12:0000000000001b00 x13:00000000000001e3 x14:000000000000000a x15:00000000ffffffff
  x16:0000005a107e32a8 x17:0000005a08b61ab0 x18:0000000000000001 x19:0000005a1fbf0000
  x20:0000005a1fb9f900 x21:0000005a34712bfc x22:0000007e7cdb9630 x23:0000000000000000
  x24:0000000000000136 x25:0000005a107e5e78 x26:0000007e7cdb9420 x27:0000005a0100ee00
  x28:0000000000000000 x29:0000007e7cdb9370
  lr:0000005a107a0434 sp:0000007e7cdb9340 pc:0000005a34712c34
  pstate:0000000080001000 esr:000000009200004f
  ```
  Description 1: In the **Reason** field of the preceding fault log, the crash type is **Signal:SIGSEGV(SEGV_ACCERR)@0x0000005a34709a6a**. The following is the address where an access error occurs.
2. Analyze the crash stack.
  Evidence 2:
  ```
  Fault thread info:
  Tid:8180, Name:ppcrashanalysis
  #00 pc 0000000000012c34 /data/storage/el1/bundle/libs/arm64/libentry.so(AccessString(napi_env__*, napi_callback_info__*)+56)(bd43f4c571612e25c0819eb45ff336341094211d)  --> Service stack frame, where the access error occurs.
  #01 pc 0000000000060430 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(b4e45f188949f6fb66e496b653c33e6c)
  #02 pc 0000000000e179f4 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #03 pc 0000000000582bf0 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+396)
  ...
  ```
  Description 2: Generally, the standard library and system .so library are considered stable. Therefore, the service call stack in the crash stack frame is analyzed first.
3. Find the context.
  Use the llvm-addr2line tool to locate the line number. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  Generally, the usage is **llvm-addr2line -Cfie libentry.so 0000005a34709a6a**, which can locate the code line number. The **so** field indicates the version with a symbol.
  Evidence 3:
  Skip the call stack of the C library from top to bottom and find the call stack where the memory access error occurs, which corresponds to the call stack at layer **#00**.
  ```
  napi_value AccessString(napi_env env, napi_callback_info info)
  {
      char *p = "hello";
      p[0] = 'H';  // -> access error
      
      // Return null if no error is triggered
      napi_value result;
      napi_get_null(env, &result);
      return result;
  }
  ```
  Description 3: You can directly locate the accessed variable and check whether the address of the variable is valid.

**Conclusion and summary**

In this case, a literal stored in the **.rodata** segment is modified. The PC points to the **p[0] = 'H'** instruction. The target address **p** is located in the **.rodata** segment, and the permission is **r--p**.

String literals are stored in the read-only data segment. Any write operation will be intercepted by the MMU, triggering SEGV_ACCERR crashes.

**Handling suggestions**

Use the character array **char p[] = "hello"** to allocate memory on the stack.

```
napi_value AccessStringFixed(napi_env env, napi_callback_info info)
{
    char p[] = "hello";
    p[0] = 'H';
    
    napi_value result;
    napi_get_null(env, &result);
    return result;
}
```

**Case 2: crash triggered by writing to read-only memory.**

**Symptom**

After the service code is triggered to write to the read-only memory, the app exits and a crash file is generated.

**Fault analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1:
  ```
  Device info:HUAWEI Mate 70 Pro
  Build info:PLR 6.1.0.125(SP29log)cust preload version format error
  DeviceDebuggable:Yes
  Fingerprint:c69db87c880b42898027fe6f0425971d0c719e7727060b31fbcaaa7b8382eb77
  Module name:com.samples.cppcrashanalysis
  ReleaseType:debug
  CpuAbi:arm64-v8a
  Version:1.0.0
  VersionCode:1000000
  IsSystemApp:No
  PreInstalled:No
  Foreground:Yes
  Page switch history:
    14:37:59.506 /ets/pages/Index:SegvAccerr
    14:37:58.275 /ets/pages/Index:SigSegv
    14:37:54.014 :enters foreground
  Timestamp:2026-06-09 14:38:00.110
  Pid:16461
  Uid:20020200
  Process name:com.samples.cppcrashanalysis
  Process life time:8s
  Process Memory(kB): 186646(Rss)
  Device Memory(kB): Total 15833180, Free 2069204, Available 8473600
  Reason:Signal:SIGSEGV(SEGV_ACCERR)@0x0000005a027f8000 
  Fault thread info:
  Tid:16461, Name:ppcrashanalysis
  #00 pc 0000000000012fd8 /data/storage/el1/bundle/libs/arm64/libentry.so(WriteReadableMem(napi_env__*, napi_callback_info__*)+164)(84331389b629ef559552827ec6e4be2ede74e6b7)
  #01 pc 0000000000060430 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(b4e45f188949f6fb66e496b653c33e6c)
  #02 pc 0000000000e179f4 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #03 pc 0000000000582bf0 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+396)
  #04 at callback entry (entry/src/main/ets/pages/sigsegv/segv_accerr.ets:26:21)
  #05 at anonymous entry (entry/src/main/ets/component/EntryList.ets:58:24)
  #06 pc 00000000001c0098 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::InterpreterAssembly::Execute(panda::ecmascript::EcmaRuntimeCallInfo*)+268)(bcdaa6dbb0e0ac023c972db186c60b63)
  #07 pc 00000000002b3b2c /system/lib64/platformsdk/libark_jsruntime.so(panda::FunctionRef::Call(panda::ecmascript::EcmaVM const*, panda::Local<panda::JSValueRef>, panda::Local<panda::JSValueRef> const*, int)+412)(bcdaa6dbb0e0ac023c972db186c60b63)
  #08 pc 0000000000985668 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsiFunction::Call(OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>, int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*) const+276)(d0768bdee195ff44343b1c7006b2f0dc)
  #09 pc 00000000009ac394 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsFunctionBase::ExecuteJS(int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*)+416)(d0768bdee195ff44343b1c7006b2f0dc)
  #10 pc 000000000112eb6c /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsClickFunction::Execute(OHOS::Ace::GestureEvent&)+3392)(d0768bdee195ff44343b1c7006b2f0dc)
  Registers:
  x0:0000005a027f8000 x1:0000000000001000 x2:0000000000000001 x3:0000000000000022
  x4:ffffffffffffffff x5:0000000000000000 x6:0000000000008080 x7:7f7f7f7f7f7f7f7f
  x8:000000000000002a x9:0000005a027f8000 x10:6b6b000000000000 x11:0000000006ea2385
  x12:0000000000000000 x13:aaaaaaaa00000000 x14:000000003b9ac9ff x15:0000000000000000
  x16:0000005a344e57a8 x17:0000005a00e8c6ac x18:0000000000000001 x19:0000005a1fbf0000
  x20:0000005a1fb9f900 x21:0000005a344d2f34 x22:0000007e7cdb9630 x23:0000000000000000
  x24:0000000000000136 x25:0000005a107e5e78 x26:0000007e7cdb9420 x27:0000005a0100ee00
  x28:0000000000000000 x29:0000007e7cdb9370
  lr:0000005a344d2f94 sp:0000007e7cdb9330 pc:0000005a344d2fd8
  pstate:0000000000001000 esr:0000000092000047
  ```
  Description 1: In the **Reason** field of the preceding fault log, the crash type is **Signal:SIGSEGV(SEGV_ACCERR)@0x0000005a027f8000**. The following is the address where an access error occurs.
2. Analyze the crash stack.
  Evidence 2:
  ```
  Fault thread info:
  Tid:16461, Name:ppcrashanalysis
  #00 pc 0000000000012fd8 /data/storage/el1/bundle/libs/arm64/libentry.so(WriteReadableMem(napi_env__*, napi_callback_info__*)+164)(84331389b629ef559552827ec6e4be2ede74e6b7)  --> Service stack frame, where the access error occurs.
  #01 pc 0000000000060430 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(b4e45f188949f6fb66e496b653c33e6c)
  #02 pc 0000000000e179f4 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #03 pc 0000000000582bf0 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+396)
  ...
  ```
  Description 2: Generally, the standard library and system .so library are considered stable. Therefore, the service call stack in the crash stack frame is analyzed first.
3. Find the context.
  Use the llvm-addr2line tool to locate the line number by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Generally, the command is **llvm-addr2line -Cfie libentry.so 0000005a027f8000**, where .so is the signed version.
  Evidence 3: Skip the call stack of the C library from top to bottom and find the call stack where the memory access error occurs, which corresponds to the call stack at layer **#00**.
  ```
  napi_value WriteReadableMem(napi_env env, napi_callback_info info)
  {
      OH_LOG_Print(LOG_APP, LOG_INFO, LOG_DOMAIN, "TestTag", "Get stacks");
      const uint32_t mapLen = 4096;
      void* ptr = mmap(nullptr, mapLen, PROT_READ, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
      if (ptr == MAP_FAILED) {
          napi_throw_error(env, nullptr, "Failed to allocate memory");
          return nullptr;
      }
      
      int* invalidPtr = static_cast<int*>(ptr);
      *invalidPtr = 42;    // 42 : value invalid access
      
      munmap(ptr, mapLen);
      
      napi_value result;
      napi_get_null(env, &result);
      return result;
  }
  ```
  Description 3: You can directly locate the accessed variable and check whether the address of the variable is valid.
4. Check whether the memory segment of the access address is readable when it is created. The memory address segment underlying is created using the **mmap** function. Check whether the passed parameter is **PROT_READ** when the **mmap** function is called.

**Conclusion and summary**

In this case, an unreadable memory address segment is created using the **mmap()** function, and then the address segment is modified, triggering a SIGSEGV SEGV_ACCERR crash.

**Handling suggestions**

1. Encapsulate the mmap call to ensure that the permission parameters strictly match the actual operations.
2. Before performing a write operation on the mapping, ensure that PROT_WRITE has been set.

For example:

```
napi_value WriteReadableMemFixed(napi_env env, napi_callback_info info)
{
    OH_LOG_Print(LOG_APP, LOG_INFO, LOG_DOMAIN, "TestTag", "Get stacks");
    const uint32_t mapLen = 4096;
    // Ensure that PROT_WRITE is configured.
    void* ptr = mmap(nullptr, mapLen, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (ptr == MAP_FAILED) {
        napi_throw_error(env, nullptr, "Failed to allocate memory");
        return nullptr;
    }
    
    int* invalidPtr = static_cast<int*>(ptr);
    *invalidPtr = 42;    // 42 : value invalid access
    
    munmap(ptr, mapLen);
    
    napi_value result;
    napi_get_null(env, &result);
    return result;
}
```

**Case 3: crash triggered by executing non-executable memory**

**Symptom**

On the ARM64 platform, a compute-intensive program needs to dynamically generate a dedicated function to quickly calculate the sum of two integers, avoiding repeated function call overhead. The program constructs ARM64 machine code on the heap to implement this scenario. However, after the service code is called, the app exits and a crash file is generated.

**Fault analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1:
  ```
  Device info:HUAWEI Mate 70 Pro
  Build info:PLR 6.1.0.125(SP29log)cust preload version format error
  DeviceDebuggable:Yes
  Fingerprint:4bd23c6cf850e9e9888d76933c08f7486717b9d48416b0f0651f3bf2d0a336df
  Module name:com.samples.cppcrashanalysis
  ReleaseType:debug
  CpuAbi:arm64-v8a
  Version:1.0.0
  VersionCode:1000000
  IsSystemApp:No
  PreInstalled:No
  Foreground:Yes
  Page switch history:
    14:58:18.808 /ets/pages/Index:SegvAccerr
    14:58:17.798 /ets/pages/Index:SigSegv
    14:58:16.233 :enters foreground
    14:57:06.809 :leaves foreground
    14:56:37.014 :enters foreground
  Timestamp:2026-06-09 14:58:19.081
  Pid:28938
  Uid:20020200
  Process name:com.samples.cppcrashanalysis
  Process life time:104s
  Process Memory(kB): 195088(Rss)
  Device Memory(kB): Total 15833180, Free 2234976, Available 8511488
  Reason:Signal:SIGSEGV(SEGV_ACCERR)@0x0000005a21d9a000 
  Fault thread info:
  Tid:28938, Name:ppcrashanalysis
  #00 pc 0000000002900000 [anon:native_heap:jemalloc]
  #01 pc 00000000000132ec /data/storage/el1/bundle/libs/arm64/libentry.so(RunWithJIT(napi_env__*, napi_callback_info__*)+96)(d10b3e3abc53f4af305eb776f0172e7876cc4aab)
  #02 pc 0000000000060430 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(b4e45f188949f6fb66e496b653c33e6c)
  #03 pc 0000000000e179f4 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #04 pc 0000000000582bf0 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+396)
  #05 at callback entry (entry/src/main/ets/pages/sigsegv/segv_accerr.ets:32:21)
  #06 at anonymous entry (entry/src/main/ets/component/EntryList.ets:58:24)
  #07 pc 00000000001c0098 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::InterpreterAssembly::Execute(panda::ecmascript::EcmaRuntimeCallInfo*)+268)(bcdaa6dbb0e0ac023c972db186c60b63)
  #08 pc 00000000002b3b2c /system/lib64/platformsdk/libark_jsruntime.so(panda::FunctionRef::Call(panda::ecmascript::EcmaVM const*, panda::Local<panda::JSValueRef>, panda::Local<panda::JSValueRef> const*, int)+412)(bcdaa6dbb0e0ac023c972db186c60b63)
  #09 pc 0000000000985668 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsiFunction::Call(OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>, int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*) const+276)(d0768bdee195ff44343b1c7006b2f0dc)
  #10 pc 00000000009ac394 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsFunctionBase::ExecuteJS(int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*)+416)(d0768bdee195ff44343b1c7006b2f0dc)
  Registers:
  x0:0000000000000003 x1:0000000000000004 x2:0000005a107a0340 x3:00000000000001cd
  x4:000000178ffc1b50 x5:0000007e7cdb9640 x6:000000000000000d x7:00000000000001bc
  x8:0000005a21d9a000 x9:0000005a21d9a000 x10:0000005a21d9a000 x11:0000000000000020
  x12:0000000000001b00 x13:00000000000001e3 x14:000000000000000a x15:0000000000000000
  x16:0000005a300e5b10 x17:0000005a00e8c400 x18:0000000000000001 x19:0000005a1fbf0000
  x20:0000005a1fb9f900 x21:0000005a300d328c x22:0000007e7cdb9630 x23:0000000000000000
  x24:0000000000000136 x25:0000005a107e5e78 x26:0000007e7cdb9420 x27:0000005a0100ee00
  x28:0000000000000000 x29:0000007e7cdb9370
  lr:0000005a300d32f0 sp:0000007e7cdb9320 pc:0000005a21d9a000
  pstate:0000000060001800 esr:000000008200000f
  ```
  Description 1: In the **Reason** field of the preceding fault log, the crash type is **SIGSEGV(SEGV_ACCERR)@0x0000005a21d9a000**. The following is the address where an access error occurs.
2. Analyze the crash stack.
  Evidence 2:
  ```
  Fault thread info:
  Tid:28938, Name:ppcrashanalysis
  #00 pc 0000000002900000 [anon:native_heap:jemalloc]    --> PC execution runs on the heap.
  #01 pc 00000000000132ec /data/storage/el1/bundle/libs/arm64/libentry.so(RunWithJIT(napi_env__*, napi_callback_info__*)+96)(d10b3e3abc53f4af305eb776f0172e7876cc4aab)   --> Service stack frame, where the access error occurs.
  #02 pc 0000000000060430 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(b4e45f188949f6fb66e496b653c33e6c)
  #03 pc 0000000000e179f4 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #04 pc 0000000000582bf0 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+396)
  ...
  ```
  Description 2: Generally, the standard library and system .so library are considered stable. Therefore, the service call stack in the crash stack frame is analyzed first.
3. Find the context.
  Use the llvm-addr2line tool to locate the line number by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Generally, the command is **llvm-addr2line -Cfie libentry.so 0x0000005a21d9a000**, where .so is the signed version.
  Evidence 3: Skip the call stack of the C library from top to bottom and find the call stack where the memory access error occurs, which corresponds to the call stack at layer **#01**.
  ```
  using JitFunc = int (*)(int, int);
  
  napi_value RunWithJIT(napi_env env, napi_callback_info info)
  {
      unsigned char code[] = {
          0x00, 0x00, 0x01, 0x0b,
          0xc0, 0x03, 0x5f, 0xd6
      };
      const uint32_t mapLen = 4096;
      void *mem = malloc(mapLen);
      if (memcpy_s(mem, mapLen, code, sizeof(code)) != EOK) {
          return nullptr;
      }
      
      JitFunc add = (JitFunc)mem;
      int res = add(3, 4);   // -> Error occurred at location /no_think
      free(mem);
      
      napi_value result;
      napi_get_null(env, &result);
      return result;
  }
  ```
  Description 3: You can directly locate the accessed function and check whether the address of the function is valid.
4. Check whether the accessed function address can be executed and whether the function is valid and accessible.

**Conclusion and summary**

In this case, the program intends to implement minimal JIT compilation, but **malloc()** is incorrectly used to allocate the code buffer. On the ARM64 platform, the heap memory has read and write permissions but does not have execute permissions. Directly jumping to execute the code triggers an access permission error.

**Handling suggestions**

Use **mmap** to allocate memory and explicitly specify the execute permission. In addition, it is recommended that you call **mprotect(mem, 4096, PROT_READ | PROT_EXEC)** to remove the write permission after writing the code, in order to comply with the security principle that "write and execute cannot be performed at the same time."

```
void* mem = mmap(NULL, 4096, PROT_READ| PROT_WRITE | PROT_EXEC, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
```

However, HarmonyOS app development does not support setting the execute permission through **mmap**. Therefore, the preceding code implementation method is not recommended.

**Case 4: crash triggered by accessing the mprotect-protected page**

**Symptom**

After the service code is triggered to access the memory page protected by mprotect, the app exits and a crash file is generated.

**Fault analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1:
  ```
  Device info:HUAWEI Mate 70 Pro
  Build info:PLR 6.1.0.125(SP29log)cust preload version format error
  DeviceDebuggable:Yes
  Fingerprint:3c0431508e8a7fb278ec34337ff95cc7eba953879c0a9573cf2b117e063a7890
  Module name:com.samples.cppcrashanalysis
  ReleaseType:debug
  CpuAbi:arm64-v8a
  Version:1.0.0
  VersionCode:1000000
  IsSystemApp:No
  PreInstalled:No
  Foreground:Yes
  Page switch history:
    15:03:29.663 /ets/pages/Index:SegvAccerr
    15:03:28.545 /ets/pages/Index:SigSegv
    15:03:21.204 :enters foreground
  Timestamp:2026-06-09 15:03:30.225
  Pid:35302
  Uid:20020200
  Process name:com.samples.cppcrashanalysis
  Process life time:11s
  Process Memory(kB): 201474(Rss)
  Device Memory(kB): Total 15833180, Free 2205876, Available 8495104
  Reason:Signal:SIGSEGV(SEGV_ACCERR)@0x0000005a027f8000 
  Fault thread info:
  Tid:35302, Name:ppcrashanalysis
  #00 pc 00000000000134bc /data/storage/el1/bundle/libs/arm64/libentry.so(AccessProtectedPage(napi_env__*, napi_callback_info__*)+96)(9428eb29b7186a058870d949e1dc991ef96f4d75)
  #01 pc 0000000000060430 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(b4e45f188949f6fb66e496b653c33e6c)
  #02 pc 0000000000e179f4 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #03 pc 0000000000582bf0 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+396)
  #04 at callback entry (entry/src/main/ets/pages/sigsegv/segv_accerr.ets:38:21)
  #05 at anonymous entry (entry/src/main/ets/component/EntryList.ets:58:24)
  #06 pc 00000000001c0098 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::InterpreterAssembly::Execute(panda::ecmascript::EcmaRuntimeCallInfo*)+268)(bcdaa6dbb0e0ac023c972db186c60b63)
  #07 pc 00000000002b3b2c /system/lib64/platformsdk/libark_jsruntime.so(panda::FunctionRef::Call(panda::ecmascript::EcmaVM const*, panda::Local<panda::JSValueRef>, panda::Local<panda::JSValueRef> const*, int)+412)(bcdaa6dbb0e0ac023c972db186c60b63)
  #08 pc 0000000000985668 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsiFunction::Call(OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>, int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*) const+276)(d0768bdee195ff44343b1c7006b2f0dc)
  #09 pc 00000000009ac394 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsFunctionBase::ExecuteJS(int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*)+416)(d0768bdee195ff44343b1c7006b2f0dc)
  #10 pc 000000000112eb6c /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsClickFunction::Execute(OHOS::Ace::GestureEvent&)+3392)(d0768bdee195ff44343b1c7006b2f0dc)
  Registers:
  x0:0000000000000000 x1:0000000000001000 x2:0000000000000000 x3:0000000000000000
  x4:ffffffffffffffff x5:0000000000000000 x6:000000000000000d x7:00000000000001bc
  x8:0000000000000001 x9:0000005a027f8000 x10:0000005a012fa000 x11:fffffffffffff000
  x12:0000000000001b00 x13:00000000000001e3 x14:000000000000000a x15:00000000ffffffff
  x16:0000005a34425d30 x17:0000005a00fa1f50 x18:0000000000000001 x19:0000005a1fbf0000
  x20:0000005a1fb9f900 x21:0000005a3441345c x22:0000007e7cdb9630 x23:0000000000000000
  x24:0000000000000136 x25:0000005a107e5e78 x26:0000007e7cdb9420 x27:0000005a0100ee00
  x28:0000000000000000 x29:0000007e7cdb9370
  lr:0000005a344134b4 sp:0000007e7cdb9330 pc:0000005a344134bc
  pstate:0000000000001000 esr:0000000092000047
  ```
  Description 1: In the **Reason** field of the preceding fault log, the crash type is **Signal:SIGSEGV(SEGV_ACCERR)@0x0000005a027f8000**. The following is the address where an access error occurs.
2. Analyze the crash stack.
  Evidence 2:
  ```
  Fault thread info:
  Tid:35302, Name:ppcrashanalysis
  #00 pc 00000000000134bc /data/storage/el1/bundle/libs/arm64/libentry.so(AccessProtectedPage(napi_env__*, napi_callback_info__*)+96)(9428eb29b7186a058870d949e1dc991ef96f4d75)  --> Service stack frame, where the access error occurs.
  #01 pc 0000000000060430 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(b4e45f188949f6fb66e496b653c33e6c)
  #02 pc 0000000000e179f4 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #03 pc 0000000000582bf0 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+396)
  ...
  ```
  Description 2: Generally, the standard library and system .so library are considered stable. Therefore, the service call stack in the crash stack frame is analyzed first.
3. Find the context.
  Use the llvm-addr2line tool to locate the line number. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Generally, the command is **llvm-addr2line -Cfie libentry.so 0x0000005a027f8000**, which can locate the code line number. The **so** field indicates the version with a symbol.
  Evidence 3: Skip the call stack of the C library from top to bottom and find the call stack where the memory access error occurs, which corresponds to the call stack at layer **#00**.
  ```
  napi_value AccessProtectedPage(napi_env env, napi_callback_info info)
  {
      const uint32_t mapLen = 4096;
      char *p = (char *)mmap(nullptr, mapLen, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANON, -1, 0);
      mprotect(p, mapLen, PROT_NONE);
      *p = 1;
      
      napi_value result;
      napi_get_null(env, &result);
      return result;
  }
  ```
  Description 3: You can directly locate the accessed function and check whether the address of the function is valid.
4. Check whether the accessed function address can be executed and whether the function is valid and accessible.

**Conclusion and summary**

In this case, after the program uses mprotect to protect a specified memory segment from being read or written, the SEGV_ACCERR crash is triggered when the address range is explicitly read or written.

**Handling suggestions**

1. Properly use mprotect and adjust the service calling sequence.

2. Evaluate the permission flag protected by mprotect based on the service.

```
napi_value AccessProtectedPageFixed(napi_env env, napi_callback_info info)
{
    const uint32_t mapLen = 4096;
    char *p = (char *)mmap(nullptr, mapLen, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANON, -1, 0);
    mprotect(p, mapLen, PROT_WRITE);
    *p = 1;
    
    napi_value result;
    napi_get_null(env, &result);
    return result;
}
```

#### Common Error-Prone Code Prevention Suggestions

|  |  |
| --- | --- |
| Error Pattern | Preventive Measures |
| Modifying string literals | 1. Use **const char** to specify that the pointer is read-only. 2. Use **char[]** or **std::string** for writable strings. 3. Enable the compiler warning **-Wwrite-strings**. |
| Insufficient mmap permission | 1. Encapsulate the **mmap** call to ensure that the permission parameters strictly match the actual operations. 2. Before performing a write operation on the mapping, ensure that **PROT_WRITE** has been set. |
| Executing non-executable memory | 1. Never forcibly convert a data pointer to a function pointer and call it. 2. When code must be dynamically generated, use **mmap** and **PROT_EXEC** and adhere to the "no execution on write, no write on execution" principle. 3. Enable security build options such as **-fno-allow-store-data-races**. |
| Copy-on-write/Read-only mapping write | 1. When mapping a file using **mmap**, if you intend to modify the content, map it as **MAP_PRIVATE \| PROT_WRITE**. 2. When using **MAP_SHARED**, ensure that the file is writable. |
| Memory protected by mprotect | 1. When using a custom memory allocator, clearly document the page status. 2. Do not retain pointers after setting the page permission to **PROT_NONE**. 3. Use static analysis or runtime checks. |
| General coding suggestions | 1. Enable **-Wall -Wextra -Werror**. 2. Use HWASan for periodic checks. 3. Focus on forcible pointer conversion and memory permissions during code review. 4. When a module involves raw memory operations, use assertions to check boundaries and permissions (for example, check whether an address is within a writable segment). 5. For complex memory layouts, use mprotect to set guard pages to capture out-of-bounds access (and then handle the signal correctly). |
