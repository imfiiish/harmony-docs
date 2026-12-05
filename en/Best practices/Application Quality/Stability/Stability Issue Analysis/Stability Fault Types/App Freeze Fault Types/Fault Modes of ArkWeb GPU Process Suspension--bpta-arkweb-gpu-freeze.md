---
title: "Fault Modes of ArkWeb GPU Process Suspension"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-arkweb-gpu-freeze
fileName: bpta-arkweb-gpu-freeze
lang: en
section: "Best practices > Application Quality > Stability  > Stability Issue Analysis > Stability Fault Types > App Freeze Fault Types"
updated: "2026-11-23 13:53:59"
---
# Fault Modes of ArkWeb GPU Process Suspension

#### Introduction

This document describes how to locate the app freeze (AppFreeze) issue caused by the main thread being blocked in the ArkWeb stack. In such issues, GPU-related service stacks are common. The causes are usually I/O blocking and lock waiting. This topic provides analysis guidance for these two causes.

For details about the detection principles and log description of the AppFreeze issue, see [App Freeze Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appfreeze-guidelines).

#### I/O Blocking

#### Root Cause

The main thread ArkWeb kernel is blocked by time-consuming I/O operations. As a result, the app is suspended, triggering the capture of AppFreeze logs.

#### Problem Analysis

The UI process is blocked in the **WaitForGetOffsetInRange** function, which is used to send mojo communication from the UI process to the GPU process. The I/O is blocked or the GPU task is executed slowly, and the response is not timely. As a result, the system is suspended. When this problem occurs, the peer end of the mojo communication is abnormal, and time-consuming operations may exist. You need to check stacks such as the I/O thread to further determine the root cause.

1. Analyze the AppFreeze logs by referring to the practice of locating the app freeze issue during the running of the stack top in the Ark. The stacks of 3S and 6S are the same, and the stack frames are as follows:
  ```
  Tid:xxx, Name:xxx
  #00 pc xxx /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+xx)
  #01 pc xxx /system/lib/ld-musl-aarch64.so.1(__pthread_cond_timedwait+xx)
  ...
  #xx pc xxx /data/.../libarkweb_engine.so
  gpu::CommandBufferProxyImpl::WaitForGetOffsetInRange(...)
  ```
2. Search for the thread name Chrome_IOThread and analyze the stack corresponding to the thread.

#### Keywords

The stacks of 3S and 6S are the same, and their stack frames contain the keyword WaitForGetOffsetInRange. In addition, the Chrome_IOThread thread, as an I/O thread, also needs to be concerned.

#### Case Analysis

**Symptom**

The web page of the app is suspended, and the app crashes 6 seconds later.

**Problem analysis**

Analyze the AppFreeze logs. The stacks of 3S and 6S are the same, as shown below:

