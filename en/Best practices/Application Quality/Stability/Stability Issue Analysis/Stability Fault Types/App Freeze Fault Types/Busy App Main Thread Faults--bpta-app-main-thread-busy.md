---
title: "Busy App Main Thread Faults"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-app-main-thread-busy
fileName: bpta-app-main-thread-busy
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > App Freeze Fault Types"
updated: "2026-11-23 13:53:55"
---
# Busy App Main Thread Faults

#### Introduction

This topic describes how to locate the app freeze (AppFreeze) issue caused by a busy main thread. According to the analysis of the main thread stack in the app freeze fault log, the root causes of the app freeze fault caused by a busy main thread are as follows:

- Frequent lock waiting
- Frequent Binder API calls
- Frequent I/O operations
- Frequent UI operations
- Frequent execution of specific services
- Time-consuming operations

For details about the AppFreeze detection principles and logs, see [Application Freeze Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines).

#### Determining the Problem Type

For an AppFreeze problem, you can check whether it is caused by the busy main thread based on the AppFreeze logs and enhanced logs.

- Determination based on AppFreeze logs

Check whether the main thread stacks of the alarm and freeze events are consistent. The two events include **THREAD_BLOCK_3S** and **THREAD_BLOCK_6S**, **THREAD_BLOCK_3S** and **APP_INPUT_BLOCK**, and **LIFECYCLE_HALF_TIMEOUT** and **LIFECYCLE_TIMEOUT**. If the stacks are inconsistent, the app freezes because the main thread is busy.

- Determination based on AppFreeze logs and enhanced logs

Check whether the main thread stack in the AppFreeze log is consistent with the main thread sampling stack in the enhanced log. If they are inconsistent, the main thread is busy.

#### Root Causes

#### Frequent lock waiting

**Description**

The main thread of the app waits for locks consecutively multiple times, resulting in a cumulative long duration that causes the main thread to be busy.

**Problem analysis**

1. Analyze the main thread sampling stacks in the enhanced logs based on the root causes of the blocking type.
2. The root cause with the highest possibility is lock waiting.
3. Obtain the app services from the main thread sampling stack of the lock waiting.

**Keywords**

Check whether the shared library and symbol at the top of the main thread sampling stack in the enhanced log match the following keywords:

Shared library:

ld-musl-aarch64.so.1

Symbol:

- __timedwait_cp
- pthread_join

**Case analysis**

**Case: The main thread is busy due to cyclic lock resource contention of the child thread**

**Symptom**

After a user triggers service code calling, the app does not respond. After a period of time, the app exits and an app freeze log file is generated.

**Problem analysis**

1. Check the main thread stacks of **THREAD_BLOCK_3S** and **THREAD_BLOCK_6S** in AppFreeze and confirm that they are inconsistent.
  Evidence 1: key stack frames of the main thread stack
  **THREAD_BLOCK_3S**:
  ```
  Tid:58244, Name:pfreezeanalysis
  state=R, utime=597, stime=24, priority=-54, nice=-10, clk=100
  #00 pc 00000000000018a4 [shmm](__kernel_gettimeofday+68)
  #01 pc 00000000001fdfac /system/lib/ld-musl-aarch64.so.1(gettimeofday+52)(0fd6c257b7c8566c76aa08c474be61aa)
  #02 pc 0000000000240024 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::JSDate::Now()+40)(a0191e40080d8d657554ee4036a515b0)
  #03 pc 0000000000e8b488 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #04 pc 000000000047dd94 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0Imm8V8StwCopy+396)
  #05 at triggerFrequentLockWait entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:103:15)
  ```
  **THREAD_BLOCK_6S**:
  ```
  Tid:58244, Name:pfreezeanalysis
  state=S, utime=741, stime=24, priority=-54, nice=-10, clk=100
  #00 pc 00000000001f6bf8 /system/lib/ld-musl-aarch64.so.1(pthread_join+132)(0fd6c257b7c8566c76aa08c474be61aa)
  #01 pc 00000000000d3d34 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(std::__n1::thread::join()+28)(d6ecfba39e9497d96d44a304084a03488c99ebb0)
  #02 pc 00000000000be8fc /data/storage/el1/bundle/libs/arm64/libentry.so(WaitThread(napi_env__*, napi_callback_info__*)+400)(6264c42063cc3206ff41b971f2f20e61257fba21)
  #03 pc 000000000005f6b8 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(cbac5c2cdec75704b84a9ddba0333eb9)
  #04 pc 0000000000e8b488 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #05 pc 000000000047dd94 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0Imm8V8StwCopy+396)
  #06 at triggerFrequentLockWait entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:110:12)
  ```
  If the main thread stacks are inconsistent, the main thread is not blocked but is busy. You need to view the main thread stack slices at more time points in the enhanced logs to determine the cause of the busy state.
