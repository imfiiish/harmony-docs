---
title: "SIGILL Illegal Instruction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-cppcrash-sigill-fault-mode
fileName: bpta-stability-cppcrash-sigill-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > CppCrash Fault Types"
updated: "2026-11-23 13:54:01"
---
# SIGILL Illegal Instruction

#### ILL_ILLOPC Illegal Operation Code

#### Root Cause

**ILL_ILLOPC** is an illegal operation code exception of the **SIGILL** type. This exception is triggered when the CPU attempts to execute an invalid or undefined machine instruction.

#### Problem Analysis

The possible causes are as follows:

1. An invalid instruction is executed, for example, the ud2 instruction.

Example: invalid debugging instruction.

```
napi_value TriggerUD2Instruction(napi_env env, napi_callback_info info)
{
#if defined(__x86_64__) || defined(__i386__)
    __asm__ __volatile__(".byte 0x0f, 0x0b");  // x86 ud2
#elif defined(__aarch64__)
    __asm__ __volatile__("udf #0");
#endif
    return {};
}
```

Note: This instruction is also used for CFI detection and interception. If the stack frame symbol information contains .cfi content, troubleshoot the problem as a CFI problem. The following table lists the signal scenarios triggered by the CFI check mechanism.

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Signal | si_code | Triggering Scenario and Mechanism | Typical Architecture/Implementation | Underlying Instruction/Exception | Key Feature |
| SIGTRAP | TRAP_BRKPT | Software CFI verification failure | ARM64(LLVM -fsanitize=cfi configuration) | brk #0 | Inserted by the compiler. The kernel processes it as a breakpoint signal. |
| SIGILL | ILL_ILLOPC | Software CFI verification failure | x86_64/ARM64(udf configuration) | ud2/udf #0 | The CPU considers it as an illegal operation code. |
| SIGILL | ILL_ILLPACCFI | Hardware CFI backward verification failure | ARM64 v8.3+ | RETAA/RETAB | si_code specially extended by the kernel of a later version |
| SIGSEGV | SEGV_CPERR | Hardware forward protection violation | ARM64(BTI)/x86(CET) | BLR/BR target not marked/show stack mismatch | #CP exception triggered |

2. The inline assembly contains unallocated encoding instructions or unsupported instructions.

Example: Embedding an unallocated encoding instruction into an assembly.

```
napi_value TriggerUndefinedInstruction(napi_env env, napi_callback_info info)
{
#if defined(__aarch64__)
    __asm__ __volatile__(".inst 0x00000000");   // AArch64 UDF #0
#elif defined(__x86_64__) || defined(__i386__)
    __asm__ __volatile__(".word 0x0b0f");
#endif
    return {};
}
```

Note: Some old CPU hardware does not support the use of FP16 instructions (half-precision floating-point numbers) by third-party graphics libraries.

Analysis process:

1. Confirm the type: Check the **Reason** field in the CppCrash fault log to confirm that the signal is **SIGILL**(**ILL_ILLOPC**).
2. Analyze the PC address: Check whether the crash address (PC value) is within the code snippet address range.
3. Check whether the address is 4-byte aligned: Check whether the address corresponding to the PC is 4-byte aligned.
4. Check the instruction validity: Check whether the instruction is supported by the current CPU architecture and whether the instruction is valid.

#### Keywords

Check whether the follow CppCrash fault log contains the following keywords:

- SIGILL
- ILL_ILLOPC

#### Case Analysis

**Case 1: A fault is triggered by an invalid instruction**

**Symptom**

The app crashes and exits unexpectedly, and a CppCrash fault file is generated.

