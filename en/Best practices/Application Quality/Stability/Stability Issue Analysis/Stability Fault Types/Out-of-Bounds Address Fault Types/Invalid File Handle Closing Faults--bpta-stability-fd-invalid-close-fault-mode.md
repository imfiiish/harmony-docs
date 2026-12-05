---
title: "Invalid File Handle Closing Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-fd-invalid-close-fault-mode
fileName: bpta-stability-fd-invalid-close-fault-mode
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > Out-of-Bounds Address Fault Types"
updated: "2026-11-23 13:54:04"
---
# Invalid File Handle Closing Faults

#### Root Cause

A file descriptor (FD) is an integer identifier allocated by the operating system to a process for managing I/O resources. In a program, operations such as opening a file, creating a socket, or establishing a pipe generate a file descriptor. If incorrect operations such as repeated closing and mixing up of file descriptors and FILE* APIs occur, the file descriptor will be closed illegally. In a multi-thread environment, an invalid closing of a file descriptor may cause security risks such as data corruption, memory leaks, or file descriptor leaks.

#### Problem Analysis

The possible causes of invalid file handle closing are as follows:

1. double-close: The same file descriptor is closed twice. When the file descriptor is closed for the second time, the system may have reused the file descriptor. As a result, the file opened by another thread is closed by mistake.

Analysis process:

1. Determine the fault type: Determine the specific error type based on the content of **LastFatalMessage**. The common types of **LastFatalMessage** and their meanings are as follows:
  | LastFatalMessage | Description | Possible Cause |
  | --- | --- | --- |
  | attempted to close file descriptor <fd>, expected to be unowned, actually owned by <owner> | The FD is closed illegally. | The original **close()** function is executed for the FD with an owner, instead of the close API (such as **fclose()** or **fdsan_close_with_tag()**) corresponding to the non-owner. |
  | attempted to close file descriptor <fd>, expected to be owned by <owner>, actually unowned | The owner still attempts to close the FD after it is closed. | The FD has been closed or the owner tag has been cleared. If **fdsan_close_with_tag()** is used to close the FD again, a use-after-close or double-close error occurs. |
  | attempted to close file descriptor <fd>, expected to be owned by <owner1>, actually owned by <owner2> | The FD owner does not match. | The ownership of the FD has been taken over by another object. The current owner attempts to close the FD again. |
  | EBADF: close failed for fd <fd> with expected tag: <tag> | **fclose()** closes an invalid FD. | The FD corresponding to FILE* has been closed by the original **close()**. When **fclose()** attempts to close the FD again, the FD is invalid. |
  | failed to exchange ownership of file descriptor: fd <fd>, was owned by <owner>, was expected to be unowned | The FD already has an owner during exchange. | **fdsan_exchange_owner_tag()** is called to set a new tag for an FD that already has a tag. The FD is expected to have no owner, but it actually has an owner. |
  | failed to exchange ownership of file descriptor: fd <fd> is unowned, was expected to be owned by <owner> | The FD has no owner during exchange. | After the FD is closed, **fdsan_exchange_owner_tag()** is still called with the original owner tag. This is a use-after-close error. |
  | failed to exchange ownership of file descriptor: fd <fd>, was owned by <owner1>, was expected to be owned by <owner2> | The owner does not match during exchange. | The ownership of the FD has been taken over by another object. **fdsan_exchange_owner_tag()** is still called with the original owner tag. |
  In a multi-thread scenario, the owner information in the fdsan log may not correspond to the original owner of the FD. For example, after thread A closes an FD, the system may immediately assign the same FD number to thread B and bind a new owner tag to it. In this case, when thread A incorrectly closes the FD again, the actual owner displayed in the fdsan log may already be the owner tag of thread B.
  Therefore, you cannot directly determine the responsible party based on the owner information in the log. Instead, you need to comprehensively analyze the FD lifecycle, call stack, and usage of the FD by other modules.
2. Analyze the code: Use the llvm-addr2line tool to locate the specific service code line based on the call stack file and address offset. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344). Analyze the logic issues in the code based on the code context, and find the cause of abnormal use or FD release. If necessary, analyze multiple layers of the stack frame.
3. More logs: Reproduce the fault scene based on other information in the crash log file. In addition, refer to HiLog (HarmonyOS log system, which is used to collect system and app running logs) and kmsg (kernel message log, which is used to record running information on the kernel side) for comprehensive fault locating.

#### Keywords

Check whether the CppCrash or fdsan fault log contains the following keywords:

