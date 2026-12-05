---
title: "SIGABRT (Proactive Process Abort)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-cppcrash-sigabrt-fault-mode
fileName: bpta-stability-cppcrash-sigabrt-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > CppCrash Fault Types"
updated: "2026-11-23 13:53:55"
---
# SIGABRT (Proactive Process Abort)

#### Root Cause

**SIGABRT** crashes usually occur when the process calls the **abort()** function of the standard function library. This abort is triggered when the program detects exceptions, such as thread creation failure or file descriptor usage exceptions. When the basic library (such as the C library) performs verification, the process is proactively aborted if the verification fails. If the abort is indirectly caused by memory corruption, it is difficult to locate the fault. This is because memory corruption may occur in other places, but the final symptom is that the **abort()** function is called.

#### Problem Analysis

This type of problem may be caused by the following:

1. Proactively abort triggering: The service code, library function, or N-API detects an exception and proactively aborts the process.

2. Memory corruption: Use-after-free, out-of-bounds access, or mismatched lifecycle occurs.

3. Insufficient resources or over-specifications: The number of file descriptors exceeds the limit, or thread/memory allocation fails.

4. Library function verification failure: The C/C++ standard library or system library triggers the protection mechanism.

5. Symbol conflicts cause exceptions such as failure to capture exceptions, type conversion exceptions, and string conversion exceptions.

Analysis process:

1. **Type confirmation**: Check whether the crash log file contains the **LastFatalMessage** field, which is used to display the cause of the process abort. You can refer to related files or code based on the content of this field to determine the cause of the crash.
2. **Call stack analysis**: Locate the call stack that triggers the abort. Generally, system library stack frames such as **libc.so** are skipped. Based on the name of the stack frame crash file, go to the service code stack frame to check the crash function. In addition, narrow down the analysis scope based on the historical crash information.
3. **Code analysis**: Use the llvm-addr2line tool to locate the specific service code line based on the call stack file and address offset. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the logic issues in the code based on the code context, and find the cause of the abort. If necessary, analyze multiple layers of the stack frame.
4. **More logs**: Reproduce the fault scene information based on other information in the crash log file and logs such as hilog and kmsg, and locate the fault.

#### Keywords

Check whether the follow CppCrash fault log contains the following keywords:

- LastFatalMessage
- abort()
- SIGABRT

#### Case Analysis

#### Case 1: Fault Triggered by Proactive Abort

**Symptom**

After the service code is called, the app exits and a crash file is generated.

**Problem analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1: The process exits due to SIGABRT and the **LastFatalMessage** information is printed.
  ```
  Reason:Signal:SIGABRT(SI_TKILL)@0x01317bef00002b7b from:11131:20020207
  LastFatalMessage:Assertion failed: pc != nullptr (.../entry/src/main/cpp/sigabort/sigabort.cpp: TriggerAssertAbort: 37)
  ```
  Note 1: **LastFatalMessage** is the last fatal log before the process exits. It provides the cause of the abnormal exits for the **SIGABRT** crash, which helps to locate the fault.
2. Analyze the crash stack. The stack frame in **ld-musl-aarch64.so.1** is a common process that triggers abort. You can skip this part and go to the service stack frame.
  Evidence 2:
  ```
  Fault thread info:
  Tid:11131, Name:ppcrashanalysis
  #00 pc 00000000001d78dc /system/lib/ld-musl-aarch64.so.1(raise+228)(5c1c07696048fe989cb4fc766531ce2e)
  #01 pc 000000000017f000 /system/lib/ld-musl-aarch64.so.1(abort+20)(5c1c07696048fe989cb4fc766531ce2e)
  #02 pc 000000000017f258 /system/lib/ld-musl-aarch64.so.1(__assert_fail+344)(5c1c07696048fe989cb4fc766531ce2e)
  #03 pc 0000000000021e58 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerAssertAbort(napi_env__*, napi_callback_info__*)+108)(9292a79a3a85a8e682ac2c774db1d42ff07d1ac4)
  ```
  Note 2: Generally, the standard library and system library are considered stable. Therefore, the service call stack in the crash stack frame is analyzed first.
