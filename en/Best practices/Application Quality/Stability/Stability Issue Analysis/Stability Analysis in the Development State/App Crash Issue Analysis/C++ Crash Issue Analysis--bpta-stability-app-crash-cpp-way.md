---
title: "C++ Crash Issue Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-app-crash-cpp-way
fileName: bpta-stability-app-crash-cpp-way
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Analysis in the Development State > App Crash Issue Analysis"
updated: "2026-11-23 13:53:42"
---
# C++ Crash Issue Analysis

This document consists of three sections: [Obtaining Logs](#section7724104184817), [Analysis Procedure](#section33392833014), and [Common C++ Crash Faults and Causes](#section253684811495). It focuses on how to obtain C++ crash logs, view logs, and analyze issues. You can understand the principles and mechanisms for the system to detect C++ crash issues by referring to [Detecting App Crash Issues](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-runtime-crash-detection). You can also refer to [CppCrash Cases](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-scenario-stability-cppcrash) to analyze C++ crash issues based on actual cases.

#### Obtaining Logs

Process crash logs are a type of fault logs. You can obtain them in any of the following ways:

- Method 1: DevEco Studio
  DevEco Studio collects process crash logs from **/data/log/faultlog/faultlogger/** to FaultLog, where logs are displayed by process name, fault, and time. For details about how to obtain logs, see [DevEco Studio FaultLog User Guide](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-fault-log).

- Method 2: HiAppEvent APIs
  HiAppEvent provides APIs for subscribing to faults. For details, see [Introduction to HiAppEvent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-intro). Subscribe to crash events by referring to [Subscribing to Crash Events (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-crash-events-arkts) or [Subscribing to Crash Events (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-crash-events-ndk), and obtain the crash logs through the [external_log](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-crash-events#fields) field of the event.

- Method 3: hdc
  Enable the developer option and run the **hdc file recv /data/log/faultlog/faultlogger D:\** command to export fault logs to the local device. The fault log file name is in the format of **cppcrash-process name-process UID-millisecond-level timestamp.log**.

#### Analysis Procedure

#### Step 1: Determine a Crash Type Based on a Signal Value

This section describes only the crash types corresponding to common signal values. For details about other signals, see [Crash Signals](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cppcrash-guidelines#crash-signals).

```
Reason:Signal:SIGSEGV(SI_TKILL)@0x000027e0 from:10208:0
The field is described as follows:
Reason:Signal:signal value(tkill() function signal)@crash address from:PID of the signal:UID of the signal
```

Common crash signals:

- SIGSEGV, SIGILL, and SIGBUS: Analyze the crash based on the register. For details about the case analysis, see Case 3: Memory Access Crash.
- SIGABRT: The process is terminated. Check the code that calls abort in the call stack. For details about the case analysis, see Case 5: SIGABRT Crash.

#### Step 2: View Crash Logs

The **Signal** field in the C++ crash logs carries the address accessed when the process crashes. For example, if an invalid address is accessed, **SIGSEGV** is triggered; if a valid address is accessed but the address does not point to a code segment, **SIGILL** is triggered. In the preceding example, **000027e0** is being accessed when the process crashes.

#### Step 3: Check Register and Stack Address Ranges

```
Registers:  <- Fault registers.
r0:00000000 r1:ffc09854 r2:00000000 r3:00000008
r4:00000000 r5:fffff000 r6:0000000a r7:000000af
r8:ffc09919 r9:ffc09930 r10:00000000
fp:ffc098e8 ip:005b76e4 sp:ffbe8daa lr:005ade99 pc:f7bb0400
cpsr:20870010  <- Status register (The register of the ARM32 architecture is cpsr, and the registers of the AArch64 architecture are pstate and esr.)
...
Maps:
...
ffbe9000-ffc0a000 rw-p 00000000 [stack] <- Stack address range. sp is smaller than the low address ffbe9000 of the stack.
```

Check the address stored in the stack pointer (sp). If the address is out of the stack address range or close to the low address of the stack, stack overflow may occur. For most stack overflow issues, C++ crash logs also provide prompt information, which can be used as a reference. For details, see [Stack Overflow](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cppcrash-guidelines#stack-overflow).

#### Step 4: Locate the Line Number Based on the Crash Stack

1. In the DevEco Studio development and debugging environment, the call stack can directly jump to the corresponding line number.
  In application development, you can use DevEco Studio to locate the problematic code of the dynamic library in the C++ crash stack. Both native stack frames and JS stack frames are supported. For stack frames that cannot be resolved automatically, refer to Method 2.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/xgwKF9q5TJ-KDJRQXy9c9w/en-us_image_0000002823965475.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D84DAB077585ECF267496E4B5584DC131E6FAEEAA751FCD697DFE2767CB30E4)
2. Locate the line number using SDK llvm-addr2line.
  1. Obtain the symbol list.
    Obtain the .so file with symbols in the crash stack, which should be the same as that of the application or system.
    Compiled and built in DevEco Studio, the .so file of dynamic library is generated with symbols by default in **/build/default/intermediates/libs**. You can run the Linux **file** command to check whether the **BuildID** of two .so files match. Generated by the compiler, **BuildID** uniquely identifies a binary file, and **not stripped** indicates that a symbol table is included.
    ```
    $ file libbabel.so
    libbabel.so: ELF 64-bit LSB shared object, ARM aarch64, version 1 (SYSV), dynamically linked, BuildID[sha1]=fdb1b5432b9ea4e2a3d29780c3abf30e2a22da9d, with debug_info, not stripped
    ```
    In the preceding example, the **BuildID** of the **libbabel.so.** file is **fdb1b5432b9ea4e2a3d29780c3abf30e2a22da9d**. Check whether it is the same as that in the C++ crash logs.
    ```
    #00     pc 000072e6       /system/lib/libbabel.so(xxxxxxx(void*)+30)(fdb1b5432b9ea4e2a3d29780c3abf30e2a22da9d)
    #No.   pc pc offset in the segment   Name of the segment to which the pc belongs(Function name + Number of offset bytes in the function)(BuildID)
    ```
    **pc**: Program Counter, which indicates the address of the instruction being executed by the program.
    The preceding information shows that the two **libbabel.so** files match. Then, you can proceed with the following analysis process.
  2. Locate the line number using llvm-addr2line.
    The llvm-addr2line tool is archived in the DevEco Studio installation directory, **/DevEco Studio/sdk/default/openharmony/native/llvm/bin**.
    The following is an example of a core call stack:
    ```
    # 00 pc 00003510 /data/storage/el1/bundle/libs/arm/libentry.so(TriggerCrash(napi_env__*, napi_callback_info__*)+24)(446ff75d3f6a518172cc52e8f8055650b02b0e54)
    # 01 pc 0002b0c5 /system/lib/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+448)(a84fbb767fd826946623779c608395bf)
    # 02 pc 001e7597 /system/lib/platformsdk/libark_jsruntime.so(panda::ecmascript::EcmaInterpreter::RunInternal(panda::ecmascript::JSThread*, unsigned char const*, unsigned long long*)+14710)(106c552f6ce4420b9feac95e8b21b792)
    # 03 pc 001e0439 /system/lib/platformsdk/libark_jsruntime.so(panda::ecmascript::EcmaInterpreter::Execute(panda::ecmascript::EcmaRuntimeCallInfo*)+984)(106c552f6ce4420b9feac95e8b21b792)
    ...
    # 39 pc 00072998 /system/lib/ld-musl-arm.so.1(libc_start_main_stage2+56)(5b1e036c4f1369ecfdbb7a96aec31155)
    # 40 pc 00005b48 /system/bin/appspawn(_start_c+84)(cb0631260fa74df0bc9b0323e30ca03d)
    # 41 pc 00005aec /system/bin/appspawn(cb0631260fa74df0bc9b0323e30ca03d)
    ```
    Parsed by SDK llvm-addr2line, the line number of problematic code is as follows:
    ```
    [DevEco Studio installation directory]\DevEco Studio\sdk\default\openharmony\native\llvm\bin> .\llvm-addr2line.exe -Cfie libentry.so 3510
    TriggerCrash(napi_env__*, napi_callback_info__*)
    D:/code/apprecovery-demo/entry/src/main/cpp/hello.cpp:48
    ```
    You can run the **llvm-addr2line.exe -fCpie libutils.z.so pc offset in the segment** command to parse an offset or the **llvm-addr2line.exe -fCpie libxxx.so 0x1bc868 0x1be28c** command to parse multiple offsets. If the line number obtained through llvm-addr2line is incorrect based on the source code analysis, you can slightly adjust the address (for example, subtract 1 from the address) or disable some compilation optimization.
3. Parse the call stack information using DevEco Studio hstack.
  hstack is a tool provided by DevEco Studio for you to restore the crash stack of an obfuscated release app to the source code stack. It runs on Windows, macOS, and Linux platforms. For details, see [Using hstack](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-hstack).

#### Step 5: Review Code Based on Services

After analyzing the C++ crash logs and locating the line number, check the context in the code and find out the service logic that causes the crash. Based on the crash logs provided by HiLog, analyze the service scenario and find out the suspicious codes. As shown in the following figure, line 48 in the **hello.cpp** file indicates a null pointer dereference.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/nmQIcvSwS8m79R3f1wrYcA/en-us_image_0000002823965473.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EE2C485E6F33EB5B039142E8EE6AF463748B3F96EDF4DD393C093EAC8AEF4B9)