2. View the main thread sampling stacks in the enhanced logs.
  Evidence 2: key stack frames that appear most frequently in the main thread sampling stack
  ```
  #00 pc 00000000001f6bf4 /system/lib/ld-musl-aarch64.so.1(pthread_join+128)(0fd6c257b7c8566c76aa08c474be61aa)
  #01 pc 00000000000d3d34 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(std::__n1::thread::join()+28)(d6ecfba39e9497d96d44a304084a03488c99ebb0)
  #02 pc 00000000000be8fc /data/storage/el1/bundle/libs/arm64/libentry.so(WaitThread(napi_env__*, napi_callback_info__*)+400)(6264c42063cc3206ff41b971f2f20e61257fba21)
  #03 pc 000000000005f6b8 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(cbac5c2cdec75704b84a9ddba0333eb9)
  #04 pc 0000000000e8b488 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #05 pc 000000000047dd94 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0Imm8V8StwCopy+396)
  #06 at triggerFrequentLockWait (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:97:14)
  ```
  After the sampling stack is aggregated, the root cause is mainly lock waiting. #02 stack frame indicates that the service party is **libentry.so (WaitThread)**. Analyze the cause of lock waiting based on the code.
3. In development and debugging scenarios, you can directly click the stack frame where **libentry.so** is located in DevEco Studio to go to the corresponding code line. In O&M scenarios, use llvm-addr2line to parse and find the corresponding code line.
  Evidence 3: code of the fault stack frame
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/71/v3/c8xVi9gvREaVnb10BkY0Sw/en-us_image_0000002795404834.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=6139D651F3B48B57A52204D7EC930B42596C4CBE44F408F8046606D9E51FE437)
  Multiple child threads are created in the code, and the child threads cyclically compete for lock resources. As a result, the main thread is busy.

**Prevention suggestions**

Reduce the lock granularity and use a lock-free data structure.

#### Frequent Binder API Calls

**Description**

The main thread service continuously calls the Binder API to the system service or other processes for multiple times. As a result, the main thread is busy.

**Problem analysis**

1. Analyze the main thread sampling stacks in the enhanced logs based on the root causes of the blocking type.
2. The root cause with the highest possibility is that the synchronous Binder API call is blocked.
3. Obtain the app services from the main thread sampling stack of the Binder API call blocking.

**Keywords**

Check whether the shared library and symbol of the main thread sampling stack in the enhanced log match the following keywords:

Shared library:

libipc_common.z.so

Symbol:

WriteBinder

**Case analysis**

**Case: The main thread is busy due to cyclic calling of the system audio service API**

**Symptom**

After a user triggers service code calling, the app does not respond. After a period of time, the app exits and an app freeze log file is generated.

**Problem analysis**

1. Check the main thread stacks of **THREAD_BLOCK_3S** and **THREAD_BLOCK_6S** in AppFreeze and confirm that they are inconsistent.
  Evidence 1: key stack frames of the main thread stack
  **THREAD_BLOCK_3S**:
  ```
  Tid:11480, Name:pfreezeanalysis
  state=S, utime=507, stime=48, priority=-54, nice=-10, clk=100
  #00 pc 000000000001c51c /system/lib64/libhilog_inner.so(OHOS::HiviewDFX::GetGlobalLevel() (.cfi)+92)(6354f07a703d8f245d82889f0cf8c14d)
  #01 pc 00000000000185f0 /system/lib64/libhilog_inner.so(OHOS::HiviewDFX::HiLogPrintDictArgs(HilogMsg&, unsigned int, char const*, FmtId const*, char const*, std::__va_list) (.cfi)+416)(6354f07a703d8f245d82889f0cf8c14d)
  #02 pc 0000000000003658 /system/lib64/platformsdk/libhilog.so(HiLogPrintDictNew.cfi+156)(e4cc09aac1ffa99c34fa89a22026469f)
  #03 pc 000000000012dd74 /system/lib64/platformsdk/libappexecfwk_core.z.so(OHOS::AppExecFwk::BundleMgrProxy::GetBundleNameForUid(int, std::__h::basic_string<char, std::__h::char_traits<char>, std::__h::allocator<char>>&)+752)(80db8096f4ef7d86a16204925176d700)
  #04 pc 00000000000848ac /system/lib64/platformsdk/libaudio_common.z.so(OHOS::AudioStandard::AppBundleManager::GetBundleNameFromUid(int) (.cfi)+600)(3d96f3d82968d2646a0b1ebdd75aa0b5)
  #05 pc 000000000003b698 /system/lib64/platformsdk/libaudio_policy_manager.z.so(OHOS::AudioStandard::AudioSystemClientPolicyManager::GetAudioScene() const+72)(1c4bbc1b1972c3dc93180d60180cacc3)
  #06 pc 00000000000fc598 /system/lib64/module/multimedia/libaudio.z.so(OHOS::AudioStandard::NapiAudioManager::GetAudioSceneSync(napi_env__*, napi_callback_info__*) (.cfi)+160)(afd152a27fc802f4dc979e8a5d253f7d)
  #07 pc 000000000004f9b0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+288)(2bd324bcfae36fa9497b62ed308cf824)
  #08 pc 0000000000e949e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #09 pc 00000000005a4658 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+400)
  #10 at triggerFrequentBinderCalls (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:65:47)
  ```
  **THREAD_BLOCK_6S**:
  ```
  Tid:11480, Name:pfreezeanalysis
  state=S, utime=570, stime=127, priority=-54, nice=-10, clk=100
  #00 pc 000000000019c674 /system/lib/ld-musl-aarch64.so.1(ioctl+184)(58b5bc0b32f5d8462c0e616fbc5ee53a)
  #01 pc 00000000000102e8 /system/lib64/platformsdk/libipc_common.z.so(OHOS::BinderConnector::WriteBinder(unsigned long, void*)+108)(79d15a46e94dbb151b338b9b4d955e09)
  #02 pc 00000000000779e0 /system/lib64/platformsdk/libipc_single.z.so(OHOS::BinderInvoker::TransactWithDriver(bool)+284)(fd75264c3da5d3ad49399e757c1fcd72)
  #03 pc 00000000000762ec /system/lib64/platformsdk/libipc_single.z.so(OHOS::BinderInvoker::WaitForCompletion(OHOS::MessageParcel*)+124)(fd75264c3da5d3ad49399e757c1fcd72)
  #04 pc 000000000007587c /system/lib64/platformsdk/libipc_single.z.so(OHOS::BinderInvoker::SendRequest(int, unsigned int, OHOS::MessageParcel&, OHOS::MessageParcel&, OHOS::MessageOption&)+612)(fd75264c3da5d3ad49399e757c1fcd72)
  #05 pc 000000000004cae4 /system/lib64/platformsdk/libipc_single.z.so(OHOS::IPCObjectProxy::SendRequestInner(bool, unsigned int, OHOS::MessageParcel&, OHOS::MessageParcel&, OHOS::MessageOption&)+148)(fd75264c3da5d3ad49399e757c1fcd72)
  #06 pc 000000000004d4a0 /system/lib64/platformsdk/libipc_single.z.so(OHOS::IPCObjectProxy::SendRequest(unsigned int, OHOS::MessageParcel&, OHOS::MessageParcel&, OHOS::MessageOption&)+216)(fd75264c3da5d3ad49399e757c1fcd72)
  #07 pc 00000000000b8cc0 /system/lib64/libaudio_framework_interface.z.so(OHOS::AudioStandard::AudioPolicyProxy::GetAudioScene(int&)+320)(541767ac76398d730304e9d891eb9543)
  #08 pc 000000000003b67c /system/lib64/platformsdk/libaudio_policy_manager.z.so(OHOS::AudioStandard::AudioSystemClientPolicyManager::GetAudioScene() const+44)(1c4bbc1b1972c3dc93180d60180cacc3)
  #09 pc 00000000000fc598 /system/lib64/module/multimedia/libaudio.z.so(OHOS::AudioStandard::NapiAudioManager::GetAudioSceneSync(napi_env__*, napi_callback_info__*) (.cfi)+160)(afd152a27fc802f4dc979e8a5d253f7d)
  #10 pc 000000000004f9b0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+288)(2bd324bcfae36fa9497b62ed308cf824)
  #11 pc 0000000000e949e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #12 pc 00000000005a4658 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+400)
  #13 at triggerFrequentBinderCalls (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:65:47)
  ```
  If the main thread stacks are inconsistent, the main thread is not blocked but is busy. You need to view the main thread stack slices at more time points in the enhanced logs to determine the cause of the busy state.