3. Use the llvm-addr2line tool to locate the line number and find the execution context. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  Generally, the usage is **llvm-addr2line -Cfie libentry.so 0000000000021e58**, which can locate the code line number. The **so** field indicates the version with a symbol.
  Note 3: Skip the call stack of the C library from top to bottom, find the call stack (#03-layer call stack) that calls the **abort()** function, and analyze the call stack based on **LastFatalMessage**.
  ```
  napi_value TriggerAssertAbort(napi_env env, napi_callback_info info)
  {
      void *pc = nullptr;
      if (env == nullptr) {
          pc = malloc(1024); // 1024 : size
      }
      assert(pc != nullptr);
      return {};
  }
  ```
  Note 3: The **pc** field is initialized to null. When assert is triggered, **abort()** is called.

**Conclusion and summary**

The app proactively calls the **abort()** function to trigger a fault.

#### Case 2: Thread Creation Failure Due to Insufficient Resources, Causing an App Crash

**Symptom**

The app crashes.

**Problem analysis**

1. View the crash file content and focus on the **LastFatalMessage** field.
  Evidence 1:
  ```
  Reason:Signal:SIGABRT(SI_TKILL)@0x01317c0100008557 from:34135:20020225
  LastFatalMessage:terminating due to uncaught exception of type std::__n1::system_error: thread constructor failed: Resource temporarily unavailable
  ```
  Note 1: An exception is thrown when the thread fails to be created.
2. Analyze the call stack features and skip the standard library for analysis.
  Evidence 2:
  ```
  Fault thread info:
  Tid:52028, Name:ppcrashanalysis
  #00 pc 00000000001c1300 /system/lib/ld-musl-aarch64.so.1(raise+216)(70dc02a619c18db57e03f7ccbad15eb1)
  #01 pc 000000000016b204 /system/lib/ld-musl-aarch64.so.1(abort+24)(70dc02a619c18db57e03f7ccbad15eb1)
  #02 pc 00000000000b088c /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #03 pc 0000000000098cfc /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #04 pc 00000000000af9f8 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #05 pc 00000000000b2aa8 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #06 pc 00000000000b2a24 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(__cxa_throw+124)(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #07 pc 000000000001c30c /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerThreadNoMemoryAbort(napi_env__*, napi_callback_info__*)+148)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  #08 pc 00000000000695fc /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+284)(f28a6a2c8c07c7d146adaaac012d68e9)
  ```
  Note 2: According to the stack frame, it can be preliminarily determined that #07 is a normal service operation and triggers an exception.
3. Use the llvm-addr2line tool to locate the line number and find the execution context. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Find the following code based on the #07 stack frame:
  ```
  napi_value TriggerThreadNoMemoryAbort(napi_env env, napi_callback_info info)
  {
      std::vector<std::thread> workerPool;
      while (true) {
          if (g_runningThreads.load() >= SPEC_THREAD_CEILING) {
              throw std::system_error(
                  std::make_error_code(std::errc::resource_unavailable_try_again),
                  "thread constructor failed");
          }
          workerPool.emplace_back(WorkerFunc);
      }
  }
  ```
  Note 3: When the number of running threads exceeds the value of **SPEC_THREAD_CEILING**, the app throws an exception.
4. Check the cause why the number of running threads exceeds the maximum value of **SPEC_THREAD_CEILING**.

**Conclusion and summary**

An exception is triggered when the number of threads created by the app exceeds the threshold.

**Handling suggestion**

After thread resources are used, reclaim and release related resources in a timely manner.

#### Case 3: Crash Triggered by Library Function Verification Failure

**Symptom**

The app crashes and exits.

**Problem analysis**

1. View the crash file content and focus on the **LastFatalMessage** field.
  Evidence 1: The crash is triggered because the **fd** value exceeds 1024.
  ```
  Reason:Signal:SIGABRT(SI_TKILL)@0x01317c0100006f7d from:28541:20020225
  LastFatalMessage:Musl Fortify runtime error: file descriptor 1540 >= FD_SETSIZE 1024
  ```
  Note 1: The musl library verification fails, triggering a crash.
2. Analyze the call stack features. It is identified that the handle exception is triggered by code execution.
  Evidence 2:
  ```
  Fault thread info:
  Tid:52731, Name:ppcrashanalysis
  #00 pc 00000000001c1300 /system/lib/ld-musl-aarch64.so.1(raise+216)(70dc02a619c18db57e03f7ccbad15eb1)
  #01 pc 000000000016b204 /system/lib/ld-musl-aarch64.so.1(abort+24)(70dc02a619c18db57e03f7ccbad15eb1)
  #02 pc 000000000016df2c /system/lib/ld-musl-aarch64.so.1(__fortify_error+240)(70dc02a619c18db57e03f7ccbad15eb1)
  #03 pc 000000000016df74 /system/lib/ld-musl-aarch64.so.1(__fd_chk+68)(70dc02a619c18db57e03f7ccbad15eb1)
  #04 pc 000000000001be9c /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerSelectOverflowAbort(napi_env__*, napi_callback_info__*)+372)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  #05 pc 00000000000695fc /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+284)(f28a6a2c8c07c7d146adaaac012d68e9)
  ```
  Note 2: If the C library proactively calls the **abort()** function, you need to backtrack to the code context on the corresponding service side for analysis.
3. Use the llvm-addr2line tool to locate the line number and find the execution context. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  #04 pc 000000000001be9c /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerSelectOverflowAbort(napi_env__*, napi_callback_info__*)+372)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  ```
  Find the code line where the crash occurs.
  ```
  napi_value TriggerSelectOverflowAbort(napi_env env, napi_callback_info info)
  {
      std::vector<int> openFds;
      int highFd = -1;
      const int fdNum = 1500;
      for (int i = 0; i < fdNum; ++i) {
          int fd = open("/dev/null", O_RDONLY);
          if (fd < 0) {
              std::cerr << "[ERROR] Open file failed at iteration: " << i << std::endl;
              break;
          }
          openFds.push_back(fd);
          highFd = fd;
      }
      
      fd_set readFds;
      FD_ZERO(&readFds);
      FD_SET(highFd, &readFds);
      
      for (int fd : openFds) {
          close(fd);
      }
      return {};
  }
  ```
4. Continue to analyze the call stack to determine the cause of the process abort. Locate the stack frame at line number #03 and view the implementation of the **__fd_chk()** function as follows.
  Evidence 3:
  ```
  void __fd_chk(int fd)
  {
      if (fd < 0) {
          __fortify_error("file descriptor %d < 0", fd);
      }
      if (fd >= FD_SETSIZE) {
          __fortify_error("file descriptor %d >= FD_SETSIZE %d", fd, FD_SETSIZE);  ----  Corresponding to the disassembly result
      }
  }
  ```
  Check the definition of **FD_SET_SIZE** as follows:
  ```
  #undef FD_SETSIZE
  #define FD_SETSIZE                      1024
  #endif
  ```
  It can be seen that **__fortify_error** proactively calls the **abort()** function, causing the process to exit.
  ```
  void __fortify_error(const char* info, ...)
  {
      va_list ap;
      va_start(ap, info);
      fprintf(stderr, FORTIFY_RUNTIME_ERROR_PREFIX);
      vfprintf(stderr, info, ap);
      va_end(ap);
      abort();
  }
  ```
5. View the FD information of the crashed process.
  The crash file of the process contains the information about the handles opened by the process, which helps locate FD-related problems.
  Evidence 4: Check the crash file. The **fd** value exceeds 1024. Based on the **LastFatalMessage** information, it can be inferred that the process exits because the value of **highFd** is greater than 1024 when the **FD_SET()** function is executed.
  ```
  1531->/dev/null native object of unknown type 0
  1532->/dev/null native object of unknown type 0
  1533->/dev/null native object of unknown type 0
  1534->/dev/null native object of unknown type 0
  1535->/dev/null native object of unknown type 0
  1536->/dev/null native object of unknown type 0
  1537->/dev/null native object of unknown type 0
  1538->/dev/null native object of unknown type 0
  1539->/dev/null native object of unknown type 0
  1540->/dev/null native object of unknown type 0
  ```
6. Further analysis of the service shows that when the **select()** function is used to listen to FDs, the number of FDs exceeds the upper limit, triggering the process to abort.

**Conclusion and summary**

The **select()** function in libc limits the number of monitored FDs to 1024. If the number exceeds 1024, the process will abort.

**Handling suggestion**

Select a proper system API based on the application scenario. You can replace the **select()** function with the **poll()** function.

#### Case 4: Exception Capture Failure Due to Symbol Conflicts

**Symptom**

An exception of type E is thrown in library A, and the exception of type E is caught in library B. However, the specified type of exception E is not correctly caught, resulting in a crash.

**Problem analysis**

1. View the crash file content and focus on the **LastFatalMessage** field.
  Evidence 1:
  ```
  Reason:Signal:SIGABRT(SI_TKILL)@0x01317bca00009cd6 from:40150:20020170
  LastFatalMessage:terminating due to uncaught exception of type vip::VError: VError from A
  ```
  Note 1: An exception is not caught, causing the crash.
2. Check the abnormal stack frame.
  Evidence 2: According to the call stack, an exception is thrown at the #08 stack layer, and the intermediate system stack frame is skipped.
  ```
  Fault thread info:
  Tid:53515, Name:ppcrashanalysis
  #00 pc 00000000001c1300 /system/lib/ld-musl-aarch64.so.1(raise+216)(70dc02a619c18db57e03f7ccbad15eb1)
  #01 pc 000000000016b204 /system/lib/ld-musl-aarch64.so.1(abort+24)(70dc02a619c18db57e03f7ccbad15eb1)
  #02 pc 00000000000b088c /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #03 pc 0000000000098cfc /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #04 pc 00000000000af9f8 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #05 pc 00000000000b2aa8 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #06 pc 00000000000b2a24 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(__cxa_throw+124)(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #07 pc 0000000000001e40 /data/storage/el1/bundle/libs/arm64/libA.so(ThrowVError+52)(349a3ebe4027bdd63ef93adab5c4a9871b42ebb1)
  #08 pc 0000000000005858 /data/storage/el1/bundle/libs/arm64/libB.so(TestCatchVError+12)(848c923306593c6a5210c683bc464a59ab06783f)
  #09 pc 000000000001cd78 /data/storage/el1/bundle/libs/arm64/libentry.so(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  #10 pc 000000000001cb10 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerExceptionAbort(napi_env__*, napi_callback_info__*)+156)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  ```
  Find the code corresponding to frame #07.
  ```
  extern "C" void ThrowVError()
  {
      throw(vip::VError());
  }
  ```
  The code line that throws an exception for the call of the upper-layer source tracing frame #08 is as follows:
  ```
  extern "C" const char* TestCatchVError()
  {
      try {
          ThrowVError();
      } catch (vip::VError const& e) {
          return "vip::VError caught by vip::VError catch";
      }
      return "";
  }
  ```
  Note 2: **vip::VError** is not caught as expected, causing the program to crash.
3. Analyze more contexts.
  Frame #09 calls the **TestCatch()** function.
  ```
  auto testCatch = reinterpret_cast<ReturnType>(dlsym(handleB, "TestCatchVError"));
  
  OH_LOG_Print(LOG_APP, LOG_ERROR, 0xFF00, TAG,
               "%{public}s vip::VError exception catch info: %{public}s", "libB", testCatch());
  ```
  The function snippet of frame #10 is as follows:
  ```
  OH_LOG_Print(LOG_APP, LOG_ERROR, 0xFF00, TAG, "##################################################################");
  OH_LOG_Print(LOG_APP, LOG_ERROR, 0xFF00, TAG, "dlopen libA.so RTLD_LOCAL -> dlopen libB.so RTLD_LOCAL");
  handleA = dlopen("libA.so", RTLD_NOW | RTLD_LOCAL);
  handleB = dlopen("libB.so", RTLD_NOW | RTLD_LOCAL);
  TestDlopen(handleA, handleB);
  dlclose(handleB);
  dlclose(handleA);
  ```
  Note: In the try catch mechanism, when an exception is thrown, the runtime searches for the **catch** clause upwards along the call stack. Each **catch** clause checks whether the thrown exception's **std::type_info** is the same as or derived from the **type_info** expected by the **catch** clause. **catch(...)** is a catch-all handler and does not perform any type checks.
4. Analyze whether the same fault occurs in libA and libB.
  Evidence 4: Obtain the specific type information of **vip::VError**.
  ```
  extern "C" const std::type_info* GetAVErrorTypeInfo()
  {
      return &typeid(vip::VError);
  }
  ```
  The address information is printed as follows:
  ```
  com.examp...olexport  E     dlopen libA.so RTLD_LOCAL -> dlopen libB.so RTLD_LOCAL
  com.examp...olexport  E     libA  vip::VError sym info: addr=0x5be0c03038, from=libA.so
  com.examp...olexport  E     libB  vip::VError sym info: addr=0x5be0c42da8, from=libB.so
  ```
  Continue to analyze the **Verror.h** code.
  ```
  class VError : public std::exception {
  public:
      VError() = default;
      ~VError() override = default;
      const char* What() const noexcept
      {
          return "VError from A";
      }
  };
  ```
  In this build mode, both **libA.so** and **libB.so** contain the weak symbol **V** for the VError exception.
  ```
  $ llvm-nm -CD libA.so | grep 'typeinfo for vip::VError'
  0000000000003038 V typeinfo for vip::VError
  $ llvm-nm -CD libB.so | grep 'typeinfo for vip::VError'
  0000000000002da8 V typeinfo for vip::VError
  ```

**Conclusion and summary**

When both libraries contain the weak symbol **V** for the VError exception and are loaded using **RTLD_LOCAL**, if library A is loaded before library B, the entire process has two **type_info** objects, and the exception cannot be caught.

Library A is loaded first, and its weak symbol **V** (**typeinfo**) is added to the local symbol table of library A, but is not visible externally. Library B is then loaded. Since library B depends on library A, and library A has already been loaded, the dynamic linker does not load library A again. However, the **RTLD_LOCAL** parameter prevents library B from accessing the local symbols of library A. In addition, library B generates its own weak symbol **V** due to the inline definition in the header file. Therefore, library B uses its own copy.

**Handling suggestion**

Separate the declaration from the definition.

#### Case 5: Crash Triggered by a Type Conversion Exception

**Symptom**

The app crashes and exits.

**Problem analysis**

1. View the **LastFatalMessage** information and analyze the call stack features. It can be seen that the exception is triggered by **std::bad_cast**.
  Evidence 1:
  ```
  Reason:Signal:SIGABRT(SI_TKILL)@0x01317c0100009f25 from:40741:20020225
  LastFatalMessage:terminating due to uncaught exception of type std::bad_cast: std::bad_cast
  ```
2. Analyze the call stack features. It can be seen that the **__cxa_bad_cast** exception is triggered.
  Evidence 2:
  ```
  Fault thread info:
  Tid:54874, Name:ppcrashanalysis
  #00 pc 00000000001c1300 /system/lib/ld-musl-aarch64.so.1(raise+216)(70dc02a619c18db57e03f7ccbad15eb1)
  #01 pc 000000000016b204 /system/lib/ld-musl-aarch64.so.1(abort+24)(70dc02a619c18db57e03f7ccbad15eb1)
  #02 pc 00000000000b088c /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #03 pc 0000000000098cfc /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #04 pc 00000000000af9f8 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #05 pc 00000000000b2aa8 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #06 pc 00000000000b2a24 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(__cxa_throw+124)(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #07 pc 0000000000098b88 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(__cxa_bad_cast+48)(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #08 pc 000000000001c5e8 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerBadCastAbort(napi_env__*, napi_callback_info__*)+104)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  ```
  Note 2: If the C library proactively calls the **abort()** function, you need to find the corresponding service code to locate the fault.
3. Use the llvm-addr2line tool to locate the line number. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  Find the service stack frame: #08 pc 000000000001c5e8 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerBadCastAbort(napi_env__*, napi_callback_info__*)+104)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  Evidence 3: Find the line number where the crash occurs.
  ```
  napi_value TriggerBadCastAbort(napi_env env, napi_callback_info info)
  {
      DerivedA instanceA;
      Base& baseRef = instanceA;
      DerivedB& invalidBRef = dynamic_cast<DerivedB&>(baseRef);
      return {};
  }
  ```
  Note 3: An exception is triggered when **baseRef** is converted to **DerivedB**.

**Conclusion and summary**

When an object is downcasted, if the object is not of the target type, the **dynamic_cast** operation throws a **bad_cast** exception, triggering a crash.

**Handling suggestion**

Exercise caution when using type conversion or avoid using it.

#### Case 6: Crash Triggered by Out-of-Bounds Array Access

**Symptom**

The app crashes and exits.

**Problem analysis**

1. View the **LastFatalMessage** information and analyze the call stack features. It can be seen that the exception is triggered by **std::out_of_range: vector**.
  Evidence 1:
  ```
  Reason:Signal:SIGABRT(SI_TKILL)@0x01317c010000bfad from:49069:20020225
  LastFatalMessage:terminating due to uncaught exception of type std::out_of_range: vector
  ```
2. Analyze the call stack features. It can be seen that the **std::out_of_range** exception is triggered.
  Evidence 2:
  ```
  Fault thread info:
  Tid:55630, Name:ppcrashanalysis
  #00 pc 00000000001c1300 /system/lib/ld-musl-aarch64.so.1(raise+216)(70dc02a619c18db57e03f7ccbad15eb1)
  #01 pc 000000000016b204 /system/lib/ld-musl-aarch64.so.1(abort+24)(70dc02a619c18db57e03f7ccbad15eb1)
  #02 pc 00000000000b088c /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #03 pc 0000000000098cfc /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #04 pc 00000000000af9f8 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #05 pc 00000000000b2aa8 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #06 pc 00000000000b2a24 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(__cxa_throw+124)(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #07 pc 00000000000228f0 /data/storage/el1/bundle/libs/arm64/libentry.so(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  #08 pc 00000000000228b0 /data/storage/el1/bundle/libs/arm64/libentry.so(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  #09 pc 000000000001c8e0 /data/storage/el1/bundle/libs/arm64/libentry.so(std::__n1::vector<int, std::__n1::allocator<int>>::at(unsigned long)+64)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  #10 pc 000000000001c714 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerVectorExceptionAbort(napi_env__*, napi_callback_info__*)+88)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  ```
  Note 2: If the C library proactively calls the **abort()** function, you need to find the corresponding service code to locate the fault.
3. Locate the line number based on the crash stack.
  Find the line number of the crash based on **#10 pc 000000000001c714 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerVectorExceptionAbort(napi_env__*, napi_callback_info__*)+88)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)**.
  Evidence 3:
  ```
  napi_value TriggerVectorExceptionAbort(napi_env env, napi_callback_info info)
  {
      std::vector<int> vec = {1, 2, 3};
      int val = vec.at(10);
  }
  ```
  Note 3: An exception is triggered when the **at()** function is used to access elements in the array.

**Conclusion and summary**

The **SIGABRT** crash is triggered by the out-of-bounds check of the C library due to out-of-bounds array access.

**Handling suggestion**

When an array is accessed through subscript, the validity of the subscript must be strictly verified.

#### Case 7: Exception Caused by N-APIs

**Symptom**

The app crashes and exits.

**Problem analysis**

1. View the **LastFatalMessage** information and analyze the call stack features. It can be seen that the exception is triggered due to the failure to call the N-API.
  Evidence 1:
  ```
  Reason:Signal:SIGABRT(SI_TKILL)@0x01317c010000d2cb from:53963:20020225
  LastFatalMessage:[napi_fatal_error] FATAL ERROR: NativeModule::TriggerOfficialFatalAbort Critical resource error! Triggering intentional Abort.
  ```
2. Analyze the call stack features. It can be seen that the **napi_fatal_error** exception is triggered.
  Evidence 2:
  ```
  Fault thread info:
  Tid:57078, Name:ppcrashanalysis
  #00 pc 00000000001c1300 /system/lib/ld-musl-aarch64.so.1(raise+216)(70dc02a619c18db57e03f7ccbad15eb1)
  #01 pc 000000000016b204 /system/lib/ld-musl-aarch64.so.1(abort+24)(70dc02a619c18db57e03f7ccbad15eb1)
  #02 pc 000000000008e38c /system/lib64/platformsdk/libace_napi.z.so(napi_fatal_error+92)(f28a6a2c8c07c7d146adaaac012d68e9)
  #03 pc 000000000001c92c /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerNapiFatalAbort(napi_env__*, napi_callback_info__*)+44)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  ```
  Note 2: An exception is detected in the N-API, and **napi_fatal_error** is called to trigger abort.
3. Use the llvm-addr2line tool to locate the line number. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  Trace the line number of the crash in **#03 pc 000000000001c92c /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerNapiFatalAbort(napi_env__*, napi_callback_info__*)+44)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)**.
  Evidence 3:
  ```
  napi_value TriggerNapiFatalAbort(napi_env env, napi_callback_info info)
  {
        napi_fatal_error("NativeModule::TriggerNapiFatalAbort", NAPI_AUTO_LENGTH,
                         "Critical resource error! Triggering intentional Abort.",
                         NAPI_AUTO_LENGTH);
      return {};
  }
  ```
  Note 3: After the N-API fails to be called, the framework proactively aborts the process.

**Conclusion and summary**

When the N-API fails to be called, the framework proactively calls the **abort** function to abort the process.

**Handling suggestion**

Ensure that the parameters for calling the N-API are valid.

#### Case 8: String Conversion Exception

**Symptom**

The app crashes and exits.

**Problem analysis**

1. View the **LastFatalMessage** information and analyze the call stack features. It can be seen that the exception is triggered due to the failure to convert **std::stoi**.
  Evidence 1:
  ```
  Reason:Signal:SIGABRT(SI_TKILL)@0x01317c010000e4d2 from:58578:20020225
  LastFatalMessage:terminating due to uncaught exception of type std::out_of_range: stoi: out of range
  ```
2. Analyze the call stack features. It can be seen that the **stoi** exception is triggered.
  Evidence 2:
  ```
  Fault thread info:
  Tid:57660, Name:ppcrashanalysis
  #00 pc 00000000001c1300 /system/lib/ld-musl-aarch64.so.1(raise+216)(70dc02a619c18db57e03f7ccbad15eb1)
  #01 pc 000000000016b204 /system/lib/ld-musl-aarch64.so.1(abort+24)(70dc02a619c18db57e03f7ccbad15eb1)
  #02 pc 00000000000b088c /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #03 pc 0000000000098cfc /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #04 pc 00000000000af9f8 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #05 pc 00000000000b2aa8 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #06 pc 00000000000b2a24 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(__cxa_throw+124)(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #07 pc 00000000000d2e60 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #08 pc 00000000000cfa24 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(std::__n1::stoi(std::__n1::basic_string<char, std::__n1::char_traits<char>, std::__n1::allocator<char>> const&, unsigned long*, int)+236)(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #09 pc 000000000001c974 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerStrCastNumAbort(napi_env__*, napi_callback_info__*)+68)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)
  ```
  Note 2: After the **stoi** conversion fails, the **abort()** function is called to abort the process.
3. Use the llvm-addr2line tool to locate the line number. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  Trace the line number of the crash in **#09 pc 000000000001c974 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerStrCastNumAbort(napi_env__*, napi_callback_info__*)+68)(6f0c5bd0722b8e63a18fcd4150b89c84a85c927a)**.
  Evidence 3:
  ```
  napi_value TriggerStrCastNumAbort(napi_env env, napi_callback_info info)
  {
      std::string numStr = "99999999999999999999999";
      int parsedValue = std::stoi(numStr);
      return {};
  }
  ```
  Note 3: When the conversion fails, **std::stoi()** throws an exception. If the exception is not caught, the **abort()** function is called, causing the process to crash.

**Conclusion and summary**

During string conversion, the data is too large. When **std::stoi** fails to convert the data, an exception is thrown. If the exception is not caught, the process aborts.

**Handling suggestion**

Use an exception-safe string conversion method or verify parameters before conversion.

#### Common Error-Prone Code Prevention Suggestions

#### Resource APIs Must Be Used In Pairs to Prevent Resource Leaks

If resource allocation fails, undefined behavior such as unexpected app exit may occur.

#### Writing Fatal Information Before Calling abort

After the app writes the abort information in advance, the information can be directly displayed in the crash file. For details, see the [hilog.fatal()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hilog#hilogfatal) and [OH_LOG_FATAL()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-log-h#oh_log_fatal) usage guides.
