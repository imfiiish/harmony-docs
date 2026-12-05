---
title: "SIGTRAP Breakpoint or Trap Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-cppcrash-sigtrap-fault-mode
fileName: bpta-stability-cppcrash-sigtrap-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > CppCrash Fault Types"
updated: "2026-11-23 13:54:04"
---
# SIGTRAP Breakpoint or Trap Faults

#### TRAP_BRKPT Software Breakpoint

#### Root Cause

**TRAP_BRKPT** is a type of SIGTRAP signal, which is usually triggered by a software breakpoint instruction. In normal debugging scenarios, this is an expected behavior. However, if it is triggered in a non-debugging environment, it usually indicates a deeper system or code issue.

#### Problem Analysis

The possible causes are as follows:

1. The assertion mechanism used in the module fails to trigger the assertion.

2. The detection mechanism of the module uses the BRKPT signal to detect exceptions. Common exception detection mechanisms include the jemalloc Double Free detection mechanism and the CFI backward detection mechanism.

Note: This instruction is also used for CFI detection and interception. If the stack frame symbol information contains .cfi content, troubleshoot the problem as a CFI problem. The following table lists the signal scenarios triggered by the CFI check mechanism.

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Signal | si_code | Triggering Scenario and Mechanism | Typical Architecture/Implementation | Underlying Instruction/Exception | Key Feature |
| SIGTRAP | TRAP_BRKPT | Software CFI verification failure | ARM64(LLVM -fsanitize=cfi configuration) | brk #0 | Inserted by the compiler. The kernel processes it as a breakpoint signal. |
| SIGILL | ILL_ILLOPC | Software CFI verification failure | x86_64/ARM64(udf configuration) | ud2/udf #0 | The CPU considers it as an illegal operation code. |
| SIGILL | ILL_ILLPACCFI | Hardware CFI backward verification failure | ARM64 v8.3+ | RETAA/RETAB | si_code specially extended by the kernel of a later version |
| SIGSEGV | SEGV_CPERR | Hardware forward protection violation | ARM64(BTI)/x86(CET) | BLR/BR target not marked/show stack mismatch | #CP exception triggered |

Analysis process:

1. Confirm the type: Check the **Reason** field in the CppCrash log to confirm that the signal is **SIGTRAP(TRAP_BRKPT)**.
2. Analyze the crash stack: Decompile the assembly instruction of the first frame address and check whether it is a BRK instruction (BRK for the ARM64 architecture, BKPT for the ARM32 architecture, and INT3 for the x86 architecture).
3. Locate the code: Use the llvm-addr2line tool to locate the line number by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Then, analyze the code walk-through to determine where the BRK instruction is triggered.
4. Confirm the BRK cause: Analyze the module mechanism that uses assertions or BRKPT to trigger signals.

#### Keywords

Check whether the CppCrash fault log contains the following keywords:

- SIGTRAP
- TRAP_BRKPT

#### Case Analysis

**Case 1: A BRKPT fault is constructed**

**Symptom**

The app crashes and exits.

**Problem analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1: The signal is **SIGTRAP(TRAP_BRKPT)**.
  ```
  Pid:40974
  Uid:20020206
  Process name:com.huawei.cppcrashanalysis
  App running unique id:6954091671400091859
  Process life time:24s
  Process Memory(kB): 80670(Rss)
  Device Memory(kB): Total 11699072, Free 574140, Available 5592064
  Reason:Signal:SIGTRAP(TRAP_BRKPT)@0x0000005a2e7a86e8
  Fault thread info:
  Tid:40974, Name:ppcrashanalysis
  #00 pc 00000000000286e8 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerBrkInstruction(napi_env__*, napi_callback_info__*)+12)(4687a4d714038f89c2e644d7b764097814597256)
  #01 pc 000000000005dad0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+236)(5ffe53d5891bfb79f68f6847054f0899)
  #02 pc 0000000000e871e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #03 pc 00000000005976cc /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+400)
  ```
2. Decompile the code to view the assembly instruction.
  Evidence 2: The disassembly result confirms that the instruction is BRK.
  ```
  .text:00000000000286E4                 BL              .puts
  .text:00000000000286E8                 BRK             #0
  .text:00000000000286EC                 ADRP            X0, #unk_4078A@PAGE
  ```
3. Use the llvm-addr2line tool to locate the line number. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  Evidence 3: The corresponding code location is found.
  ```
  ./clang/ohos/linux-x86_64/llvm/bin/llvm-addr2line -Cife ../libentry.so 286e8
  ```
  Corresponding code:
  ```
  napi_value TriggerBrkInstruction(napi_env env, napi_callback_info info)
  {
  #if defined(__aarch64__)
      __asm__ __volatile__(".word 0xD4200000\n" ::: "memory");  // AArch64 brk #0
  #elif defined(__x86_64__) || defined(__i386__)
      __asm__ __volatile__(".byte 0xcc" ::: "memory");           // x86 int3
  #endif
      return {};
  }
  ```