```
Tid:59546, Name:xxx
#00 pc 00000000001b9438 /system/lib/ld-musl-aarch64.so.1
#01 pc 00000000001bb58c /system/lib/ld-musl-aarch64.so.1
#02 pc 0000000004f9b1cc /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
base::ConditionVariable::Wait() at /devcloud/ws/s0XHz/workspace/j_BPK0KULN/HwHarmonyEngine/src/out/musl_64\../../base/synchronization\condition_variable_posix.cc:79 (discriminator 2)
#03 pc 0000000004fbed40 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
base::WaitableEvent::TimedWaitImpl(base::TimeDelta) at /devcloud/ws/s0XHz/workspace/j_BPK0KULN/HwHarmonyEngine/src/out/musl_64\../../base/synchronization\waitable_event_posix.cc:193 (discriminator 2)
#04 pc 0000000004f4f754 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
base::WaitableEvent::TimedWait(base::TimeDelta) at /devcloud/ws/suJWu/workspace/j_HLS1VBOR/src/out/musl_64\../../base/synchronization\waitable_event.cc:39
#05 pc 0000000004f4f6e4 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
base::WaitableEvent::Wait() at /devcloud/ws/suJWu/workspace/j_HLS1VBOR/src/out/musl_64\../../base/synchronization\waitable_event.cc:23 (discriminator 2)
#06 pc 0000000005205390 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
mojo::(anonymous namespace)::ThreadSafeInterfaceEndpointClientProxy::SendMessageWithResponder(mojo::Message&, std::__h::unique_ptr<mojo::MessageReceiver, std::__h::default_delete<mojo::MessageReceiver> >) (.64c5c9a486ae75b6fffaf6ed09e7ff33) at /devcloud/ws/sSt7w/workspace/j_YFEIN8EW/HwHarmonyEngine/src/out/musl_64\../../mojo/public/cpp/bindings/lib\interface_endpoint_client.cc:431 (discriminator 2)
#07 pc 000000000520d680 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
mojo::internal::ThreadSafeForwarderBase::AcceptWithResponder(mojo::Message*, std::__h::unique_ptr<mojo::MessageReceiver, std::__h::default_delete<mojo::MessageReceiver> >) at /devcloud/ws/syGBE/workspace/j_PCKU3CLG/src/out/musl_64\../../mojo/public/cpp/bindings/lib\thread_safe_forwarder_base.cc:32 (discriminator 4)
#08 pc 0000000005213040 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
mojo::internal::SendMojoMessage(mojo::MessageReceiverWithResponder&, mojo::Message&, std::__h::unique_ptr<mojo::MessageReceiver, std::__h::default_delete<mojo::MessageReceiver> >) at /devcloud/ws/s0XHz/workspace/j_BPK0KULN/HwHarmonyEngine/src/out/musl_64\../../mojo/public/cpp/bindings/lib\send_message_helper.cc:42 (discriminator 2)
#09 pc 0000000002f7ffe4 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
gpu::mojom::GpuChannelProxy::WaitForGetOffsetInRange(int, unsigned int, int, int, gpu::CommandBuffer::State*) at /devcloud/ws/sSt7w/workspace/j_YFEIN8EW/HwHarmonyEngine/src/out/musl_64\gen/gpu/ipc/common\gpu_channel.mojom.cc:3251 (discriminator 2)
#10 pc 0000000003073c10 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
gpu::CommandBufferProxyImpl::WaitForGetOffsetInRange(unsigned int, int, int) at /devcloud/ws/sSt7w/workspace/j_YFEIN8EW/HwHarmonyEngine/src/out/musl_64\../../gpu/ipc/client\command_buffer_proxy_impl.cc:317 (discriminator 4)
```

According to the preceding stack analysis, the stack is suspended in the

WaitForGetOffsetInRange

function, indicating that I/O blocking may occur. In this case, you need to search for the thread Chrome_IOThread globally. In this case, the #19 frame is the network interception API provided by the web, and the top-level #02 stack is the service libxxx.so. According to the analysis, when the service side performs network interception on the web, the logic execution takes more than 6 seconds. As a result, the I/O thread is blocked for more than 6 seconds. In this case, the UI thread fails to forward the mojo message, causing the suspension.