**Problem analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1: The signal type is **SIGILL**(**ILL_ILLOPC**).
  ```
  Pid:40168
  Uid:20020206
  Process name:com.huawei.cppcrashanalysis
  App running unique id:1975637108740622813
  Process life time:9s
  Process Memory(kB): 113418(Rss)
  Device Memory(kB): Total 11699072, Free 283332, Available 5270528
  Reason:Signal:SIGILL(ILL_ILLOPC)@000000000000000000 
  Fault thread info:
  Tid:40168, Name:ppcrashanalysis
  #00 pc 00000000000286b0 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerUD2Instruction(napi_env__*, napi_callback_info__*)+12)(4687a4d714038f89c2e644d7b764097814597256)
  #01 pc 000000000005dad0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+236)(5ffe53d5891bfb79f68f6847054f0899)
  #02 pc 0000000000e871e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #03 pc 00000000005976cc /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+400)
  ```
2. Check whether the PC address is within the address range of the code snippet.
  Evidence 2: The address range is within the executable code snippet range of **libentry.so**.
  ```
  Registers:
  x0:0000005a16258000 x1:0000007ea9ccb4c0 x2:0000005a0b69d9e4 x3:0001000000000000
  x4:0000000000000003 x5:0000007ea9ccb4d0 x6:000000000000000d x7:00000000ffffffff
  x8:0000000000000000 x9:0000000000000000 x10:0000000000010000 x11:000000251f8727f8
  x12:0000000000000008 x13:0000000000001b00 x14:00000000000001e9 x15:0000000000000018
  x16:0000005a0b6e3fb0 x17:0000005a07908c30 x18:00000000000001d3 x19:0000005a1ad9c000
  x20:0000005a16258000 x21:0000005a2e7e86a4 x22:0000007ea9ccb4c0 x23:0000000000000000
  x24:0000000000000136 x25:0000005a0b6e6be0 x26:0000007ea9ccb2b0 x27:00000059fbcee780
  x28:0000000000000000 x29:0000007ea9ccb440
  lr:0000005a0b69dad4 sp:0000007ea9ccb200 pc:0000005a2e7e86b0
  pstate:0000000080001000 esr:0000000000000000
  ... 
  maps:
  5a2e7c0000-5a2e7d7000 r--p 00000000 /data/storage/el1/bundle/libs/arm64/libentry.so
  5a2e7d7000-5a2e804000 r-xp 00016000 /data/storage/el1/bundle/libs/arm64/libentry.so
  5a2e804000-5a2e806000 r--p 00042000 /data/storage/el1/bundle/libs/arm64/libentry.so
  5a2e806000-5a2e807000 rw-p 00043000 /data/storage/el1/bundle/libs/arm64/libentry.so
  ```
3. Check whether the address value is 4-byte aligned.
  Evidence 3: **0000005a2e7e86b0** is a 4-byte aligned address.