2. View the main thread sampling stacks in the enhanced logs.
  Evidence 2: key stack frames that appear most frequently in the main thread sampling stack
  ```
  #00 pc 000000000019c674 /system/lib/ld-musl-aarch64.so.1(ioctl+184)(58b5bc0b32f5d8462c0e616fbc5ee53a)
  #01 pc 00000000000102e8 /system/lib64/platformsdk/libipc_common.z.so(OHOS::BinderConnector::WriteBinder(unsigned long, void*)+108)(79d15a46e94dbb151b338b9b4d955e09)
  #02 pc 00000000000779e0 /system/lib64/platformsdk/libipc_single.z.so(OHOS::BinderInvoker::TransactWithDriver(bool)+284)(fd75264c3da5d3ad49399e757c1fcd72)
  #03 pc 00000000000762ec /system/lib64/platformsdk/libipc_single.z.so(OHOS::BinderInvoker::WaitForCompletion(OHOS::MessageParcel*)+124)(fd75264c3da5d3ad49399e757c1fcd72)
  #04 pc 000000000007587c /system/lib64/platformsdk/libipc_single.z.so(OHOS::BinderInvoker::SendRequest(int, unsigned int, OHOS::MessageParcel&, OHOS::MessageParcel&, OHOS::MessageOption&)+612)(fd75264c3da5d3ad49399e757c1fcd72)
  #05 pc 000000000004cae4 /system/lib64/platformsdk/libipc_single.z.so(OHOS::IPCObjectProxy::SendRequestInner(bool, unsigned int, OHOS::MessageParcel&, OHOS::MessageParcel&, OHOS::MessageOption&)+148)(fd75264c3da5d3ad49399e757c1fcd72)
  #06 pc 000000000004d4a0 /system/lib64/platformsdk/libipc_single.z.so(OHOS::IPCObjectProxy::SendRequest(unsigned int, OHOS::MessageParcel&, OHOS::MessageParcel&, OHOS::MessageOption&)+216)(fd75264c3da5d3ad49399e757c1fcd72)
  #07 pc 0000000000158dec /system/lib64/platformsdk/libappexecfwk_core.z.so(OHOS::AppExecFwk::BundleMgrProxy::SendTransactCmd(OHOS::AppExecFwk::BundleMgrInterfaceCode, OHOS::MessageParcel&, OHOS::MessageParcel&)+168)(80db8096f4ef7d86a16204925176d700)
  #08 pc 000000000012dc04 /system/lib64/platformsdk/libappexecfwk_core.z.so(OHOS::AppExecFwk::BundleMgrProxy::GetBundleNameForUid(int, std::__h::basic_string<char, std::__h::char_traits<char>, std::__h::allocator<char>>&)+384)(80db8096f4ef7d86a16204925176d700)
  #09 pc 00000000000848ac /system/lib64/platformsdk/libaudio_common.z.so(3d96f3d82968d2646a0b1ebdd75aa0b5)
  #10 pc 000000000003b698 /system/lib64/platformsdk/libaudio_policy_manager.z.so(OHOS::AudioStandard::AudioSystemClientPolicyManager::GetAudioScene() const+72)(1c4bbc1b1972c3dc93180d60180cacc3)
  #11 pc 00000000000fc598 /system/lib64/module/multimedia/libaudio.z.so(afd152a27fc802f4dc979e8a5d253f7d)
  #12 pc 000000000004f9b0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+288)(2bd324bcfae36fa9497b62ed308cf824)
  #13 pc 0000000000e949e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #14 pc 00000000005a4658 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+400)
  #15 at triggerFrequentBinderCalls (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:65:47)
  ```
  The stack indicates that the service that consumes the most time in the main thread is calling the Binder API. The #15 stack frame indicates that the service on the app side is **triggerFrequentBinderCalls**. Further analysis is required based on the code.