```
Tid:59729, Name:Chrome_IOThread
#00 pc 00000000001b9438 /system/lib/ld-musl-aarch64.so.1
#01 pc 00000000001bf5b4 /system/lib/ld-musl-aarch64.so.1
#02 pc 0000000000010a58 /data/storage/el1/bundle/libs/arm64/libxxx.so
#03 pc 0000000000019848 /data/storage/el1/bundle/libs/arm64/libxxx.so
...
#19 pc 0000000004e75bd8 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
OHOS::NWeb::NWebSchemeHandlerFactory::Create(scoped_refptr<CefBrowser>, scoped_refptr<CefFrame>, CefStringBase<CefStringTraitsUTF16> const&, scoped_refptr<CefRequest>) at /devcloud/ws/s9dho/workspace/j_Y9KURQTS/HwHarmonyEngine/src/out/musl_64\../../ohos_nweb/src/cef_delegate\nweb_scheme_handler_factory.cc:150
#20 pc 00000000027f8824 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so
net_service::(anonymous namespace)::InterceptedRequestHandlerWrapper::GetOhosResourceHandlerResult(int, network::ResourceRequest*, scoped_refptr<CefResourceHandler>, base::OnceCallback<void (std::__h::unique_ptr<net_service::ResourceResponse, std::__h::default_delete<net_service::ResourceResponse> >)>) at /devcloud/ws/s9dho/workspace/j_Y9KURQTS/HwHarmonyEngine/src/out/musl_64\../../cef/libcef/browser/net_service\resource_request_handler_wrapper.cc:974 (discriminator 2)
 (inlined by) net_service::(anonymous namespace)::InterceptedRequestHandlerWrapper::GetOhosResourceHandlerResultInIO(int, network::ResourceRequest*, base::OnceCallback<void (std::__h::unique_ptr<net_service::ResourceResponse, std::__h::default_delete<net_service::ResourceResponse> >)>, scoped_refptr<CefResourceHandler>) (.df3920d6276824318412197eb3d7bb61) at /devcloud/ws/s9dho/workspace/j_Y9KURQTS/HwHarmonyEngine/src/out/musl_64\../../cef/libcef/browser/net_service\resource_request_handler_wrapper.cc:1073 (discriminator 4)
```

**Summary**

When this type of problem occurs, analyze the Chrome_IOThread thread and check the call stack of the thread for further analysis.

**Handling suggestion**

For the implementation of the network interception API, you are advised to return the result directly after **start** is called, and call **DidReceiveResponse()** or **DidReceiveData()** to return data after the asynchronous thread completes the operation. For details about how to use the API, see [Intercepting Network Requests Initiated by the Web Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-scheme-handler).

#### Lock Waiting

#### Root Cause

The main thread ArkWeb kernel is affected by the lock held by other services. As a result, the forwarding of mojo messages is blocked, causing the app to suspend and triggering the capture of AppFreeze logs.

#### Problem Analysis

The 3S and 6S stacks of this type of problem are reported in the ArkWeb stack. However, ArkWeb is usually the victim. You need to find the corresponding thread that is waiting for the lock. The stack is generally as follows:

```
Tid:xxx, Name:xxx
#00 pc xxx /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+xx)
#01 pc xxx /system/lib/ld-musl-aarch64.so.1(pthread_cond_timedwait+xx)
...
#xx pc xxx /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(viz::mojom::PAC_FrameSinkManagerProxy::DestroyCompositorFrameSink(viz::PAC_FrameSinkId const&)+xx)
```

The blocked thread stack is as follows:

```
Tid:xxx, Name:xxx
#00 pc xxx /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+xx)
#01 pc xxx /system/lib/ld-musl-aarch64.so.1(pthread_cond_timedwait+xx)
#02 pc xxx /data/storage/el1/bundle/libs/arm64/libc++_shared.so(std::__n1::condition_variable::wait(std::__n1::unique_lock<std::__n1::mutex>&)+xx)
#03 pc xxx /data/storage/el1/bundle/libs/arm64/libc++_shared.so(std::__n1::__shared_mutex_base::lock_shared()+xx)
...
```

You need to find threads such as Chrome_InProcGp, VizCompositorTh, CompositorGpuTh, and Chrome_IOThread to analyze the lock status, check the system or service stack, and analyze whether the lock is improper.

#### Keywords

The stack of a blocked thread usually contains keywords such as mutex and lock. The stacks of 3S and 6S do not contain special keywords.

#### Case Analysis

**Case 1**

**Symptom**

The web page of the app is suspended and crashes 6 seconds later.

**Problem analysis**

The stacks of 3S and 6S are the same, as shown below:

```
Timestamp:2025-06-24 11:22:11:814
Tid:8360, Name:xxx
#00 pc 00000000001b67f8 /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+192)(35064c759de623f1ea3ec0b012a28c3c)
#01 pc 00000000001b87fc /system/lib/ld-musl-aarch64.so.1(__pthread_cond_timedwait+188)(35064c759de623f1ea3ec0b012a28c3c)
#02 pc 0000000004f32180 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(b5f6591c9544815807de591f10430486a42ced64)
base::ConditionVariable::Wait() at /devcloud/ws/s0XHz/workspace/j_BPK0KULN/HwHarmonyEngine/src/out/musl_64\../../base/synchronization\condition_variable_posix.cc:79 (discriminator 2)
...
#13 pc 0000000003bfed38 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(b5f6591c9544815807de591f10430486a42ced64)
viz::mojom::FrameSinkManagerProxy::DestroyCompositorFrameSink(viz::FrameSinkId const&) at /devcloud/ws/s1qK3/workspace/j_SNQMFI5M/HwHarmonyEngine/src/out/musl_64\gen/services/viz/privileged/mojom/compositing\frame_sink_manager.mojom.cc:1387 (discriminator 2)
```

According to the stack top, the blocking occurs in the mojo API. By analyzing the call stack, it is found that the waiting is triggered by DestroyCompositorFrameSink of the viz service. Therefore, check whether the Chrome_InProcGp thread stack is blocked first. It is found that the blocking occurs during the EglWrapper call, and the #02 frame shows that recursive_mutex is being waited for.

```
Tid:8599, Name:Chrome_InProcGp
#00 pc 00000000001b67f8 /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+192)(35064c759de623f1ea3ec0b012a28c3c)
#01 pc 00000000001bc810 /system/lib/ld-musl-aarch64.so.1(__pthread_mutex_timedlock_inner+592)(35064c759de623f1ea3ec0b012a28c3c)
#02 pc 00000000000c4014 /system/lib64/libc++.so(std::__h::recursive_mutex::lock()+8)(a2d45389edece3475c17a1d7fc9a76ec2b697825)
#03 pc 000000000003a788 /system/lib64/libEGL.so(OHOS::EglWrapperDisplay::MakeCurrent(void*, void*, void*)+44)(12088e3ba5a7595b85687e148a8d8bd2)
#04 pc 000000000002ee60 /system/lib64/libEGL.so(eglMakeCurrent+288)(12088e3ba5a7595b85687e148a8d8bd2)
#05 pc 0000000005c87530 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(b5f6591c9544815807de591f10430486a42ced64)
gl::GLContextEGL::MakeCurrentImpl(gl::GLSurface*) at /devcloud/ws/sSt7w/workspace/j_YFEIN8EW/HwHarmonyEngine/src/out/musl_64\../../ui/gl\gl_context_egl.cc:486 (discriminator 6)
#06 pc 00000000062500dc /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(b5f6591c9544815807de591f10430486a42ced64)
gpu::SharedContextState::MakeCurrent(gl::GLSurface*, bool) at /devcloud/ws/sSt7w/workspace/j_YFEIN8EW/HwHarmonyEngine/src/out/musl_64\../../gpu/command_buffer/service\shared_context_state.cc:596 (discriminator 2)
#07 pc 000000000622d278 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(b5f6591c9544815807de591f10430486a42ced64)
gpu::raster::GrCacheController::PurgeGrCache(unsigned long) at /devcloud/ws/sSt7w/workspace/j_YFEIN8EW/HwHarmonyEngine/src/out/musl_64\../../gpu/command_buffer/service\gr_cache_controller.cc:62
#08 pc 00000000030cd728 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(b5f6591c9544815807de591f10430486a42ced64)
base::RepeatingCallback<void ()>::Run() && at /devcloud/ws/sP0jU/workspace/j_HLCVDUC4/HwHarmonyEngine/src/out/musl_64\../../base/functional\callback.h:152 (discriminator 4)
```

Only one thread can hold the EGL lock in a single process. Therefore, search for EglWrapperDisplay and check the calls of other threads.