4. Decompile **libentry.so** and analyze the validity of the assembly code instructions.
  Evidence 4: The corresponding instruction is **DCD 0x3C00B0F**. **0F** is a two-byte opcode, and **0B** is an extended opcode. The combination indicates the **UD2** (Undefined Operation) instruction, which is an invalid instruction.
  ```
  .text:0000000000092AEC      DCD 0x3C00B0F
  ```
  Use the llvm-addr2line tool to locate the corresponding code location by referring [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  napi_value TriggerUD2Instruction(napi_env env, napi_callback_info info)
  {
  #if defined(__x86_64__) || defined(__i386__)
      __asm__ __volatile__(".byte 0x0f, 0x0b");  // x86 ud2
  #elif defined(__aarch64__)
      __asm__ __volatile__("udf #0");
  #endif
      return {};
  }
  ```

**Conclusion and summary**

An invalid UD2 instruction is inserted into the executed code. In this way, the **ILLOPC** fault is triggered.

**Handling suggestion**

Clear the invalid assembly instruction code.

**Case 2: A fault is triggered by an unallocated encoding instruction**

**Symptom**

An invalid instruction fault is constructed. The app exits unexpectedly, and a CppCrash fault file is generated.

**Problem analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1: The signal type is **SIGILL**(**ILL_ILLOPC**).
  ```
  Pid:40645
  Uid:20020206
  Process name:com.huawei.cppcrashanalysis
  App running unique id:16554467495764280840
  Process life time:27s
  Process Memory(kB): 80236(Rss)
  Device Memory(kB): Total 11699072, Free 464960, Available 5491712
  Reason:Signal:SIGILL(ILL_ILLOPC)@000000000000000000 
  Fault thread info:
  Tid:40645, Name:ppcrashanalysis
  #00 pc 00000000000286cc /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerUndefinedInstruction(napi_env__*, napi_callback_info__*)+12)(4687a4d714038f89c2e644d7b764097814597256)
  #01 pc 000000000005dad0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+236)(5ffe53d5891bfb79f68f6847054f0899)
  #02 pc 0000000000e871e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #03 pc 00000000005976cc /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+400)
  ```
2. Check whether the PC address is within the address range of the code snippet.
  Evidence 2: The address range is within the executable code snippet range of **libentry.so**.
  ```
  Registers:
  x0:0000005a16258000 x1:0000007ea9ccb4c0 x2:0000005a0b69d9e4 x3:0001000000000000
  x4:0000000000000003 x5:0000007ea9ccb4d0 x6:000000000000000d x7:00000000ffffffff
  x8:0000000000000000 x9:0000000000000000 x10:0000000000010000 x11:000000251f872038
  x12:0000000000000008 x13:0000000000001b00 x14:00000000000001e9 x15:0000000000000018
  x16:0000005a0b6e3fb0 x17:0000005a07908c30 x18:00000000000001d3 x19:0000005a1ad9c000
  x20:0000005a16258000 x21:0000005a2e5686c0 x22:0000007ea9ccb4c0 x23:0000000000000000
  x24:0000000000000136 x25:0000005a0b6e6be0 x26:0000007ea9ccb2b0 x27:00000059fbcee780
  x28:0000000000000000 x29:0000007ea9ccb440
  lr:0000005a0b69dad4 sp:0000007ea9ccb200 pc:0000005a2e5686cc
  pstate:0000000080001000 esr:0000000000000000
  ...
  maps:
  5a2e540000-5a2e557000 r--p 00000000 /data/storage/el1/bundle/libs/arm64/libentry.so
  5a2e557000-5a2e584000 r-xp 00016000 /data/storage/el1/bundle/libs/arm64/libentry.so
  5a2e584000-5a2e586000 r--p 00042000 /data/storage/el1/bundle/libs/arm64/libentry.so
  5a2e586000-5a2e587000 rw-p 00043000 /data/storage/el1/bundle/libs/arm64/libentry.so
  ```
3. Check whether the address value is 4-byte aligned.
  Evidence 3: **0000005a2e5686cc** is a 4-byte aligned address.
4. Decompile **libentry.so** and analyze the validity of the assembly code instructions.
  Evidence 4: The corresponding instruction is **DCD 0**, which is an invalid instruction without an allocated code.
  ```
  .text:0000000000092AEC      DCD 0
  ```
  Use the llvm-addr2line tool to locate the corresponding code location by referring [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  ```
  napi_value TriggerUndefinedInstruction(napi_env env, napi_callback_info info)
  {
  #if defined(__aarch64__)
      __asm__ __volatile__(".inst 0x00000000");   // AArch64 UDF #0
  #elif defined(__x86_64__) || defined(__i386__)
      __asm__ __volatile__(".word 0x0b0f");
  #endif
      return {};
  }
  ```

**Conclusion and summary**

An unallocated encoding instruction is inserted into the executed code. The sample code triggers the ILLOPC fault in this way.

**Handling suggestion**

Clear the invalid assembly instruction code.

#### Common Error-Prone Code Prevention Suggestions

1. Enable the build option CMAKE_C_FLAGS="-march=armv8-a" to lock the hardware architecture and compilation, and intercept the issue of mismatched instruction set architectures.
2. Perform static code analysis, disable inline assembly, and use NDK APIs to avoid embedding invalid instructions.