This scenario is an app constructed for fault analysis. In actual scenarios, you need to analyze the fault based on the specific service.

#### Step 6: (Optional) Disassemble the Code

If you are familiar with the service process and want to solve a simple problem where the crash occurs, you can locate the problem by analyzing the service code. However, in some complex scenarios, for example, when a method called in a line has multiple parameters, you cannot directly draw an analysis conclusion by simply looking at the code. In this case, you need to use decompilation for further analysis. For details, see [Case 6: Analyzing CppCrash Issues Through Disassembly](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-scenario-stability-cppcrash#section10107179911).

#### Step 7: (Optional) Analyze Out-of-Bounds Address Issues

Out-of-bounds address issues usually generate random crash call stacks. The process crash is not the first place where the problem occurs. It is difficult to analyze the root cause based on the crash call stack. Therefore, you need to use detection tools such as HWASan to assist in the analysis. For details about the analysis method, see [Out-of-Bounds Address Issue Analysis](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-illegal-way).

#### Step 8: Check Whether the Validation Issue Is Fixed

After the problem is rectified based on the analysis conclusion, deploy the test environment to simulate the scenario where the problem occurs. Evaluate the test duration based on the problem occurrence probability. If the problem does not recur within the test duration, the fault is considered rectified. Otherwise, continue to check other suspicious codes. Note that the fault is only considered rectified if the problem does not recur within the test duration.

#### Common C++ Crash Faults and Causes

- Null pointer dereference
  - When a crash log is in format SIGSEGV(SEGV_MAPERR)@0x00000000 or the values of the input parameter registers such as r0 and r1 printed in the Register are 0, check whether a null pointer is input when invoking a method.
  - When a crash log is in format SIGSEGV(SEGV_MAPERR)@0x0000000c or the value of the input parameter register such as r1 printed in the Register is small, check whether the called structs contain a null pointer.
- SIGABRT is generally triggered by the user, framework, or C library. In most scenarios, the cause of the crash is that the first frame of the framework library initiated by the C library or abort is skipped. This type of crash is mainly caused by resource usage issues, such as thread creation, file descriptor usage, and API call sequence.
- SIGSEGV (invalid memory access)
  - Multithreading operation collection in STD library is not thread-safe. If the collection is added or deleted on multiple threads, the **SIGSEGV** crash occurs. If **llvm-addr2line** is used and the result code involve operations on collections, this could be the reason for the crash.
  - If the pointer does not match the lifecycle of an object, for example, using a raw pointer to store the **sptr** type and **shared_ptr** type, can lead to memory leak and dangling pointer. It is only a simple pointer to the memory address. The memory to which the pointer points is not protected or managed. A raw pointer can directly access the pointed memory, but problems such as memory leak and null pointer reference may also occur. Therefore, when using a raw pointer, pay attention to potential security problems. You are advised to use smart pointers to manage memory.
- Use after free: This fault occurs when the memory that has been freed is used. For example, a function returns the reference of a local variable, or a pointer is not set to null after being freed and is still used.
  ```
  #include <iostream>
  
  int &getStackReference() {
      int x = 5;
      return x; // Return the reference of x
  }
  
  
  int Run1() {
      int &ref = getStackReference(); // Obtain the reference of x
      // x is released after the getStackReference function returns
      // ref is now a dangling reference. Continuing to access it will result in undefined behavior
      std::cout << ref << std::endl; // Attempting to output the value of x is an undefined behavior
      return 0;
  }
  ```
- Stack overflow occurs in recursive invocation, mutual invocation of destructors, and the use of large stack memory blocks in special stacks (signal stacks).
  ```
  #include <iostream>
  
  class RecursiveClass {
  public:
      RecursiveClass() {
          std::cout << "Constructing RecursiveClass" << std::endl;
      }
  
  
      ~RecursiveClass() {
          std::cout << "Destructing RecursiveClass" << std::endl;
          // Make recursive calls in the destructor
          RecursiveClass obj;
      }
  };
  
  
  int Run2() {
      RecursiveClass obj;
      return 0;
  }
  ```
  When a **RecursiveClass** object is created, its constructor is called. When this object is destroyed, its destructor is called. In the destructor, a new **RecursiveClass** object is created, which causes recursive calls until the stack overflows. Recursive calls are infinite. As a result, the stack space is used up and the application crashes.
- Binary mismatch usually indicates the mismatch of the Application Binary Interface (ABI). For example, when a compiled binary interface or its data structure definition does not match the ABI, a random crash stack is generated.
- An out-of-bounds address issue occurs when the memory of a valid wild pointer is changed to an invalid value, which results in out-of-bounds access and data overwrite. In this case, a random crash stack is generated.
- SIGBUS (BUS_ADRALN) occurs when the address is in the unaligned state after the pointer is forcibly converted.