```
Tid:10052, Name:xxx
#00 pc 00000000001b67f8 /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+192)(35064c759de623f1ea3ec0b012a28c3c)
#01 pc 00000000001b87fc /system/lib/ld-musl-aarch64.so.1(__pthread_cond_timedwait+188)(35064c759de623f1ea3ec0b012a28c3c)
#02 pc 00000000000c11c0 /system/lib64/libc++.so(std::__h::condition_variable::__do_timed_wait(std::__h::unique_lock<std::__h::mutex>&, std::__h::chrono::time_point<std::__h::chrono::system_clock, std::__h::chrono::duration<long long, std::__h::ratio<1l, 1000000000l>>>)+108)(a2d45389edece3475c17a1d7fc9a76ec2b697825)
#03 pc 0000000000056d10 /system/lib64/chipset-pub-sdk/libsurface.z.so(38ecd06f7a8774e8edf4b5cc278015ea)
#04 pc 0000000000048b98 /system/lib64/chipset-pub-sdk/libsurface.z.so(OHOS::BufferQueue::RequestBufferLocked(OHOS::BufferRequestConfig const&, OHOS::sptr<OHOS::BufferExtraData>&, OHOS::IBufferProducer::RequestBufferReturnValue&, std::__h::unique_lock<std::__h::mutex>&)+840)(38ecd06f7a8774e8edf4b5cc278015ea)
#05 pc 0000000000049b1c /system/lib64/chipset-pub-sdk/libsurface.z.so(OHOS::BufferQueue::RequestBuffer(OHOS::BufferRequestConfig const&, OHOS::sptr<OHOS::BufferExtraData>&, OHOS::IBufferProducer::RequestBufferReturnValue&)+272)(38ecd06f7a8774e8edf4b5cc278015ea)
#06 pc 0000000000073a1c /system/lib64/chipset-pub-sdk/libsurface.z.so(OHOS::ProducerSurface::RequestBuffer(OHOS::sptr<OHOS::SurfaceBuffer>&, OHOS::sptr<OHOS::SyncFence>&, OHOS::BufferRequestConfig&)+204)(38ecd06f7a8774e8edf4b5cc278015ea)
#07 pc 000000000006d170 /system/lib64/chipset-pub-sdk/libsurface.z.so(OH_NativeWindow_NativeWindowRequestBuffer+404)(38ecd06f7a8774e8edf4b5cc278015ea)
#08 pc 0000000000416cf8 /vendor/lib64/chipsetsdk/libhvgr_v200.so
#09 pc 000000000037c314 /vendor/lib64/chipsetsdk/libhvgr_v200.so
#10 pc 000000000037d138 /vendor/lib64/chipsetsdk/libhvgr_v200.so
#11 pc 000000000037ce80 /vendor/lib64/chipsetsdk/libhvgr_v200.so(eglSwapBuffers+44)
#12 pc 000000000003bcd8 /system/lib64/libEGL.so(OHOS::EglWrapperDisplay::SwapBuffers(void*)+100)(12088e3ba5a7595b85687e148a8d8bd2)
#13 pc 000000000002f2d0 /system/lib64/libEGL.so(eglSwapBuffers+264)(12088e3ba5a7595b85687e148a8d8bd2)
#14 pc 00000000001f6370 /data/storage/el1/bundle/libs/arm64/libxxx.so(...)
#15 pc 00000000001f50bc /data/storage/el1/bundle/libs/arm64/libxxx.so(...)
#16 pc 000000000022c1d8 /data/storage/el1/bundle/libs/arm64/libxxx.so(...)
#17 pc 0000000000229ed4 /data/storage/el1/bundle/libs/arm64/libxxx.so(...)
```

In this case, it is found that the 10052 thread is suspended when calling the EGL function. Further analysis is required for the corresponding service. You can check the lock status of the specific service SO based on the call stack.

**Troubleshooting suggestion**

Destack the service first. Based on the service stack code, check whether there are services that hold the EGL lock and whether the EGL lock is used properly.

**Case 2**

**Symptom**

The web page of the app is suspended and crashes 6 seconds later.

**Problem analysis**

The stacks of 3S and 6S are as follows:

