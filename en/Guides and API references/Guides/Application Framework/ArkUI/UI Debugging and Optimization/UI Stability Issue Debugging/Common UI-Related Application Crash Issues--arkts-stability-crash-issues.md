---
title: "Common UI-Related Application Crash Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-stability-crash-issues
fileName: arkts-stability-crash-issues
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Debugging and Optimization > UI Stability Issue Debugging"
updated: "2026-12-02 11:50:34"
---
# Common UI-Related Application Crash Issues

This document summarizes common ArkUI API misuse scenarios that may cause application crashes, and provides guidance to help you understand the related issues and avoid similar mistakes during development.

#### Premature Release of the OH_NativeXComponent Callback Object

**Symptom**

The application crashes with a cppcrash stack trace resembling the following:

```
Reason:Signal:SIGSEGV(SEGV_ACCERR)@0x0000005c5f09a280

#00 pc 0000000000ac9280 [anon:native_heap:jemalloc]
#01 pc 0000000002615120 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::XComponentPattern::OnSurfaceDestroyed()+468)
#02 pc 0000000002614b18 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::XComponentPattern::OnDetachFromFrameNode(OHOS::Ace::NG::FrameNode*)+88)
#03 pc 0000000000875294 /system/lib64/platformsdk/libace_compatible.z.so(OHOS::Ace::NG::FrameNode::~FrameNode()+264)
```

The final call frame of **libace_compatible.z.so** typically belongs to one of the **XComponentPattern** APIs: **OnSurfaceCreated**, **OnSurfaceChanged**, **OnSurfaceDestroyed**, or **DispatchTouchEvent**. Frame **#00** often points to an invalid address, with **pc** matching the last few digits of the address following **Reason** in the signal line. This indicates a corrupted function pointer.

**Possible Causes**

The application registers a callback object of type [OH_NativeXComponent_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-callback) using [OH_NativeXComponent_RegisterCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_registercallback). Internally, this callback is stored as a raw pointer within the **XComponentPattern**. The callbacks is controlled by the application. If the application destroys the **OH_NativeXComponent_Callback** object prematurely, the pointer becomes invalid, leading to a use-after-free error.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/OynsvfcfSpaHm-8rRomxAA/en-us_image_0000002828669353.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CEB773300EE98718DC0D57B294EF2DB8D6E4683AA9A0163B030A2C553EF9BCB)

**Solution**

The **onSurfaceDestroy** callback is the final callback invoked during the destruction of the **XComponentPattern**; its execution signifies that the component has been destroyed. Therefore, the application must ensure that these callback objects remain valid until after the **onSurfaceDestroy** callback has been executed.

**Reference**

[OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)

#### Premature Release of the OH_NativeXComponent Object

**Symptom**

The application crashes with a cppcrash stack trace resembling the following:

```
#00 pc 00000000000c8b3c /system/lib64/libc++.so(std::__h::basic_string<char, std::__h::char_traits<char>, std::__h::allocator<char>>::basic_string(std::__h::basic_string<char, std::__h::char_traits<char>, std::__h::allocator<char>> const&)+16)
#01 pc 0000000000034f64 /system/lib64/libace_ndk.z.so(OH_NativeXComponent::GetXComponentId(char*, unsigned long*)+76)
#02 pc 00000000000867c0 /data/storage/el1/bundle/libs/arm64/librenderer.so
```

The top of the stack shows frames related to **libace_ndk.z.so(OH_NativeXComponent::XXX...)**, and the subsequent frame is within the application's own shared object (.so).

**Possible Causes**

The application holds a raw pointer to an **OH_NativeXComponent** object. If this object is destroyed but the pointer is still used to invoke methods, a use-after-free crash occurs.

**Solution**

Do not access any **OH_NativeXComponent** APIs after the **onSurfaceDestroy** callback has completed. This callback signals the end of the component's lifecycle.

**Reference**

[OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)

#### Missing Matching @Provide for @Consume

**Symptom**

The application crashes with a JS crash stack trace during initialization.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/TLgrml7PSk2aZqDDGUcgoA/en-us_image_0000002800269472.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=23789E7B0B934930D7C78F7FCD9A4346F6B15EB48F477FFF920EBDF6D82938C5)

**Possible Causes**

The @Consume decorator requires a matching @Provide variable with the same key. If no such @Provide variable exists, initialization fails.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/TPre80i0Qt-AOrEwlzotUw/en-us_image_0000002800109536.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=97517365027EE1AB1B34AB56C726DA8EAF9D8A293875F7EE977100D09FB223E5)

**Solution**

When examining the component tree, ensure that variables decorated with @Provide are defined in ancestor components. These variables are considered state variables provided to descendants. Variables decorated with @Consume are used in descendant components to bind to the variables provided by ancestor components. If the key bound by @Consume is not defined in any ancestor component, it will cause this error. Investigate from the usage perspective.

**Reference**

[@Provider and @Consumer Decorators: Synchronizing Across Component Levels in a Two-Way Manner](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer)

#### Incorrect Data Source Type for @Link

**Symptom**

The application crashes with a JS crash stack trace during initialization.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/y1af8mKbQlmtd6AsCl4ayQ/en-us_image_0000002828549429.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4228822DD5500B2C73E17CDE7DD2D54E821F057B4CFFD0B4A6DB471C0EF372F)

Starting from API version 23, validation of the @Link data source is enhanced. A runtime error that previously occurred is now detected as a compilation error.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/IS36g1y_TtqHpbLFpilP9w/en-us_image_0000002828669355.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F8919301074C92CAEC39FE517368C8464A836E2F37EF23DA9B43AA2FB7A4FF2)

**Possible Causes**

During initialization, @Link registers itself with the parent component and calls the parent component's **addSubscriber** API. If the type of the data source does not exactly match the type of the @Link variable, or if a constant is used to initialize @Link, this API cannot be called, resulting in an "is not callable" error.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/zcpV2zMYQEiTbzDV0cOJUg/en-us_image_0000002800269474.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED023DBC77905CF4C629F1F781D1CFD33E0EBD83D54B3EBF38B0815FDB505ADA)

**Solution**

Verify that the data source bound to @Link is a state variable and that its type matches the @Link declaration.

**Reference**

[@Link Decorator: Implementing Two-Way Synchronization Between Parent and Child Components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link)

#### Missing allowOverride in @Provide Declaration

**Symptom**

The application crashes with a JS crash stack trace during initialization.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/HY2ja-ngTGWXZW-E2qC9bQ/en-us_image_0000002800109538.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD240D59888FB8BBDA66002D3BA29E9606A369CB5D539C77FE59A4AA5EEB06BF)

**Possible Causes**

Overriding an @Provide variable requires the declaration of **allowOverride**. After declaration, both the alias and the property name can be overridden. If **allowOverride** is not declared and a duplicate alias or property name exists, it will cause an error (duplicate @Provide property with name xxxxx).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/0BXtdKRhQ9mwk7VSHgYyiQ/en-us_image_0000002828549431.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3990020A28150BAD74ED50FE0A3C2E5792887D63AEBAEC41BFDCE360205E1B8)

**Solution**

Use **allowOverride** when declaring @Provide variables that may be overridden. This enables child components using @Consume to bind to the nearest matching @Provide in the hierarchy based on the alias or property name.

**Reference**

[@Provider and @Consumer Decorators: Synchronizing Across Component Levels in a Two-Way Manner](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer)