3. Check the code of **triggerFrequentBinderCalls**.
  Evidence 3: code of the fault stack frame
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/MSfTZ5OmRgWEo_Hk4p8qFg/en-us_image_0000002823964825.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DECE738C23CB57854950AFA219FF67BC63E0E55B68DFBA533FC254AECB496D6)
  The main thread is busy because the system audio service API is cyclically called in the service.

**Prevention suggestions**

Optimize the Binder call frequency and consider batch processing or caching results.

#### Frequent I/O Operations

**Description**

The main thread service of the app continuously performs synchronous I/O operations for multiple times. As a result, the main thread is busy.

**Problem analysis**

1. Analyze the main thread sampling stacks in the enhanced logs based on the root causes of the blocking type.
2. The root cause with the highest possibility is that the blocking I/O operation is performed.
3. Obtain the app services from the main thread sampling stack of the blocking I/O operation.

**Keywords**

Check whether the shared library and symbol at the top of the main thread sampling stack in the enhanced log match the following keywords:

Shared library:

ld-musl-aarch64.so.1

Symbol:

- __stdio_readx
- __stdio_write
- pread
- writev
- pread64
- pwrite64
- dlopen_impl

**Case analysis**

**Case: The main thread is busy due to frequent file writing**

**Symptom**

After a user triggers service code calling, the app does not respond. After a period of time, the app exits and an app freeze log file is generated.

**Problem analysis**

1. Check the main thread stacks of **THREAD_BLOCK_3S** and **THREAD_BLOCK_6S** in AppFreeze and confirm that they are inconsistent.
  Evidence 1: key stack frames of the main thread stack
  **THREAD_BLOCK_3S**:
  ```
  Tid:45449, Name:pfreezeanalysis
  state=R, utime=419, stime=23, priority=-54, nice=-10, clk=100
  #00 pc 0000000000623aec /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::JSThread::Iterate(panda::ecmascript::RootVisitor&, panda::ecmascript::GlobalVisitType)+524)(528445894c7c84ccb26a5e5f1d8f925b)
  #01 pc 00000000006d4c84 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::Marker::MarkRoots(panda::ecmascript::RootVisitor&, panda::ecmascript::GlobalVisitType)+128)(528445894c7c84ccb26a5e5f1d8f925b)
  #02 pc 0000000000668380 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::ConcurrentMarker::InitializeMarking()+280)(528445894c7c84ccb26a5e5f1d8f925b)
  #03 pc 0000000000667ef8 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::ConcurrentMarker::Mark()+1840)(528445894c7c84ccb26a5e5f1d8f925b)
  #04 pc 000000000068c1fc /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::Heap::TryTriggerConcurrentMarking(panda::ecmascript::MarkReason)+1020)(528445894c7c84ccb26a5e5f1d8f925b)
  #05 pc 000000000069657c /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::LinearSpace::Allocate(unsigned long, bool)+176)(528445894c7c84ccb26a5e5f1d8f925b)
  #06 pc 000000000080b078 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::ObjectFactory::NewTaggedArray(unsigned int, panda::ecmascript::JSTaggedValue)+800)(528445894c7c84ccb26a5e5f1d8f925b)
  #07 pc 00000000005019d0 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::RuntimeStubs::RuntimeGetCallSpreadArgs(panda::ecmascript::JSThread*, panda::ecmascript::JSHandle<panda::ecmascript::JSTaggedValue> const&)+92)(528445894c7c84ccb26a5e5f1d8f925b)
  #08 pc 00000000008f9ea4 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::RuntimeStubs::CallSpread(unsigned long, unsigned int, unsigned long)+344)(528445894c7c84ccb26a5e5f1d8f925b)
  #09 pc 0000000000e92148 /system/lib64/module/arkcompiler/stub.an(RTStub_CallRuntime+40)
  #10 pc 000000000054b190 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleApplyImm8V8V8StwCopy+72)
  #11 at anonymous (/usr1/hmos_for_system/src/increment/sourcecode/out/generic_generic_arm_64only/general_all_phone_standard_2d/obj/commonlibrary/ets_utils/js_api_module/buffer/js_buffer.js:253:1)
  #12 at triggerHighFrequentIO (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:21:17)
  ```
  **THREAD_BLOCK_6S**:
  ```
  Tid:45449, Name:pfreezeanalysis
  state=R, utime=677, stime=57, priority=-54, nice=-10, clk=100
  #00 pc 00000000001f474c /system/lib/ld-musl-aarch64.so.1(write+64)(58b5bc0b32f5d8462c0e616fbc5ee53a)
  #01 pc 000000000001c408 /system/lib64/platformsdk/libuv.so(uv__fs_work+2564)(5c9b6391b25c71005320ce5b0e68e238)
  #02 pc 000000000001ec1c /system/lib64/platformsdk/libuv.so(uv_fs_write+300)(5c9b6391b25c71005320ce5b0e68e238)
  #03 pc 0000000000160e2c /system/lib64/module/file/libfs.z.so(OHOS::FileManagement::ModuleFileIO::PropNExporter::WriteSync(napi_env__*, napi_callback_info__*) (.cfi)+896)(e3a582b785def20ae95665a025945421)
  #04 pc 000000000004f9b0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+288)(2bd324bcfae36fa9497b62ed308cf824)
  #05 pc 0000000000e949e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #06 pc 00000000005a4e24 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis2withnameImm8Id16V8V8V8StwCopy+440)
  #07 at highFrequencyIO5 (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:47:8)
  #08 at triggerHighFrequentIO (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:25:9)
  ```
  If the main thread stacks are inconsistent, the main thread is not blocked but is busy. You need to view the main thread stack slices at more time points in the enhanced logs to determine the cause of the busy state.