- DEBUG SIGNAL(FDSAN)
- LastFatalMessage
- SIGABRT

#### Case Analysis

In the following cases, **fdsan_error_level** is not set and the default **FDSAN_ERROR_LEVEL_WARN_ALWAYS** mode is used. In this mode, only fdsan alarm logs are generated, and the app does not crash.

To trigger a crash when an exception is detected, set **fdsan_error_level** to **FDSAN_ERROR_LEVEL_FATAL** by calling the **fdsan_set_error_level()** API. For details, see [Using fdsan](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fdsan).

#### Case: Handle Double-Close

**Symptom**

After the service code is called, DevEco Studio generates an alarm and an fdsan fault log.

**Problem analysis**

1. View the crash file content.
  Evidence 1: The abnormal handle usage of the process triggers fdsan detection and generates a fault log. **EBADF: close failed for fd 68 with expected tag: 0x01000059e724e2e8** indicates that the invalid FD is closed by the **fclose()** function.
  ```
  Reason:Signal:DEBUG SIGNAL(FDSAN)
  LastFatalMessage:EBADF: close failed for fd 68 with expected tag: 0x01000059e724e2e8
  ```
  Note 1: **LastFatalMessage** is the last fatal log generated during fdsan fault detection. For fdsan-related problems, it usually provides the cause type of abnormal FD usage, which is very helpful for locating such problems.
2. Analyze the crash stack. The stack frame in **ld-musl-aarch64.so.1** is a common process that triggers fdsan. You can skip this part and go to the service stack frame.
  Evidence 2: Frames #00 to #01 show the stack information of the fdsan proactive detection, indicating that fdsan detected an abnormal handle usage. The triggered function comes from the **anonymous entry** in frame #07 and is located in line 39 of the **xsan_fileHandleCloseillegally.ets** file. This function is called in **libentry.so**. After the **fclose()** function is executed, fdsan exception scanning is triggered, and a fault log is generated.
  ```
  Fault thread info:
  Tid:56492, Name:xample.dfx_test
  #00 pc 00000000001817d8 /system/lib/ld-musl-aarch64.so.1(fdsan_error+740)(7cf8b7b4510e12a63e6a3a479a770ae4)
  #01 pc 0000000000181ad8 /system/lib/ld-musl-aarch64.so.1(fdsan_close_with_tag+616)(7cf8b7b4510e12a63e6a3a479a770ae4)
  #02 pc 00000000001dbe2c /system/lib/ld-musl-aarch64.so.1(fclose+68)(7cf8b7b4510e12a63e6a3a479a770ae4)
  #03 pc 000000000008af3c /data/storage/el1/bundle/libs/arm64/libentry.so(5f8efa0006d1a4ae66229f5411364d2eecdedc1f)
  #04 pc 0000000000062674 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+236)(790355d8b83b7c804589de4d345e30e5)
  #05 pc 0000000000e86b98 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #06 pc 0000000000d29818 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0Imm8V8StwCopy+396)
  #07 at anonymous entry (entry/src/main/ets/pages/page_second/page_third_xsan/xsan_fileHandleCloseillegally.ets:39:30)
  ```
  Note 2: Generally, the standard library and system library are considered stable. Therefore, the service stack in the abnormal call stack is analyzed first.
3. Obtain the .so file with symbols corresponding to the problematic version, and use the llvm-addr2line tool to locate the line number and find the execution context. For details about how to use the llvm-addr2line tool, see [C++ Stack Trace Analysis Process](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-exception-stack-parsing-principle#section1735713501344).
  Generally, the usage is **llvm-addr2line -Cfie libentry.so 000000000008af3c**, which can locate the code line number. The **so** field indicates the version with a symbol.
  Evidence 3: Skip the call stacks of the C library and fdsan detection from top to bottom to find the stack that triggers fdsan scanning.
  Note 3: The FD is double-closed, triggering fdsan detection. The code is shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/oOME_tTdTkWCc2N1w0irgg/en-us_image_0000002795563936.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=52D1A365B139B08C30E04A46A42464EF54C3EBD4243D96ABF10C982ADE85FCE7)

**Conclusion and summary**

The handle is double-closed, triggering an fdsan fault.

**Handling suggestion**

1. Specify the owner: The one who applies for the handle is responsible for releasing it.
2. Standardize the handle release process: Do not repeatedly call close() on the same file handle in the same execution path. After the handle is released, update the handle status in a timely manner to avoid subsequent misoperations.
