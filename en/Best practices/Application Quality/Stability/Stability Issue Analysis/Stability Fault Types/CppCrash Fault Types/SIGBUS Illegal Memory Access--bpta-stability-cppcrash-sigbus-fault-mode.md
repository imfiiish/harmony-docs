---
title: "SIGBUS Illegal Memory Access"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-cppcrash-sigbus-fault-mode
fileName: bpta-stability-cppcrash-sigbus-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > CppCrash Fault Types"
updated: "2026-11-23 13:53:58"
---
# SIGBUS Illegal Memory Access

#### BUS_ADRALN: Unaligned Memory Address

#### Root Cause

**BUS_ADRALN** in **SIGBUS** indicates an unaligned memory address error, which occurs when an attempt is made to access an unaligned memory address. For example, a non-even address of a 4-byte integer is accessed.

#### Problem Analysis

The possible causes are as follows:

1. Unaligned structs: Using #pragma pack or manual offset causes members to be unaligned.
2. Forced pointer type conversion: Converting char* to int* or other types causes the access address to not meet alignment requirements.

Analysis process:

1. Confirm the type: Check that the signal is **SIGBUS** and the error code is **BUS_ADRALN**.
2. Call stack analysis: Use the llvm-addr2line tool to locate the code that accesses the unaligned address by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
3. Code analysis: Check the pointer type conversion, struct definition, and memory allocation mode to determine whether there is unaligned access.
4. More logs: View the complete crash log file (FatalLog) or use the FatalLog viewing function in DevEco Studio, and further check the issue based on the register and memory mapping.

#### Keywords

Check whether the follow CppCrash fault log contains the following keywords:

- SIGBUS
- BUS_ADRALN

#### Case Analysis

**Case 1: Construct a BUS_ADRALN fault**

**Symptom**

After the service code is called, the app crashes and exits, and a CppCrash fault log is generated.

**Problem analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1:
  ```
  Reason:Signal:SIGBUS(BUS_ADRALN)@0x0000007f5158a251 
  Fault thread info:
  Tid:7875, Name:ppcrashanalysis
  #00 pc 0000000000028950 /data/storage/el1/bundle/libs/arm64/libentry.so(TestSigBusADRALN001(napi_env__*, napi_callback_info__*)+24)(9292a79a3a85a8e682ac2c774db1d42ff07d1ac4)
  #01 pc 0000000000062570 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+236)(f017508e01b34e04b48d6447935ffa37)
  #02 pc 0000000000e86b98 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  ...
  ```
  Note 1: When the 0x0000007f5158a251 address is accessed, the **SIGBUS(BUS_ADRALN)** exception is triggered. The address cannot be exactly divided by 4.
2. Analyze the crash stack. Frame **#00** is the call stack frame that triggers the memory access error.
  Evidence 2: Check the stack information of **Fault thread info** in the CppCrash fault log.
  ```
  Fault thread info:
  Tid:7875, Name:ppcrashanalysis
  #00 pc 0000000000028950 /data/storage/el1/bundle/libs/arm64/libentry.so(TestSigBusADRALN001(napi_env__*, napi_callback_info__*)+24)(9292a79a3a85a8e682ac2c774db1d42ff07d1ac4)
  ...
  ```
  Note 2: The BUS_ADRALN exception is triggered in line **#00** of the code.