2. View the main thread sampling stacks in the enhanced logs.
  Evidence 2: key stack frames that appear most frequently in the main thread sampling stack
  ```
  #00 pc 00000000001f474c /system/lib/ld-musl-aarch64.so.1(write+64)(58b5bc0b32f5d8462c0e616fbc5ee53a)
  #01 pc 000000000001c408 /system/lib64/platformsdk/libuv.so(uv__fs_work+2564)(5c9b6391b25c71005320ce5b0e68e238)
  #02 pc 000000000001ec1c /system/lib64/platformsdk/libuv.so(uv_fs_write+300)(5c9b6391b25c71005320ce5b0e68e238)
  #03 pc 0000000000160e2c /system/lib64/module/file/libfs.z.so(OHOS::FileManagement::ModuleFileIO::PropNExporter::WriteSync(napi_env__*, napi_callback_info__*) (.cfi)+896)(e3a582b785def20ae95665a025945421)
  #04 pc 000000000004f9b0 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+288)(2bd324bcfae36fa9497b62ed308cf824)
  #05 pc 0000000000e949e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #06 pc 00000000005a4e24 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis2withnameImm8Id16V8V8V8StwCopy+440)
  #07 at highFrequencyIO5 (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:47:8)
  #08 at triggerHighFrequentIO (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:25:9)
  ```
  The stack indicates that the I/O operations consume the most time in the main thread. The #08 stack frame indicates that the app-side service is **triggerHighFrequentIO**. Further analysis is required based on the code.
3. Check the code of **triggerHighFrequentIO**.
  Evidence 3: code of the fault stack frame
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/ohmQVnRQQS2B8HhLLav1KA/en-us_image_0000002824004805.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0BC08276EF839DEB10819854DD3291DC6A0C2A9EE3C12FF301C02DD81CE6348)
  The main thread is busy because file read/write operations are performed cyclically in the service.

**Prevention suggestions**

Optimize the I/O read/write policy and use TaskPool or Worker to perform asynchronous I/O operations.

#### Frequent UI Operations

**Description**

The main thread of the app is overloaded with UI rendering, resulting in a cumulative long duration that causes the main thread to be busy.

**Problem analysis**

1. Analyze and cluster the sampling stacks of the main thread in the enhanced log.
2. After the sampling stack of the main thread is clustered, the UI component operation accounts for the highest proportion in the root cause.
3. Obtain the app services from the main thread sampling stack of the UI component operation.

**Keywords**

Check whether the shared library of the main thread sampling stack in the enhanced log matches the following keywords:

libace_compatible.z.so

**Case analysis**

**Case: The main thread is busy due to frequent refresh of the text component**

**Symptom**

After a user triggers service code calling, the app does not respond. After a period of time, the app exits and an app freeze log file is generated.

**Problem analysis**