```
Tid:50027, Name:xxx
#00 pc 00000000001b64c8 /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+148)(16e71a67bfa83c977534a6b3e5f80cee)
#01 pc 00000000001b8518 /system/lib/ld-musl-aarch64.so.1(__pthread_cond_timedwait+168)(16e71a67bfa83c977534a6b3e5f80cee)
#02 pc 0000000005003aa0 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(base::ConditionVariable::Wait()+104)(c2910157af51b9971be1eddcf1d98f0a5dff4dd8)
#03 pc 0000000005027368 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(base::WaitableEvent::TimedWaitImpl(base::TimeDelta)+784)(c2910157af51b9971be1eddcf1d98f0a5dff4dd8)
#04 pc 0000000004fb8960 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(base::WaitableEvent::TimedWait(base::TimeDelta)+96)(c2910157af51b9971be1eddcf1d98f0a5dff4dd8)
#05 pc 0000000004fb88f0 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(base::WaitableEvent::Wait()+16)(c2910157af51b9971be1eddcf1d98f0a5dff4dd8)
#06 pc 000000000526e3d4 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(mojo::(anonymous namespace)::ThreadSafeInterfaceEndpointClientProxy::SendMessageWithResponder(mojo::Message&, std::__h::unique_ptr<mojo::MessageReceiver, std::__h::default_delete<mojo::MessageReceiver>>)+1336)(c2910157af51b9971be1eddcf1d98f0a5dff4dd8)
#07 pc 00000000052766c4 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(mojo::internal::ThreadSafeForwarderBase::AcceptWithResponder(mojo::Message*, std::__h::unique_ptr<mojo::MessageReceiver, std::__h::default_delete<mojo::MessageReceiver>>)+44)(c2910157af51b9971be1eddcf1d98f0a5dff4dd8)
#08 pc 000000000527c084 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(mojo::internal::SendMojoMessage(mojo::MessageReceiverWithResponder&, mojo::Message&, std::__h::unique_ptr<mojo::MessageReceiver, std::__h::default_delete<mojo::MessageReceiver>>)+144)(c2910157af51b9971be1eddcf1d98f0a5dff4dd8)
#09 pc 0000000002fb59a0 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(gpu::mojom::GpuChannelProxy::WaitForGetOffsetInRange(int, unsigned int, int, int, gpu::CommandBuffer::State*)+360)(c2910157af51b9971be1eddcf1d98f0a5dff4dd8)
#10 pc 00000000030b9ad4 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(gpu::CommandBufferProxyImpl::WaitForGetOffsetInRange(unsigned int, int, int)+612)(c2910157af51b9971be1eddcf1d98f0a5dff4dd8)
```

The keyword WaitForGetOffsetInRange is found. Search for Chrome_IOThread globally in the stack logs to find the stack of the thread.

```
Tid:50276, Name:Chrome_IOThread
#00 pc 00000000001b64c8 /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+148)(16e71a67bfa83c977534a6b3e5f80cee)
#01 pc 00000000001b8518 /system/lib/ld-musl-aarch64.so.1(__pthread_cond_timedwait+168)(16e71a67bfa83c977534a6b3e5f80cee)
#02 pc 00000000000c439c /data/storage/el1/bundle/libs/arm64/libc++_shared.so(std::__n1::condition_variable::wait(std::__n1::unique_lock<std::__n1::mutex>&)+20)(1204f957e9c8ca1e5b2539b1755de7e26e4f8e8d)
#03 pc 00000000000ca004 /data/storage/el1/bundle/libs/arm64/libc++_shared.so(std::__n1::__shared_mutex_base::lock_shared()+84)(1204f957e9c8ca1e5b2539b1755de7e26e4f8e8d)
#04 pc 00000000000840cc /data/storage/el1/bundle/libs/arm64/libxxx.so(...)
#05 pc 0000000000089444 /data/storage/el1/bundle/libs/arm64/libxxx.so(...)
#06 pc 0000000000088908 /data/storage/el1/bundle/libs/arm64/libxxx.so(...)
#07 pc 000000000008d00c /data/storage/el1/bundle/libs/arm64/libxxx.so(...)
```

