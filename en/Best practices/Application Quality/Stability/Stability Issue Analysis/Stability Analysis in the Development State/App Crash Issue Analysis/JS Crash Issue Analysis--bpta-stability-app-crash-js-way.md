---
title: "JS Crash Issue Analysis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-app-crash-js-way
fileName: bpta-stability-app-crash-js-way
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Analysis in the Development State > App Crash Issue Analysis"
updated: "2026-11-23 13:53:52"
---
# JS Crash Issue Analysis

When an app crashes dues to a JS exception, it generates a JS crash log file. You can view the error log to locate the code that causes the crash and analyze the cause of the crash. For details, see [JS Crash Log Specifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jscrash-guidelines#log-specifications).

#### Troubleshooting

#### Obtaining Logs

Process crash logs are a type of fault logs. For details about how to obtain them, see [Obtaining Logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jscrash-guidelines#obtaining-logs).

#### Root Cause Analysis

To analyze a JS crash, locate the problematic code based on the exception scenario, error message, and call stack to draw a basic conclusion. The call stack analysis is as follows:

**StackTrace Scenarios**

The **StackTrace** field in the JS crash log stores the call stack information of the JS crash exception. **StackTrace** is displayed in the following scenarios:

1. The stack top indicates the problematic code, as shown in the following example. You can click the link to locate the problematic code.
  ```
  Device info:xxx
  Build info:xxx-xxx x.x.x.xxx(xxxx)
  Fingerprint:d1ad53b47ce339f2e21aec4b8ac5e8bda70dcb241bc684448ddf7eab7ff19860
  Timestamp:xxxx-xx-xx xx:xx:xx.xxx
  Module name:com.xxx.xxx
  Version:1.0.0
  VersionCode:1000000
  PreInstalled:No
  Foreground:Yes
  Pid:52148
  Uid:20020199
  Process Memory(kB): 147873(Rss)
  Device Memory(kB): Total 11679208, Free 577272, Available 5079040
  Page switch history:
    xx:xx:xx.xxx :enters foreground
  Reason:Error
  Error name:Error
  Error message:JSERROR
  Stacktrace:
      at anonymous entry (entry/src/main/ets/pages/Index.ets:18:11) // In DevEco Studio, you can directly click the link to go to the corresponding source code.
  ```
2. If "Cannot get SourceMap info, dump raw stack" is displayed in the call stack, the system fails to retrieve information from SourceMap and only displays the row number of the problematic code in the compiled code in an eTS stack. You need to use SourceMap to restore the problematic code. The following is an example.
  ```
  Device info:xxx
  Build info:xxx-xxx x.x.x.xxx(xxxx)
  Fingerprint:a370fceb59011d96e41e97bda139b1851c911012ab8c386d1a2d63986d6d226d
  Module name:com.xxx.xxx
  Version:1.0.0
  VersionCode:1000000
  PreInstalled:No
  Foreground:Yes
  Pid:39185
  Uid:20020145
  Reason:Error
  Error name:Error
  Error message:JSERROR
  Stacktrace:
  Cannot get SourceMap info, dump raw stack:
      at anonymous (entry/src/main/ets/pages/Index.ts:49:49)
  ```
3. If "SourceMap is not initialized yet" is displayed in the call stack, an exception occurs before the SourceMap initialization is complete. Generally, this is because SourceMap initialization and conversion on the system side are time-consuming. The row number of the problematic code in the compiled code in an eTS stack is displayed. You need to use SourceMap to restore the problematic code. The following is an example:
  ```
  Device info:xxx
  Build info:xxx-xxx x.x.x.xxx(xxxx)
  Fingerprint:377ef8529301363f373ce837d0bf83aacfc46112502143237e2f4026e86a0510
  Module name:com.xxx.xxx
  Version:1.0.0
  VersionCode:1000000
  PreInstalled:No
  Foreground:Yes
  Pid:6042
  Uid:20020145
  Reason:Error
  Error name:Error
  Error message:JSERROR
  Stacktrace:
  SourceMap is not initialized yet
  at anonymous (entry/src/main/ets/pages/Index.ts:49:49)
  ```
4. If the top of the call stack of the exception code is the libark_jsruntime.so dynamic library, an exception occurs after the service calls the NAPI function. JS exceptions are thrown by the VM. Therefore, you can search for the exception from top to bottom based on the call stack. Generally, the next frame of libace_napi.z.so is the site where the exception is thrown. In the ARM64 architecture, if the asynchronous thread stack tracing maintenance and debugging function is enabled for the debug version app, when the asynchronous thread crashes, the fault log contains not only the current call stack but also the asynchronous thread call stack. The two call stacks are separated by the SubmitterStacktrace string. The asynchronous thread call stack is below SubmitterStacktrace. The following is an example of a crash log:
  ```
  Device info:xxx
  Build info:xxx-xxx x.x.x.xxx(xxxx)
  Fingerprint:89f2b64b24d642b0fc64e3a7cf68ca39fecaa580ff5736bb9d6706ea4cdf2c93
  Module name:com.xxx.xxx
  Version:1.0.0
  VersionCode:1000000
  PreInstalled:No
  Foreground:No
  Pid:14325
  Uid:20020145
  Reason:ReferenceError
  Error name:ReferenceError
  Reason:Error
  Error name:Error
  Error message:test error
  Error code:10
  Stacktrace:
  #00 pc 00000000004d9d4c /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::Backtrace(std::__h::basic_ostringstream<char, std::__h::char_traits<char>, std::__h::allocator<char>>&, bool)+92)(723d1618fe2567539bed3038ccfe92d8)
  #01 pc 000000000038ddcc /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::JsStackInfo::BuildJsStackTrace(panda::ecmascript::JSThread*, bool, panda::ecmascript::JSHandle<panda::ecmascript::JSObject> const&, bool, unsigned int)+2952)(723d1618fe2567539bed3038ccfe92d8)
  #02 pc 000000000038c70c /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::base::ErrorHelper::ErrorCommonConstructor(panda::ecmascript::EcmaRuntimeCallInfo*, panda::ecmascript::base::ErrorType const&)+1704)(723d1618fe2567539bed3038ccfe92d8)
  #03 pc 000000000038c03c /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::builtins::BuiltinsError::ErrorConstructor(panda::ecmascript::EcmaRuntimeCallInfo*)+40)(723d1618fe2567539bed3038ccfe92d8)
  #04 pc 00000000001b5d90 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::ObjectFactory::NewJSError(panda::ecmascript::JSHandle<panda::ecmascript::GlobalEnv> const&, panda::ecmascript::base::ErrorType const&, panda::ecmascript::JSHandle<panda::ecmascript::EcmaString> const&, panda::ecmascript::StackCheck)+984)(723d1618fe2567539bed3038ccfe92d8)
  #05 pc 000000000093274c /system/lib64/platformsdk/libark_jsruntime.so(panda::Exception::Error(panda::ecmascript::EcmaVM const*, panda::Local<panda::StringRef>)+244)(723d1618fe2567539bed3038ccfe92d8)
  #06 pc 0000000000066398 /system/lib64/platformsdk/libace_napi.z.so(napi_throw_error+152)(c91850afe3629242ed12712b76be08f1)
  #07 pc 00000000000020fc /data/storage/el1/bundle/libs/arm64/libentry.so(02cecfd8fd280aeaa1af7b9d1227afeac0ec4356)   <- Exception is thrown.
  #08 pc 00000000000890c0 /system/lib64/platformsdk/libruntime.z.so(std::__h::__function::__func<OHOS::AbilityRuntime::OHOSJsEnvironmentImpl::PostTaskToHandler(char const*, void (*)(void*, int), void*, int, int)::$_0, std::__h::allocator<OHOS::AbilityRuntime::OHOSJsEnvironmentImpl::PostTaskToHandler(char const*, void (*)(void*, int), void*, int, int)::$_0>, void ()>::operator()() (.3ec3b6b3a88f13b2aa6c613a7afa022b)+128)(50df26f49d9c067da9cf79b804f136ec)
  ========SubmitterStacktrace========    <- After an asynchronous thread crashes, the stack of the thread that submits the asynchronous task is also printed.
  #00 pc 0000000000012cd0 /system/lib64/platformsdk/libuv.so(uv_queue_work+456)(e077582fac1bf7463ca5539c0a2b678a)
  #01 pc 0000000000001fd0 /data/storage/el1/bundle/libs/arm64/libentry.so(02cecfd8fd280aeaa1af7b9d1227afeac0ec4356)
  #02 pc 000000000004d69c /system/lib64/platformsdk/libace_napi.z.so(panda::JSValueRef ArkNativeFunctionCallBack<true>(panda::JsiRuntimeCallInfo*)+220)(c91850afe3629242ed12712b76be08f1)
  #03 pc 0000000000d08e90 /system/lib64/module/arkcompiler/stub.an(RTStub_PushCallArgsAndDispatchNative+44)
  #04 pc 000000000036ae70 /system/lib64/module/arkcompiler/stub.an(BCStub_HandleCallthis2Imm8V8V8V8StwCopy+436)
  #05 at anonymous (entry|entry|1.0.0|src/main/ets/pages/Index.ts:57:79)
  #06 pc 000000000029e144 /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::InterpreterAssembly::Execute(panda::ecmascript::EcmaRuntimeCallInfo*)+540)(723d1618fe2567539bed3038ccfe92d8)
  #07 pc 0000000000327eac /system/lib64/platformsdk/libark_jsruntime.so(panda::ecmascript::JSFunction::Call(panda::ecmascript::EcmaRuntimeCallInfo*) (.419.extracted)+452)(723d1618fe2567539bed3038ccfe92d8)
  #08 pc 0000000000940c18 /system/lib64/platformsdk/libark_jsruntime.so(panda::FunctionRef::Call(panda::ecmascript::EcmaVM const*, panda::Local<panda::JSValueRef>, panda::Local<panda::JSValueRef> const*, int)+1988)(723d1618fe2567539bed3038ccfe92d8)
  #09 pc 00000000009ce8d8 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsiFunction::Call(OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>, int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*, bool) const+700)(cdb4712f9d1d7fda83faae9d393a244e)
  #10 pc 0000000000972a38 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsFunction::ExecuteJS(int, OHOS::Ace::Framework::JsiRef<OHOS::Ace::Framework::JsiValue>*, bool)+384)(cdb4712f9d1d7fda83faae9d393a244e)
  #11 pc 0000000000e1f590 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::Framework::JsClickFunction::Execute(OHOS::Ace::GestureEvent&)+3396)(cdb4712f9d1d7fda83faae9d393a244e)
  #12 pc 0000000001079384 /system/lib64/platformsdk/libace_compatible.z.so(cdb4712f9d1d7fda83faae9d393a244e)
  #13 pc 00000000026e1b28 /system/lib64/platformsdk/libace_compatible.z.so(cdb4712f9d1d7fda83faae9d393a244e)
  #14 pc 0000000000f435a8 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::TextPattern::ActTextOnClick(OHOS::Ace::GestureEvent&)+164)(cdb4712f9d1d7fda83faae9d393a244e)
  #15 pc 0000000002751134 /system/lib64/platformsdk/libace_compatible.z.so(cdb4712f9d1d7fda83faae9d393a244e)
  ```

**Call Stack Analysis**

Perform call stack analysis as follows:

- Case 1: A hyperlink is provided to go to the problematic code.
  If the path or offset address in the stack trace information in the FaultLog points to a line of code of the current project, a hyperlink is provided. You can click the link in DevEco Studio to locate the code line.
- Case 2: The hyperlink provided to go to the problematic code does not work.
  If "Cannot get Source Map info, dump raw stack" is displayed, the JS stack fails to obtain the row and column numbers for the problematic code. In this case, clicking the provided hyperlink in DevEco Studio navigates you to an incorrect position or displays an error that indicates the position does not exist. For details, see [Analyzing Stack Traces](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-release-app-stack-analysis).