1. Check the main thread stacks of **THREAD_BLOCK_3S** and **THREAD_BLOCK_6S** in AppFreeze and confirm that they are inconsistent.
  Evidence 1: key stack frames of the main thread stack
  **THREAD_BLOCK_3S**:
  ```
  Tid:62838, Name:pfreezeanalysis
  state=R, utime=802, stime=42, priority=-54, nice=-10, clk=100
  #00 pc 00000000000df550 /system/lib/ld-musl-aarch64.so.1(arena_slab_reg_alloc_batch+316)(58b5bc0b32f5d8462c0e616fbc5ee53a)
  #01 pc 00000000000df018 /system/lib/ld-musl-aarch64.so.1(arena_cache_bin_fill_small+504)(58b5bc0b32f5d8462c0e616fbc5ee53a)
  #02 pc 00000000001042d4 /system/lib/ld-musl-aarch64.so.1(je_tcache_alloc_small_hard+268)(58b5bc0b32f5d8462c0e616fbc5ee53a)
  #03 pc 00000000000bab40 /system/lib/ld-musl-aarch64.so.1(malloc_default+4644)(58b5bc0b32f5d8462c0e616fbc5ee53a)
  #04 pc 00000000000bbf98 /system/lib/ld-musl-aarch64.so.1(je_malloc+676)(58b5bc0b32f5d8462c0e616fbc5ee53a)
  #05 pc 00000000000b0050 /system/lib64/chipset-sdk-sp/libc++.so(operator new(unsigned long)+24)(df2393506d17d97a741820dba41a227fe61b1f00)
  #06 pc 0000000001340f08 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::RefPtr<OHOS::Ace::NG::TextEventHub> OHOS::Ace::Referenced::MakeRefPtr<OHOS::Ace::NG::TextEventHub>()+32)(37cb86795b559fcddf104355c179fdbc)
  #07 pc 00000000009d40a8 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::FrameNode::CreateEventHubInner()+740)(37cb86795b559fcddf104355c179fdbc)
  #08 pc 0000000000d86e48 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::TextModelNG::Create(std::__h::basic_string<char16_t, std::__h::char_traits<char16_t>, std::__h::allocator<char16_t>> const&)+928)(37cb86795b559fcddf104355c179fdbc)
  #09 pc 0000000000d8565c /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JSText::Create(OHOS::Ace::Framework::JsiCallbackInfo const&)+564)(37cb86795b559fcddf104355c179fdbc)
  #10 pc 0000000003859888 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsiClass<OHOS::Ace::Framework::JSText>::JSStaticMethodCallback(panda::JsiRuntimeCallInfo*)+216)(37cb86795b559fcddf104355c179fdbc)
  #11 pc 00000000007a0234 /system/lib64/platformsdk/libark_jsruntime.so(panda::Callback::RegisterCallback(panda::ecmascript::EcmaRuntimeCallInfo*)+336)(528445894c7c84ccb26a5e5f1d8f925b)
  #12 pc 0000000000e949e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #13 pc 00000000005a4a2c /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis1withnameImm8Id16V8V8StwCopy+424)
  #14 at anonymous (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:272:26)
  ```
  **THREAD_BLOCK_6S**:
  ```
  Tid:62838, Name:pfreezeanalysis
  state=R, utime=1024, stime=102, priority=-54, nice=-10, clk=100
  #00 pc 0000000000adee1c /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::TextPattern::RecoverCopyOption()+212)(37cb86795b559fcddf104355c179fdbc)
  #01 pc 000000000285acd4 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::TextPattern::OnModifyDone()+1012)(37cb86795b559fcddf104355c179fdbc)
  #02 pc 0000000000aaafd4 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::FrameNode::MarkModifyDone()+224)(37cb86795b559fcddf104355c179fdbc)
  #03 pc 0000000001346ad8 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::IfElseModelNG::Pop()+1360)(37cb86795b559fcddf104355c179fdbc)
  #04 pc 000000000368d17c /system/lib64/platformsdk/libace_compatible.z.so(panda::Local<panda::JSValueRef> OHOS::Ace::Framework::JsiClass<OHOS::Ace::Framework::JSContainerBase>::StaticMethodCallback<void>(panda::JsiRuntimeCallInfo*)+1048)(37cb86795b559fcddf104355c179fdbc)
  #05 pc 00000000007a0234 /system/lib64/platformsdk/libark_jsruntime.so(panda::Callback::RegisterCallback(panda::ecmascript::EcmaRuntimeCallInfo*)+336)(528445894c7c84ccb26a5e5f1d8f925b)
  #06 pc 0000000000e949e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #07 pc 00000000005a4658 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+400)
  #08 at l199 (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:274:22)
  #09 at anonymous (/usr1/hmos_for_system/src/increment/sourcecode/out/generic_generic_arm_64only/general_all_phone_standard_2d/obj/foundation/arkui/ace_engine/frameworks/bridge/declarative_frontend/stateMgmt.js:6203:1)
  #10 pc 0000000000b726f4 /system/lib64/module/arkcompiler/stub.an(BuiltinStub_ArrayForEachStwCopy+788)
  #11 pc 0000000000486190 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis1Imm8V8V8StwCopy+532)
  #12 at forEachUpdateFunction (/usr1/hmos_for_system/src/increment/sourcecode/out/generic_generic_arm_64only/general_all_phone_standard_2d/obj/foundation/arkui/ace_engine/frameworks/bridge/declarative_frontend/stateMgmt.js:6200:1)
  #13 at anonymous (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:276:18)
  ```
  If the main thread stacks are inconsistent, the main thread is not blocked but is busy. You need to view the main thread stack slices at more time points in the enhanced logs to determine the cause of the busy state.