The root cause of this type of problem lies in the native logic of Chromium. A synchronization task needs to be thrown from the UI thread to the GPU-related thread. The web component can be destructed to ensure its lifecycle only after the task is executed and a response is returned. In this case, the mojo synchronization API needs to forward messages through the Chrome_IOThread thread. According to the call stack, the Chrome_IOThread thread is blocked from forwarding messages because the service SO holds the lock and does not release it. As a result, the UI thread is blocked.

**Troubleshooting suggestion**

Destack the service based on the SO file first. Based on the stack code, check whether the service holds the lock and does not release it.

**Case 3**

**Symptom**

The web page of the app is suspended and crashes 6 seconds later.

**Problem analysis**

The stacks of 3S and 6S are the same, as shown below:

```
Tid:1558, Name:xxx
#00 pc 00000000001cc2fc /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+156)(4dcf1315ac91d1611e703e23ab16e8c7)
#01 pc 00000000001ce3cc /system/lib/ld-musl-aarch64.so.1(pthread_cond_timedwait+172)(4dcf1315ac91d1611e703e23ab16e8c7)
#02 pc 00000000047dce28 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(base::PAC_ConditionVariable::Wait()+148)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#03 pc 0000000004818d08 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(base::PAC_WaitableEvent::TimedWaitImpl(base::PAC_TimeDelta)+544)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#04 pc 0000000004782970 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(base::PAC_WaitableEvent::TimedWait(base::PAC_TimeDelta)+160)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#05 pc 00000000047828c0 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(base::PAC_WaitableEvent::Wait()+16)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#06 pc 0000000004bfceec /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(mojo::Wait(mojo::PAC_Handle, unsigned int, unsigned int, PAC_MojoHandleSignalsState*)+268)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#07 pc 00000000038c43c4 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(mojo::Wait(mojo::PAC_Handle, unsigned int, PAC_MojoHandleSignalsState*)+36)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#08 pc 0000000004be1274 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(mojo::PAC_Connector::WaitForIncomingMessage()+60)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#09 pc 0000000004beb3e0 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(mojo::internal::PAC_MultiplexRouter::PAC_InterfaceEndpoint::SyncWatchExclusive(unsigned long)+112)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#10 pc 0000000004be4f18 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(mojo::PAC_InterfaceEndpointClient::SendMessageWithResponder(mojo::PAC_Message*, bool, mojo::PAC_InterfaceEndpointClient::SyncSendMode, std::__Cr::unique_ptr<mojo::PAC_MessageReceiver, std::__Cr::default_delete<mojo::PAC_MessageReceiver>>)+628)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#11 pc 0000000004be5134 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(mojo::PAC_InterfaceEndpointClient::AcceptWithResponder(mojo::PAC_Message*, std::__Cr::unique_ptr<mojo::PAC_MessageReceiver, std::__Cr::default_delete<mojo::PAC_MessageReceiver>>)+32)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#12 pc 0000000004bf84b8 /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(mojo::internal::SendMojoMessage(mojo::PAC_MessageReceiverWithResponder&, mojo::PAC_Message&, std::__Cr::unique_ptr<mojo::PAC_MessageReceiver, std::__Cr::default_delete<mojo::PAC_MessageReceiver>>)+108)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
#13 pc 0000000001ed1b7c /data/storage/el1/bundle/arkwebcore/libs/arm64/libarkweb_engine.so(viz::mojom::PAC_FrameSinkManagerProxy::DestroyCompositorFrameSink(viz::PAC_FrameSinkId const&)+340)(36d1a5650b9ab413653e7fb36581fd2f0610b9aa)
```

According to the stack analysis, the VizCompositorTh thread is found. Further analysis shows that the thread is blocked in the IPC. Therefore, you need to find the thread ID of the peer end. In this case, search for 2178 globally.