4. Analyze the code to determine the cause of the BRK instruction.
  Evidence 4: The BRK instruction is triggered by directly calling inline assembly.

**Conclusion and summary**

The fault is constructed by actively triggering the BRK instruction.

**Handling suggestion**

Delete the BRK assembly instruction code.

**Case 2: A Double Free fault is triggered**

**Symptom**

The app crashes and exits.

**Problem analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1: The signal is **SIGTRAP(TRAP_BRKPT)**.
  ```
  Pid:41223
  Uid:20020206
  Process name:com.huawei.cppcrashanalysis
  App running unique id:1183172198104424633
  Process life time:52s
  Process Memory(kB): 97828(Rss)
  Device Memory(kB): Total 11699072, Free 640984, Available 5668864
  Reason:Signal:SIGTRAP(TRAP_BRKPT)@0x00000059fbb88908 
  LastFatalMessage:This is an unexpected memory usage behavior.may double free
  Fault thread info:
  Tid:41223, Name:ppcrashanalysis
  #00 pc 00000000000b9908 /system/lib/ld-musl-aarch64.so.1(cache_bin_dalloc_safety_checks+108)(f9a4c305648402bdc0bcb0933fea9780)
  #01 pc 00000000000c6160 /system/lib/ld-musl-aarch64.so.1(je_free+408)(f9a4c305648402bdc0bcb0933fea9780)
  #02 pc 000000000002874c /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerDoubleFreeTrap(napi_env__*, napi_callback_info__*)+84)(4687a4d714038f89c2e644d7b764097814597256)
  #03 pc 000000000005dad0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+236)(5ffe53d5891bfb79f68f6847054f0899)
  #04 pc 0000000000e871e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #05 pc 00000000005976cc /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+400)
  ```
2. Decompile the code to view the assembly instruction.
  Evidence 2: The disassembly result confirms that the instruction is BRK.
  ```
  .text:00000000000B9908 loc_B9908                               ; CODE XREF: cache_bin_dalloc_safety_checks+94↓j
  .text:00000000000B9908                                         ; cache_bin_dalloc_safety_checks+A0↓j
  .text:00000000000B9908                 BRK             #1
  .text:00000000000B9908
  ```
3. Use the llvm-addr2line tool to locate the code by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  Evidence 3: The corresponding code location is found.
  ```
  ./clang/ohos/linux-x86_64/llvm/bin/llvm-addr2line -Cife ../libc.so b9908
  crash_brk
  cache_bin_dalloc_safety_checks
  ```
4. Continue to deduce the code location of the call stack and analyze the code to determine the cause of the BRK instruction.
  Evidence 4: This is the Double Free detection mechanism of jemalloc. The location of the Double Free code is found.
  ```
  #00 pc 00000000000b9908 /system/lib/ld-musl-aarch64.so.1(cache_bin_dalloc_safety_checks+108)(f9a4c305648402bdc0bcb0933fea9780)
  #01 pc 00000000000c6160 /system/lib/ld-musl-aarch64.so.1(je_free+408)(f9a4c305648402bdc0bcb0933fea9780)
  #02 pc 000000000002874c /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerDoubleFreeTrap(napi_env__*, napi_callback_info__*)+84)(4687a4d714038f89c2e644d7b764097814597256)
  ```
  Check the code logic of the 02 frame function and analyze the logic that triggers Double Free.
  ```
  napi_value TriggerDoubleFreeTrap(napi_env env, napi_callback_info info)
  {
      mallopt(M_OHOS_CONFIG, M_TCACHE_PERFORMANCE_MODE);
      mallopt(M_OHOS_CONFIG, M_ENABLE_OPT_TCACHE);
      mallopt(M_SET_THREAD_CACHE, M_THREAD_CACHE_ENABLE);
      char* test = (char*)malloc(128);
      free(test);
      free(test);
      return {};
  }
  ```

**Conclusion and summary**

The **LastFatalMessage** field indicates that the memory is repeatedly released. The code for repeatedly releasing the memory will be fixed.

**Handling suggestion**

Set the pointer to **nullptr** after the memory is released, add the verification of repeated release, and delete the repeated release.

#### Common Error-Prone Code Prevention Suggestions

1. Clear the debugging code, which often includes BRK instructions of the __asm__() type or the __builtin_trap() function.
2. Strictly manage the use of assert() and avoid enabling it in release mode.
3. Perform static code analysis to check memory allocation and deallocation behaviors and avoid repeated release of memory.
4. Enable CFI configuration compilation and check whether function jumps and indirect calls meet CFI security requirements.