2. View the main thread sampling stacks in the enhanced logs.
  Evidence 2: key stack frames that appear most frequently in the main thread sampling stack
  ```
  #00 pc 0000000000adee1c /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::TextPattern::RecoverCopyOption()+212)(37cb86795b559fcddf104355c179fdbc)
  #01 pc 000000000285acd4 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::TextPattern::OnModifyDone()+1012)(37cb86795b559fcddf104355c179fdbc)
  #02 pc 0000000000aaafd4 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::FrameNode::MarkModifyDone()+224)(37cb86795b559fcddf104355c179fdbc)
  #03 pc 0000000001346ad8 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::IfElseModelNG::Pop()+1360)(37cb86795b559fcddf104355c179fdbc)
  #04 pc 000000000368d17c /system/lib64/platformsdk/libace_compatible.z.so(panda::Local<panda::JSValueRef> OHOS::Ace::Framework::JsiClass<OHOS::Ace::Framework::JSContainerBase>::StaticMethodCallback<void>(panda::JsiRuntimeCallInfo*)+1048)(37cb86795b559fcddf104355c179fdbc)
  #05 pc 00000000007a0234 /system/lib64/platformsdk/libark_jsruntime.so(panda::Callback::RegisterCallback(panda::ecmascript::EcmaRuntimeCallInfo*)+336)(528445894c7c84ccb26a5e5f1d8f925b)
  #06 pc 0000000000e949e8 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #07 pc 00000000005a4658 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0withnameImm8Id16V8StwCopy+400)
  #08 at l199 (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:274:22)
  #09 at anonymous (/usr1/hmos_for_system/src/increment/sourcecode/out/generic_generic_arm_64only/general_all_phone_standard_2d/obj/foundation/arkui/ace_engine/frameworks/bridge/declarative_frontend/stateMgmt.js:6203:1)
  #10 pc 0000000000b726f4 /system/lib64/module/arkcompiler/stub.an(BuiltinStub_ArrayForEachStwCopy+788)
  #11 pc 0000000000486190 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis1Imm8V8V8StwCopy+532)
  #12 at forEachUpdateFunction (/usr1/hmos_for_system/src/increment/sourcecode/out/generic_generic_arm_64only/general_all_phone_standard_2d/obj/foundation/arkui/ace_engine/frameworks/bridge/declarative_frontend/stateMgmt.js:6200:1)
  #13 at anonymous (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:276:18)
  ```
  The stack shows that the service that consumes the most time in the main thread is UI component refreshing. Perform further analysis based on the code.
3. Check the UI operation service code.
  Evidence 3: code associated with the fault stack frame
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/elG_eOp8Qt6BV7mhUa6t5Q/en-us_image_0000002795404830.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=07138473E2BD0156DAB686ADC9D4FC56BC2590A89113EF750FCFACF1EDD87174)
  The main thread is busy because the **Text** component is refreshed cyclically in the service.

**Prevention suggestions**

Simplify the UI rendering logic, reduce overdraw, and use virtualized lists.

#### Frequent Execution of Specific Services

**Description**

The main thread of the app continuously performs a service for multiple times. As a result, the main thread is busy.

**Problem analysis**

1. Analyze and cluster the sampling stacks of the main thread in the enhanced log.
2. Obtain the app services from the main thread sampling stack with the highest proportion.

**Keywords**

Pay attention to the app-side service stack frame in the main thread sampling stack of the enhanced log:

- The stack frames starting with at are as follows:
  ```
  #13 at triggerBinderInterfaceBlockSync (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:147:43)
  ```
- The stack frames of the shared library in the /data/storage directory are as follows:
  ```
  #01 pc 000000000007a638 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerLongTimeOp(napi_env__*, napi_callback_info__*)+44)(f9377ecb68078186ec50cb9740a6a4c259058746)
  ```

**Case analysis**

**Case: The main thread is busy due to cyclic processing of computing tasks**

**Symptom**

After a user triggers service code calling, the app does not respond. After a period of time, the app exits and an app freeze log file is generated.

**Problem analysis**

1. Check the main thread stacks of **THREAD_BLOCK_3S** and **THREAD_BLOCK_6S** in AppFreeze and confirm that they are inconsistent.
  Evidence 1: key stack frames of the main thread stack
  **THREAD_BLOCK_3S**:
  ```
  Tid:13354, Name:pfreezeanalysis
  state=R, utime=751, stime=23, priority=-54, nice=-10, clk=100
  #00 pc 00000000000b6e88 /system/lib/ld-musl-aarch64.so.1(sin+12)(0fd6c257b7c8566c76aa08c474be61aa)
  #01 pc 00000000001e4114 /data/storage/el1/bundle/libs/arm64/libentry.so(e57aefaa6cf62773d5dccf7a4e2f403def474600)
  #02 pc 00000000001e4678 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerBusinessBusySync(napi_env__*, napi_callback_info__*)+140)(e57aefaa6cf62773d5dccf7a4e2f403def474600)
  #03 pc 000000000005f6b8 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(cbac5c2cdec75704b84a9ddba0333eb9)
  #04 pc 0000000000e8b488 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #05 pc 000000000047dd94 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0Imm8V8StwCopy+396)
  #06 at anonymous entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:810:19)
  ```
  **THREAD_BLOCK_6S**:
  ```
  Tid:13354, Name:pfreezeanalysis
  state=R, utime=942, stime=23, priority=-54, nice=-10, clk=100
  #00 pc 0000000000199a00 /system/lib/ld-musl-aarch64.so.1(__rem_pio2_large+0)(0fd6c257b7c8566c76aa08c474be61aa)
  #01 pc 0000000000199938 /system/lib/ld-musl-aarch64.so.1(__rem_pio2+788)(0fd6c257b7c8566c76aa08c474be61aa)
  #02 pc 00000000000b6f3c /system/lib/ld-musl-aarch64.so.1(sin+192)(0fd6c257b7c8566c76aa08c474be61aa)
  #03 pc 00000000001e4114 /data/storage/el1/bundle/libs/arm64/libentry.so(e57aefaa6cf62773d5dccf7a4e2f403def474600)
  #04 pc 00000000001e4678 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerBusinessBusySync(napi_env__*, napi_callback_info__*)+140)(e57aefaa6cf62773d5dccf7a4e2f403def474600)
  #05 pc 000000000005f6b8 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(cbac5c2cdec75704b84a9ddba0333eb9)
  #06 pc 0000000000e8b488 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #07 pc 000000000047dd94 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0Imm8V8StwCopy+396)
  #08 at anonymous entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:810:19)
  ```
  If the main thread stacks are inconsistent, the main thread is not blocked but is busy. You need to view the main thread stack slices at more time points in the enhanced logs to determine the cause of the busy state.