```
Tid:2178, Name:VizCompositorTh
#00 pc 000000000018a648 /system/lib/ld-musl-aarch64.so.1(ioctl+164)(4dcf1315ac91d1611e703e23ab16e8c7)
#01 pc 000000000000ecd0 /system/lib64/chipset-sdk-sp/libipc_common.z.so(OHOS::BinderConnector::WriteBinder(unsigned long, void*)+124)(1c998eec085cdb89fa5895a5080a0839)
#02 pc 0000000000072ee4 /system/lib64/chipset-sdk-sp/libipc_single.z.so(OHOS::BinderInvoker::TransactWithDriver(bool)+284)(64a17fcbe779a6da9fa26574ccce2f1e)
#03 pc 000000000007187c /system/lib64/chipset-sdk-sp/libipc_single.z.so(OHOS::BinderInvoker::WaitForCompletion(OHOS::MessageParcel*)+124)(64a17fcbe779a6da9fa26574ccce2f1e)
#04 pc 0000000000070cf0 /system/lib64/chipset-sdk-sp/libipc_single.z.so(OHOS::BinderInvoker::SendRequest(int, unsigned int, OHOS::MessageParcel&, OHOS::MessageParcel&, OHOS::MessageOption&)+620)(64a17fcbe779a6da9fa26574ccce2f1e)
#05 pc 0000000000049b3c /system/lib64/chipset-sdk-sp/libipc_single.z.so(OHOS::IPCObjectProxy::SendRequestInner(bool, unsigned int, OHOS::MessageParcel&, OHOS::MessageParcel&, OHOS::MessageOption&)+272)(64a17fcbe779a6da9fa26574ccce2f1e)
#06 pc 000000000004a588 /system/lib64/chipset-sdk-sp/libipc_single.z.so(OHOS::IPCObjectProxy::SendRequest(unsigned int, OHOS::MessageParcel&, OHOS::MessageParcel&, OHOS::MessageOption&)+216)(64a17fcbe779a6da9fa26574ccce2f1e)
```

Find the peer thread of thread 2178, which is thread 2150. Therefore, search for 2150 globally.

```
BinderCatcher --
    1558:2178 to 1790:2150 code 5004 wait:15.672447500 s frz_state:3,  ns:-1:-1 to -1:-1, debug:1558:2178 to 1790:2150, active_code:0, active_thread=0, pending_async_proc=0
async   5921:6512 to 1558:0 code 13 wait:3.205905625 s frz_state:3,  ns:-1:-1 to -1:-1, debug:5921:6512 to 1558:0, active_code:2, active_thread=2037, pending_async_proc=5921
async   5921:6512 to 1558:0 code 2f wait:3.30637187 s frz_state:3,  ns:-1:-1 to -1:-1, debug:5921:6512 to 1558:0, active_code:2, active_thread=2037, pending_async_proc=5921
```

According to the stack of thread 2150, check the lock status of the following service SO files:

```
Tid:2150, Name:OS_IPC_0_2150
#00 pc 00000000001cc2fc /system/lib/ld-musl-aarch64.so.1(__timedwait_cp+156)(4dcf1315ac91d1611e703e23ab16e8c7)
#01 pc 00000000001ce3cc /system/lib/ld-musl-aarch64.so.1(pthread_cond_timedwait+172)(4dcf1315ac91d1611e703e23ab16e8c7)
#02 pc 00000000000c4984 /system/lib64/chipset-sdk-sp/libc++.so(std::__h::condition_variable::wait(std::__h::unique_lock<std::__h::mutex>&)+32)(4c257fafd66f57a4f1f873163a520100e191a256)
#03 pc 00000000000c55b0 /system/lib64/chipset-sdk-sp/libc++.so(std::__h::__assoc_sub_state::wait()+72)(4c257fafd66f57a4f1f873163a520100e191a256)
#04 pc 0000000000214a2c /system/lib64/libxxx.so(...)
#05 pc 0000000000496770 /system/lib64/libxxx.so(...)
```

**Troubleshooting suggestion**

Check the cause of the peer process blocking based on the stack information of the binder peer process.
