---
title: "Connecting to Stylus Frame Boost"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-stylus-frame-boost-c
fileName: pen-stylus-frame-boost-c
lang: en
section: "Guides and API references > Guides > System > Hardware > Pen Kit > Handwriting Feature Development (C/C++)"
updated: "2026-12-02 11:53:13"
---
# Connecting to Stylus Frame Boost

In API version 26.0.0 and later versions, the stylus frame boost API is added to reduce the stylus writing latency for note apps.

#### Use Cases

When a user uses the writing and drawing function, the corresponding app obtains the type of the touch event on the screen, and calls the stylus frame boost API to reduce the stylus writing latency.

#### API Description

| API Name | Description |
| --- | --- |
| int32_t [HMS_HandWrite_SetRefreshDelayOff](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-c#hms_handwrite_setrefreshdelayoff)(const char* xcomponentId, const bool enable) | Reduces the stylus writing latency. |

#### Development Procedure

The stylus frame boost API needs to register a touch event callback on custom rendering (XComponent) to obtain the type of the current touch event. For details, see [Custom Rendering Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-xcomponent-guidelines).

#### Linking the Dynamic Library in the CMake Script

```
target_include_directories(entry PUBLIC ${HMOS_SDK_NATIVE}/sysroot/usr/include) # Add this command if the header file of stylus frame boost is missing during compilation.
target_link_directories(entry PUBLIC ${HMOS_SDK_NATIVE}/sysroot/usr/lib/aarch64-linux-ohos) # Add this command if a link exception occurs in the stylus frame boost API during compilation.
target_link_libraries(entry PUBLIC libace_napi.z.so libhilog_ndk.z.so libhandwrite_ndk.z.so)
```

#### Modules to Import

```
#include <ace/xcomponent/native_interface_xcomponent.h>
#include <handwrite/native_handwrite_api.h>
#include <hilog/log.h>
```

#### Sample Code

Obtain the type of the current touch event using the [native_handwrite_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-headerfile-declare)HMS_HandWrite_SetRefreshDelayOff() API.

```
#include <ace/xcomponent/native_interface_xcomponent.h>
#include <handwrite/native_handwrite_api.h>
#include <hilog/log.h>

void DispatchTouchEvent(OH_NativeXComponent *xcomponent, void *window)
{
    char id[128] = {};
    uint64_t idBufferSize = sizeof(id);
    if (OH_NativeXComponent_GetXComponentId(xcomponent, id, &idBufferSize) != OH_NATIVEXCOMPONENT_RESULT_SUCCESS) {
        TLOGE("failed to get xcomponent id");
        return;
    }
    std::string xcomponentId(id);
    OH_NativeXComponent_TouchEvent touchEvent;
    if (OH_NativeXComponent_GetTouchEvent(xcomponent, window, &touchEvent) != OH_NATIVEXCOMPONENT_RESULT_SUCCESS) {
        TLOGE("failed to get touch event");
        return;
    }
    int32_t errcode = INT32_MIN;
    if (touchEvent.type == OH_NativeXComponent_TouchEventType::OH_NATIVEXCOMPONENT_DOWN) {
        errcode = HMS_HandWrite_SetRefreshDelayOff(xcomponentId.c_str(), true);
        OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "PenKit", "down error code is %{public}d", errcode);
    } else if (touchEvent.type == OH_NativeXComponent_TouchEventType::OH_NATIVEXCOMPONENT_UP || touchEvent.type == OH_NativeXComponent_TouchEventType::OH_NATIVEXCOMPONENT_CANCEL) {
        errcode = HMS_HandWrite_SetRefreshDelayOff(xcomponentId.c_str(), false);
        OH_LOG_Print(LOG_APP, LOG_INFO, 0x0000, "PenKit", "up or cancel error code is %{public}d", errcode);
    }
}
```