2. View the main thread sampling stacks in the enhanced logs.
  Evidence 2: key stack frames that appear most frequently in the main thread sampling stack
  ```
  #02 pc 00000000001e46c0 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerBusinessBusySync(napi_env__*, napi_callback_info__*)+212)(e57aefaa6cf62773d5dccf7a4e2f403def474600)
  #03 pc 000000000005f6b8 /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+240)(cbac5c2cdec75704b84a9ddba0333eb9)
  #04 pc 0000000000e8b488 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #05 pc 000000000047dd94 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0Imm8V8StwCopy+396)
  #06 at anonymous (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:1730:25)
  ```
  The stack shows that the service that consumes the most time in the main thread is **libentry.so (TriggerBusinessBusySync)**. Perform further analysis based on the code.
3. In development and debugging scenarios, you can directly click the stack frame where **libentry.so** is located in DevEco Studio to go to the corresponding code line. In O&M scenarios, use [llvm-addr2line](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-app-crash-cpp-way#li186453444512) to parse and find the corresponding code line.
  Evidence 3: code of the fault stack frame
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/pGF0Ka4eShqxbGiJjw5LIA/en-us_image_0000002795564772.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7A623ED7CCC1B2F90584605A5F5F10DC1C79F65192D0772F09DBF157B956999)
  The main thread is busy due to cyclic processing of computing tasks in the service.

**Prevention suggestions**

Optimize the service logic to reduce the workload of the main thread and use lazy loading.

#### Time-Consuming Operations

**Description**

The main thread of the app continuously performs time-consuming operations for multiple times. As a result, the main thread is busy.

**Problem analysis**

1. Obtain the app-side service information in the main thread stack in the alarm and freeze parts of the fault logs.
2. Analyze the cause of the time consumption in the service based on the code.

**Keywords**

Pay attention to the app-side service stack frame in the main thread stack.

- The stack frames starting with at are as follows:
  ```
  #13 at triggerBinderInterfaceBlockSync (entry|entry|1.0.0|src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ts:147:43)
  ```
- The stack frames of the shared library in the /data/storage directory are as follows:
  ```
  #01 pc 000000000007a638 /data/storage/el1/bundle/libs/arm64/libentry.so(TriggerLongTimeOp(napi_env__*, napi_callback_info__*)+44)(f9377ecb68078186ec50cb9740a6a4c259058746)
  ```

**Case analysis**

**Case: The main thread is busy due to cyclic processing of multiple time-consuming tasks**

**Symptom**

After a user triggers service code calling, the app does not respond. After a period of time, the app exits and an app freeze log file is generated.

**Problem analysis**

1. Check the main thread stacks of **THREAD_BLOCK_3S** and **THREAD_BLOCK_6S** in AppFreeze and confirm that they are inconsistent.
  Evidence 1: key stack frames of the main thread stack
  **THREAD_BLOCK_3S**:
  ```
  Tid:22780, Name:pfreezeanalysis
  state=R, utime=1239, stime=92, priority=-54, nice=-10, clk=100
  #00 pc 0000000000240030 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::JSDate::Now()+52)(a0191e40080d8d657554ee4036a515b0)
  #01 pc 0000000000e8b488 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+40)
  #02 pc 000000000047dd94 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis0Imm8V8StwCopy+396)
  #03 at delay entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:997:14)
  #04 at businessOperationA3 entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:989:3)
  #05 at businessOperationA entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:951:9)
  #06 at triggerComplexOperations entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:912:9)
  ```
  **THREAD_BLOCK_6S**:
  ```
  Tid:22780, Name:pfreezeanalysis
  state=R, utime=1529, stime=92, priority=-54, nice=-10, clk=100
  #00 pc 0000000000497270 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleLdobjbynameImm8Id16StwCopy+48)
  #01 at delay entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:996:15)
  #02 at businessOperationB2 entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:984:3)
  #03 at businessOperationB entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:948:9)
  #04 at triggerComplexOperations entry (entry/src/main/ets/pages/page_second/page_third_appfreeze/appfreeze_threadblock.ets:912:9)
  ```
  If the main thread stacks are inconsistent, the main thread is not blocked but is busy.
2. No enhanced log is available. The hotspot service function extracted from the two main thread stacks is **triggerComplexOperations**. Perform further analysis based on the code.
  Evidence 2: code of the fault stack frame
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/WTFHuS-6TCSfvMdZKtCs3w/en-us_image_0000002795564768.png?HW-CC-KV=V1&HW-CC-Date=20261205T130731Z&HW-CC-Expire=31536000000&HW-CC-Sign=14D48D84BA8AF1AF2A8CFB5C458EE62012EA0E45E4B91EFC6F41FA157A33544C)
  The main thread is busy due to cyclic processing of multiple time-consuming subtasks of different types in the service.

**Prevention suggestions**

Move time-consuming operations to the child thread and use asynchronous tasks for processing.