3. Search for the context. In DevEco Studio, click the frame to go to the code where the crash occurs. Check the pointer type conversion, struct definition, and memory allocation mode to determine whether there is unaligned access.
  Note 3: Skip the call stack of the C library from top to bottom, find the call stack (#03-layer call stack) that calls the **abort** function, and analyze the call stack based on **LastFatalMessage**.
  ```
  #if defined(__aarch64__)
      asm volatile(
          "mov x0, sp\n"
          "orr x0, x0, #0x1\n"
          "mov sp, x0\n"
          "str x0, [sp]\n"
          : : : "x0", "sp", "memory"
      );
  #endif
  ```
  Note 3:
  AArch64 ABI requirements: The stack pointer must be 16-byte aligned. This is a mandatory requirement of the hardware and ABI.
  orr x0, x0, #0x1: The alignment is manually damaged, and the least significant bit is set to 1.
  mov sp, x0: An invalid stack pointer is set.
  str x0, [sp]: An attempt is made to access an unaligned address, directly triggering SIGBUS (BUS_ADRALN).

**Case 2: An abnormal function address triggers BUS_ADRALN**

**Symptom**

After the service code is called, the app crashes and exits, and a CppCrash fault log is generated.

**Problem analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1:
  ```
  Reason:Signal:SIGBUS(BUS_ADRALN)@0x0000005ac3b0a96e 
  Fault thread info:
  Tid:8001, Name:ppcrashanalysis
  #00 pc 000000000000b96e /data/storage/el1/bundle/libs/arm64/libentry.so(9292a79a3a85a8e682ac2c774db1d42ff07d1ac4)
  #01 pc 000000000002898c /data/storage/el1/bundle/libs/arm64/libentry.so(TestSigBusADRALN002(napi_env__*, napi_callback_info__*)+32)(9292a79a3a85a8e682ac2c774db1d42ff07d1ac4)
  #02 pc 0000000000062570 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+236)(f017508e01b34e04b48d6447935ffa37)
  #03 pc 0000000000e86b98 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  ...
  ```
  Note 1: **Reason:Signal:SIGBUS(BUS_ADRALN)@0x0000005ac3b0a96e** shows that the address is not aligned.
2. Find the abnormal function. The **#00** stack frame is not mapped to valid code. Continue to analyze the **#01** stack frame.
  Evidence 2: The code in line 9 is abnormal.
  ```
  napi_value TestSigBusADRALN002(napi_env env, napi_callback_info info)
  {
      void *funcAddr = static_cast<void*>(GetName());
      reinterpret_cast<void(*)()>(funcAddr)();
      return {};
  }
  ```
  Note 2: The low address of **funcAddr** is abnormal.
3. Continue to analyze the cause of the **funcAddr** exception.
  Evidence 3:
  ```
  char* GetName()
  {
      return "testname";
  }
  ```
  Analyze the memory near **0x0000005ac3b0a96e** based on the crash address.
  ```
  x0(/data/storage/el1/bundle/libs/arm64/libentry.so):
      0000005ac3b0a958 3264003564007325   "%s\05d\0d2"
      0000005ac3b0a960 696c003832640034   "4\0d28\0li"
      0000005ac3b0a968 6574006f732e4262   "bB.so\0te"
      0000005ac3b0a970 5400656d616e7473   "stname\0T"
      0000005ac3b0a978 7341726567676972   "riggerAs"
  ```
  Note 3: **0x0000005ac3b0a96e** contains common characters and cannot be executed by the code at that time. The **GetName** calling method is abnormal, triggering the exception.

#### Common Error-Prone Code Prevention Suggestions

For crashes caused by **BUS_ADRALN**, refer to [Stability Coding Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-coding-standard) and use passing criteria to reduce the system failure rate.

#### BUS_OBJERR: Invalid Object Access

#### Root Cause

The root cause of a native crash of the **SIGBUS BUS_OBJERR** type is that an unrecoverable hardware or logic error occurs on the underlying physical object (such as a file) on which the memory area accessed by the program depends.

#### Problem Analysis

The possible causes of the **SIGBUS BUS_OBJERR** crash are as follows:

1. Memory mapping file truncation: The file is mapped by mmap and then truncated by other processes (ftruncate). As a result, this error is triggered when the part that exceeds the new size of the file in the mapping area is accessed. The virtual address of the process still exists, but the file content that supports it has disappeared. The operating system needs to use BUS_OBJERR to distinguish this error from common invalid memory access.
2. Memory-mapped I/O (MMIO) error: If the hardware register is directly accessed in an improper manner (for example, reading an unready status register), the hardware bus rejects the access and triggers an exception.
3. System resource limitation: When the kernel handles a page fault, it may send a BUS_OBJERR signal to the process due to resource limitations.

Analysis process:

1. Confirm the type: First, check whether the crash signal is **SIGBUS** and whether **si_code** is **BUS_OBJERR**. This directly indicates the nature of the problem. Focus on the fault address (**fault addr**) and the code location (**backtrace**) that causes the crash. This is the physical starting point for locating the problem.
2. Call stack analysis: Locate the call stack of the abnormal memory access, and then go to the service code stack frame based on the stack frame crash file name to view the crashed function.
3. Code analysis: Use the llvm-addr2line tool to locate the specific service code line based on the call stack file and address offset. For details, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the possible logic issues based on the code context. Perform reverse analysis from the crash point to determine the source of the data, whether mmap mapping is involved, and whether the corresponding file is concurrently modified.
4. More logs: Reproduce more fault scene information based on other information in the crash log file and HiLog logs, and locate the fault.

#### Keywords

Check whether the CppCrash fault log contains the following keywords:

- SIGBUS
- BUS_OBJERR

#### Case Analysis

**Case 1: Out-of-bounds mmap access**

**Symptom**

After the service code is called, the app exits and a crash file is generated.

**Problem analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1:
  ```
  Device info:HUAWEI Mate 70 Pro
  Build info:PLR-AL00 6.1.0.120(C00E1R4P3log)
  DeviceDebuggable:Yes
  Fingerprint:b4b232eaa561c8dcc644e72822f5059204b73f62e1f01dd35b594da542634c8c
  Module name:com.huawei.cppcrashanalysis
  ReleaseType:debug
  CpuAbi:arm64-v8a
  Version:1.0.1
  VersionCode:1000000
  IsSystemApp:No
  PreInstalled:No
  Foreground:Yes
  Page switch history:
    16:37:54.932 /page_second/page_third_cppcrash/cppcrash_sigbus
    16:37:53.152 /pages/page_first/first_cppcrash_page
    16:37:43.967 :enters foreground
  Timestamp:2026-05-21 16:38:00.570
  Pid:46522
  Uid:20020208
  Process name:com.example.dfx_test
  Process life time:18s
  Process Memory(kB): 200232(Rss)
  Device Memory(kB): Total 15834760, Free 3808892, Available 8742912
  Reason:Signal:SIGBUS(BUS_OBJERR)@0x0000005a42159400 
  Fault thread info:
  Tid:46522, Name:ppcrashanalysis
  #00 pc 00000000000f2f5c /data/storage/el1/bundle/libs/arm64/libentry.so(AccessMmapOverFlow()+408)(abb4b46e70f623a009bd903f7972ff26d4d14792)
  #01 pc 00000000000f2fe4 /data/storage/el1/bundle/libs/arm64/libentry.so(AccessMmapOverFlow(napi_env__*, napi_callback_info__*)+36)(abb4b46e70f623a009bd903f7972ff26d4d14792)
  #02 pc 0000000000067c90 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+288)(76bc1ed675edcc5f429a976d6c9b955d)
  #03 pc 0000000000e179f4 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #04 pc 000000000046b900 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0Imm8V8StwCopy+392)
  #05 at anonymous entry (entry/src/main/ets/pages/page_second/page_third_cppcrash/cppcrash_sigbus.ets:294:30)
  #06 pc 00000000002bee54 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::EcmaInterpreter::Execute(panda::ecmascript::EcmaRuntimeCallInfo*)+792)(f19df1a297a455d12a50e6564a6290c3)
  #07 pc 000000000020a994 /system/lib64/platformsdk/libark_jsruntime.so(panda::FunctionRef::Call(panda::ecmascript::EcmaVM const*, panda::Local<panda::JSValueRef>, panda::Local<panda::JSValueRef> const*, int)+596)(f19df1a297a455d12a50e6564a6290c3)
  #08 pc 0000000000b4ae10 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsiFunction::Call(OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>, int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*) const+404)(0f68c2705d33c62458011ef00d0c3567)
  #09 pc 0000000000aadeec /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsFunctionBase::ExecuteJS(int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*)+456)(0f68c2705d33c62458011ef00d0c3567)
  #10 pc 0000000001259130 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsClickFunction::Execute(OHOS::Ace::GestureEvent&)+3988)(0f68c2705d33c62458011ef00d0c3567)
  Registers:
  x0:0000000000000000 x1:0000000000001000 x2:0000000000001000 x3:0000000000000001
  x4:0000000000000045 x5:0000000000000000 x6:000000000000000d x7:00000000000001bc
  x8:0000000000000058 x9:0000005a42159400 x10:0000000000000000 x11:0000007f01cffb60
  x12:0000007f01cffaf0 x13:0000007f01cffb20 x14:000000000000000a x15:00000000ffffffff
  x16:0000005a6e8a2958 x17:00000059ba569da4 x18:0000000000000001 x19:0000005a5a7ed000
  x20:0000005a5a797500 x21:0000007f01d00ec0 x22:0000005a6e7f2fc0 x23:0000000000000000
  x24:0000000000000122 x25:0000005a48a5e1b0 x26:0000007f01d00cb0 x27:00000059ba87df90
  x28:0000005a43f9f698 x29:0000007f01d00bb0
  lr:0000005a6e7f2f08 sp:0000007f01cffb60 pc:0000005a6e7f2f5c
  pstate:0000000060001000 esr:0000000092000047
  ```
  Note 1: As shown in the preceding figure, the crash type in the **Reason** field is **Signal:SIGBUS(BUS_OBJERR)@0x0000005a42159400**. The following is the address where an access error occurs.
2. Analyze the crash stack.
  Evidence 2:
  ```
  Fault thread info:
  Tid:46522, Name:ppcrashanalysis
  #00 pc 00000000000f2f5c /data/storage/el1/bundle/libs/arm64/libentry.so(AccessMmapOverFlow()+408)(abb4b46e70f623a009bd903f7972ff26d4d14792) --> Service stack frame, where the access error occurs
  #01 pc 00000000000f2fe4 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerStackAlignObjerr(napi_env__*, napi_callback_info__*)+36)(abb4b46e70f623a009bd903f7972ff26d4d14792)
  #02 pc 0000000000067c90 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+288)(76bc1ed675edcc5f429a976d6c9b955d)
  #03 pc 0000000000e179f4 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #04 pc 000000000046b900 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0Imm8V8StwCopy+392)
  #05 at anonymous entry (entry/src/main/ets/pages/page_second/page_third_cppcrash/cppcrash_sigbus.ets:294:30)
  ...
  ```
  Note 2: Generally, the standard library and system .so library are considered stable. Therefore, the service call stack in the crash stack frame is analyzed first.
3. Find the context.
  Use the llvm-addr2line tool to locate the line number by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Generally, the command is **llvm-addr2line -Cfie libentry.so 00000000000f2f5c**, where .so is the signed version.
  Evidence 3: Skip the call stack of the C library from top to bottom, and find the call stack where the memory access error occurs (call stack at layer **#01**).
  ```
  napi_value AccessMmapOverFlow(napi_env env, napi_callback_info info)
  {
      const char* fileName = "/data/storage/el2/log/sigbustest";
      size_t mapSize = 4096 * 2;
      size_t truncateSize = 4096;
      
      // 1. Create and fill a file (O_SYNC reduces cache latency)
      int fd = open(fileName, O_RDWR | O_CREAT | O_TRUNC | O_SYNC, 0666); // 0666 : -rw-rw-rw-
      if (fd < 0) {
          perror("open failed.");
          return nullptr;
      }
      
      // Write real data to the file (ensure the file has content)
      char buf[4096] = { static_cast<char>(0xAA) };
      if (write(fd, buf, mapSize) != static_cast<ssize_t>(mapSize)) {
          perror("write failed.");
          close(fd);
          return nullptr;
      }
      
      // 2. Map the entire file.
      void* addr = mmap(nullptr, mapSize, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
      if (addr == nullptr) {
          perror("mmap failed.");
          close(fd);
          return nullptr;
      }
      
      // 3. Truncate file (reduce)
      if (ftruncate(fd, truncateSize)) {
          perror("ftruncate failed.");
          munmap(addr, mapSize);
          close(fd);
          return nullptr;
      }
      
      // 4. Accessing the truncated area (offset 5120 > truncateSize = 4096)
      volatile char* fault = static_cast<volatile char *>(addr) + 5120;
      *fault = 'X';
      
      munmap(addr, mapSize);
      close(fd);
      return nullptr;
  }
  ```
  Note 3: You can directly locate the accessed variable and check its access validity.
4. Confirm the fault address, calculate the access offset, and check the file status. In the preceding case, the file is truncated, causing the file size to be smaller than the mapped size. When the actual access exceeds the offset of the file size, a crash occurs.

**Conclusion and summary**

In this case, the file is truncated, causing the file size to be smaller than the mapped size. When the actual access exceeds the offset of the file size, a crash occurs.

**Handling suggestion**

Ensure that the accessed offset address is valid during file read/write operations.

**Case 2: A crash is triggered because the memory read/write validity is not checked**

**Symptom**

A multi-thread log cache service uses a memory-mapped file as the underlying storage. Thread A (write thread) continuously appends log records to the end area of the mapping file. Thread B (maintenance thread) periodically truncates and cleans the file by deleting expired old logs (that is, reducing the file size).

After the service code is called, the app exits and a crash file is generated.

**Problem analysis**

1. View the crash file content.
  When DevEco Studio is successfully connected to a phone, you can open the log window, find the FaultLog option, and click it to view the crash logs.
  Evidence 1:
  ```
  Device info:HUAWEI Mate 70 Pro
  Build info:PLR-AL00 6.1.0.120(C00E1R4P3log)
  DeviceDebuggable:Yes
  Fingerprint:3f2b26e9e0955381b6b57d82f8ba6e1a403d4f59f85721f86b3ec6ef90ab9605
  Module name:com.huawei.cppcrashanalysis
  ReleaseType:debug
  CpuAbi:arm64-v8a
  Version:1.0.1
  VersionCode:1000000
  IsSystemApp:No
  PreInstalled:No
  Foreground:Yes
  Page switch history:
    20:03:47.177 /page_second/page_third_cppcrash/cppcrash_sigbus
    20:03:44.997 /pages/page_first/first_cppcrash_page
    20:03:42.708 :enters foreground
    20:03:41.019 :leaves foreground
    20:03:40.769 :enters foreground
  Timestamp:2026-05-21 20:03:49.322
  Pid:12877
  Uid:20020208
  Process name:com.example.dfx_test
  Process life time:10s
  Process Memory(kB): 196825(Rss)
  Device Memory(kB): Total 15834760, Free 3105120, Available 8151040
  Reason:Signal:SIGBUS(BUS_OBJERR)@0x0000005a420d3400 
  Fault thread info:
  Tid:13805, Name:ppcrashanalysis
  #00 pc 00000000001005f0 /data/storage/el1/bundle/libs/arm64/libentry.so(6d07e50b6b7cb781f587f7587a4b658b5fe2576d)
  #01 pc 0000000000100548 /data/storage/el1/bundle/libs/arm64/libentry.so(6d07e50b6b7cb781f587f7587a4b658b5fe2576d)
  #02 pc 0000000000100524 /data/storage/el1/bundle/libs/arm64/libentry.so(6d07e50b6b7cb781f587f7587a4b658b5fe2576d)
  #03 pc 00000000001002fc /data/storage/el1/bundle/libs/arm64/libentry.so(6d07e50b6b7cb781f587f7587a4b658b5fe2576d)
  #04 pc 00000000001de794 /system/lib/ld-musl-aarch64.so.1(start+240)(6416fe50fbbb03147eb5a67ffee3f4e4)
  Registers:
  x0:0000000000000000 x1:0000000000000046 x2:0000000000000001 x3:00000059ba3abec3
  x4:0000000000000000 x5:0000000000000000 x6:0000000030383331 x7:3a6b636174735f6c
  x8:0000000000000042 x9:0000005a420d3400 x10:0000000000000000 x11:ffffffffffffffd8
  x12:0000005a6f768720 x13:00000059ba3b0453 x14:0000000000000000 x15:00000059ba3e8e58
  x16:0000005a6e423a20 x17:00000059ba4ebf90 x18:0000000000000001 x19:0000005a6f768910
  x20:0000005a6f768900 x21:00000059ba871000 x22:0000000000000000 x23:0000005a6f666000
  x24:0000005a6f768940 x25:0000005a6f768920 x26:0000005a6f768910 x27:0000005a6f768900
  x28:00000059ba592918 x29:0000005a6f768840
  lr:0000005a6e3805d4 sp:0000005a6f768810 pc:0000005a6e3805f0
  pstate:0000000000001000 esr:0000000092000047
  Other thread info:
  Tid:12877, Name:ppcrashanalysis
  #00 pc 00000000001df0c4 /system/lib/ld-musl-aarch64.so.1(pthread_join+136)(6416fe50fbbb03147eb5a67ffee3f4e4)
  #01 pc 00000000000d3d34 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(std::__n1::thread::join()+28)(d2aeda5d2b106eca7953ec5f8909f164a1df0abb)
  #02 pc 00000000000f3804 /data/storage/el1/bundle/libs/arm64/libentry.so(AccessMemWithoutCheck(napi_env__*, napi_callback_info__*)+212)(6d07e50b6b7cb781f587f7587a4b658b5fe2576d)
  #04 pc 0000000000067c90 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+288)(76bc1ed675edcc5f429a976d6c9b955d)
  ...
  ```
  Note 1: As shown in the preceding figure, the crash type in the **Reason** field is **Signal:SIGBUS(BUS_OBJERR)@0x0000005a420d3400**. The following is the address where an access error occurs.
2. Analyze the crash stack.
  Evidence 2:
  ```
  Fault thread info:
  Tid:13805, Name:ppcrashanalysis
  #00 pc 00000000001005f0 /data/storage/el1/bundle/libs/arm64/libentry.so(6d07e50b6b7cb781f587f7587a4b658b5fe2576d) --> Service stack frame, where the access error occurs
  #01 pc 0000000000100548 /data/storage/el1/bundle/libs/arm64/libentry.so(6d07e50b6b7cb781f587f7587a4b658b5fe2576d)
  #02 pc 0000000000100524 /data/storage/el1/bundle/libs/arm64/libentry.so(6d07e50b6b7cb781f587f7587a4b658b5fe2576d)
  #03 pc 00000000001002fc /data/storage/el1/bundle/libs/arm64/libentry.so(6d07e50b6b7cb781f587f7587a4b658b5fe2576d)
  #04 pc 00000000001de794 /system/lib/ld-musl-aarch64.so.1(start+240)(6416fe50fbbb03147eb5a67ffee3f4e4)
  ```
  Note 2: Generally, the standard library and system .so library are considered stable. Therefore, the service call stack in the crash stack frame is analyzed first.
3. Find the context.
  Use the llvm-addr2line tool to locate the line number by referring to [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Generally, the command is **llvm-addr2line -Cfie libentry.so 000000000001005f0**, where .so is the signed version.
  Evidence 3: Skip the call stack of the C library from top to bottom and find the call stack where the memory access error occurs, which corresponds to the call stack at layer **#00**.
  ```
  napi_value AccessMemWithoutCheck(napi_env env, napi_callback_info info)
  {
      const char* fileName = "/data/storage/el2/log/sigbustest";
      size_t mapSize = 4096 * 2;
      size_t truncateSize = 4096;
      
      // 1. Create and fill a file (O_SYNC reduces cache latency)
      int fd = open(fileName, O_RDWR | O_CREAT | O_TRUNC | O_SYNC, 0666); // 0666 : -rw-rw-rw-
      if (fd < 0) {
          perror("open failed.");
          return nullptr;
      }
      ftruncate(fd, mapSize);
      close(fd);
      
      // Thread A: simulate log writing thread.
      std::thread writer([=] () {
          int fd = open(fileName, O_RDWR);
          char* addr = (char *)mmap(nullptr, mapSize, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
          close(fd);
          volatile char* logArea = addr;
          // Service meaning: Continuously write data to the position with the offset 5120
          // (simulating the addition of a new log).
          while (true) {
              logArea[5120] = 0x42; // 5120 : offset of writing log marker, where the crash occurs
          }
          munmap(addr, mapSize);
      });
      
      // Thread B: simulate the log clearing thread and continuously truncates the file to tuncated size.
      std::thread cleaner([=] () {
          while (true) {
              int fd = open(fileName, O_RDWR);
              ftruncate(fd, truncateSize);
              close(fd);
          }
      });
      
      writer.join();
      cleaner.join();
      return nullptr;
  }
  ```
  Note 3: You can directly locate the accessed variable and check its access validity.
4. Check the access validity. Generally, you need to confirm the fault address, calculate the access offset, and then check the file status. In the preceding case, the file is truncated, causing the file size to be smaller than the mapped size. When the actual access exceeds the offset of the file size, a crash occurs.

**Conclusion and summary**

No synchronization is performed between the two threads. When the write thread still attempts to write data to the originally valid but truncated address after the file is truncated, a **SIGBUS BUS_OBJERR** crash occurs.

**Handling suggestion**

Use a global **std::mutex** for protection:

- Write thread: Lock the thread before accessing the mapped memory (especially the area near the end of the mapping), and unlock it after the access is complete.
- Cleanup thread: Lock the thread before executing ftruncate to truncate the file, and unlock it after the truncation is complete.

In this way, when the file is being truncated, the write thread is blocked and does not access the invalid address. Conversely, when the write thread is using the mapped area, the truncation operation cannot be performed, preventing the file size from changing during access.

Note: The size of the mmap mapping is fixed. If the file is truncated to a size smaller than the original mapping, ensure that the write offset does not exceed the actual size of the current file during subsequent locked access. (Boundary check will also be added to the fix as the second layer of protection.)

```
std::mutex g_fileMutex;
std::atomic<bool> g_running(true);

napi_value AccessMemWithCheck(napi_env env, napi_callback_info info)
{
    const char* fileName = "/data/storage/el2/log/sigbustest";
    size_t mapSize = 4096 * 2;
    size_t truncateSize = 4096;
    size_t safeOffset = 5120;
    
    // 1. Create and fill a file (O_SYNC reduces cache latency)
    int fd = open(fileName, O_RDWR | O_CREAT | O_TRUNC | O_SYNC, 0666); // 0666 : -rw-rw-rw-
    if (fd < 0) {
        perror("open failed.");
        return nullptr;
    }
    ftruncate(fd, mapSize);
    close(fd);
    
    // Thread A: simulate log writing thread.
    std::thread writer([=] () {
        int fd = open(fileName, O_RDWR);
        char* addr = (char *)mmap(nullptr, mapSize, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
        close(fd);
        volatile char* logArea = addr;
        // Service meaning: Continuously write data to the position with the offset 5120
        // (simulating the addition of a new log).
        while (g_running.load()) {
            // 1. lock
            std::lock_guard<std::mutex> lock(g_fileMutex);
            // 2. get file size
            struct stat st;
            fstat(fd, &st);
            if (safeOffset < truncateSize) {
                logArea[safeOffset] = 0x42;
            } else {
                std::cerr << "Offset out of range after truncation, skip write." << std::endl;
            }
        }
        munmap(addr, mapSize);
    });
    
    // Thread B: simulate the log clearing thread and continuously truncates the file to truncated size.
    std::thread cleaner([=] () {
        while (g_running.load()) {
            std::lock_guard<std::mutex> lock(g_fileMutex);
            int fd = open(fileName, O_RDWR);
            ftruncate(fd, truncateSize);
            close(fd);
        }
    });
    
    writer.join();
    cleaner.join();
    return nullptr;
}
```

#### Common Error-Prone Code Prevention Suggestions

**Length verification is required for file access and operations**

1. Check the file size and restrict the access scope.

```
int CorrectMmapUsage()
{
    const char* filePath = "/tmp/correct_mmap_test";
    int fd = open(filePath, O_RDWR | O_CREAT | O_TRUNC, 0644); // 0644 : -rw-r--r--
    if (fd < 0) {
        std::cout << "Open failed, errno: " << errno << std::endl;
        return -1;
    }
    
    // set file size
    size_t fileSize = 1024;
    if (ftruncate(fd, fileSize) != 0) {
        std::cout << "ftruncate failed, errno: " << errno << std::endl;
        close(fd);
        return -1;
    }
    
    // get file size actually (double check)
    struct stat st;
    if (fstat(fd, &st) != 0) {
        std::cout << "fstat failed, errno: " << errno << std::endl;
        close(fd);
        return -1;
    }
    fileSize = st.st_size;
    
    // The mapped area dose not exceed the file size.
    size_t mapSize = fileSize;
    void* mapped = mmap(nullptr, mapSize, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    close(fd);
    
    if (mapped == MAP_FAILED) {
        std::cout << "mmap failed, errno: " << errno << std::endl;
        return -1;
    }
    
    // Checking whether the access offset is valid before the access.
    size_t accessOffset = 100;
    if (accessOffset < fileSize) {
        volatile char* ptr = static_cast<volatile char *>(mapped) + accessOffset;
        *ptr = 'x';
        std::cout << "write success at offset: " << accessOffset << std::endl;
    } else {
        std::cout << "Access offset " << accessOffset << " exceeds file size " << fileSize << std::endl;
    }
    
    munmap(mapped, mapSize);
    return 0;
}
```

2. Encapsulate secure mmap access.

```
class SafeMmap {
public:
    SafeMmap() : mapped_(MAP_FAILED), size_(0), fd_(-1) {}
    ~SafeMmap()
    {
        if (mapped_ != MAP_FAILED) {
            munmap(mapped_, size_);
        }
        if (fd_ > 0) {
            close(fd_);
        }
    }
    
    bool Open(const char* filePath, size_t expectedSize = 0)
    {
        fd_ = open(filePath, O_RDWR | O_CREAT, 0644); // 0644 : -rw-r--r--
        if (fd_ < 0) {
            return false;
        }
        
        if (expectedSize > 0) {
            if (ftruncate(fd_, expectedSize) != 0) {
                close(fd_);
                fd_ = -1;
                return false;
            }
            size_ = expectedSize;
        } else {
            struct stat st;
            if (fstat(fd_, &st) != 0) {
                close(fd_);
                fd_ = -1;
                return false;
            }
            size_ = st.st_size;
        }
        
        mapped_ = mmap(nullptr, size_, PROT_READ | PROT_WRITE, MAP_SHARED, fd_, 0);
        if (mapped_ == MAP_FAILED) {
            close(fd_);
            fd_ = -1;
            size_ = 0;
            return false;
        }
        
        return true;
    }
    
    bool Write(size_t offset, const void* data, size_t len)
    {
        if (offset + len > size_) {
            return false;
        }
        
        if (memcpy_s(static_cast<char *>(mapped_) + offset, size_ - offset, data, len) != EOK) {
            return false;
        }
        
        return true;
    }
    
    bool Read(size_t offset, void* data, size_t len)
    {
        if (offset + len > size_) {
            return false;
        }
        
        if (memcpy_s(data, len, static_cast<char *>(mapped_) + offset, len) != EOK) {
            return false;
        }
        
        return true;
    }
    
private:
    void* mapped_;
    size_t size_;
    int fd_;
};
```

**Lock protection is required for file operations in concurrency scenarios**

Use file locks for secure concurrent access.

```
int MmapWithFileLock()
{
    const char* filePath = "/tmp/locked_mmap_test";
    int fd = open(filePath, O_RDWR | O_CREAT, 0644); // 0644 : -rw-r--r--
    if (fd < 0) {
        return -1;
    }
    
    // Obtain file lock (write lock)
    struct flock fl;
    (void)memset_s(&fl, sizeof(flock), 0, sizeof(flock));
    fl.l_type = F_WRLCK;
    fl.l_whence = SEEK_SET;
    fl.l_start = 0;
    fl.l_len = 0;
    
    if (fcntl(fd, F_SETLK, &fl) == -1) {
        std::cout << "Failed to acquire file lock, errno : " << errno << std::endl;
        close(fd);
        return -1;
    }
    
    // set file size
    size_t fileSize = 4096;
    if (ftruncate(fd, fileSize) != 0) {
        std::cout << "ftruncate failed" << std::endl;
        close(fd);
        return -1;
    }
    
    // map file
    void* mapped = mmap(nullptr, fileSize, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (mapped == MAP_FAILED) {
        std::cout << "mmap failed" << std::endl;
        close(fd);
        return -1;
    }
    
    // Using mapped memory
    volatile char* ptr = static_cast<volatile char*>(mapped);
    ptr[100] = 'x'; // 100 :specific index
    
    std::cout << "File is locked, safe to use mmap" << std::endl;
    
    munmap(mapped, fileSize);
    
    // release flock
    fl.l_type = F_UNLCK;
    fcntl(fd, F_SETLK, &fl);
    
    close(fd);
    return 0;
}
```
