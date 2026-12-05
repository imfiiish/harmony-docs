---
title: "Using WindowManager to Manage Multimodal Input Events (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-window-event-filter
fileName: native-window-event-filter
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Window Manager > Other Development Scenarios"
updated: "2026-12-02 11:51:03"
---
# Using WindowManager to Manage Multimodal Input Events (C/C++)

#### When to Use

[WindowManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-windowmanager) provides application window management capabilities. It currently supports filtering various multimodal input events ([Input_KeyEvent (key input event)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-keyevent), [Input_MouseEvent (mouse input event)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-mouseevent), and [Input_TouchEvent (touch input event)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-touchevent)). This document uses key input event filtering as an example. In addition, it supports injecting multimodal [Input_TouchEvent (touch input event)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-touchevent) into a target window. For the specific development steps, see the following sections.

#### Filtering Multimodal Key Input Events

You can use the capability provided by the WindowManager module to intercept key input events so that they are not distributed to internal components of your application.

#### Linking the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libnative_window_manager.so libohinput.so)
```

#### API Usage Instructions

| API | Description |
| --- | --- |
| [OH_NativeWindowManager_KeyEventFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-window-event-filter-h#oh_nativewindowmanager_keyeventfilter) | Defines the filter function for multimodal key events. |
| [OH_NativeWindowManager_RegisterKeyEventFilter(int32_t windowId, OH_NativeWindowManager_KeyEventFilter keyEventFilter)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-window-event-filter-h#oh_nativewindowmanager_registerkeyeventfilter) | Registers a key event filter for the specified window. |
| [OH_NativeWindowManager_UnregisterKeyEventFilter(int32_t windowId)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-window-event-filter-h#oh_nativewindowmanager_unregisterkeyeventfilter) | Unregisters the key event filter of the specified window. |

- After an application window is created, bind a key event filter using the window ID.
- The key event filter is triggered only when the application window receives a key event.
- If the key event filter returns true, the event is intercepted; if it returns false, the event is not intercepted.
- Only one key event filter can be registered for the same window ID. The last registered filter overwrites the previously registered one. To filter a multi-key combination, you are advised to process it in a single filter.

#### Injecting Multimodal Touch Events into the Target Window

Use the capabilities provided by the WindowManager module to inject touch input events into a specified window. Only windows in the same process are supported. This operation does not trigger window focus, z-order changes, or drag operations; the events are sent directly to ArkUI.

#### Linking the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libnative_window_manager.so libohinput.so)
```

#### Available APIs

| API | Description |
| --- | --- |
| [OH_WindowManager_InjectTouchEvent(int32_t windowId, Input_TouchEvent* touchEvent, int32_t windowX, int32_t windowY)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-window-h#oh_windowmanager_injecttouchevent) | Injects a touch event into the specified window. |

- Construct event parameters and inject the event into the target window ID.
- Only injection into windows in the same process is supported. Injection does not trigger changes in window focus, z-order, or dragging; events are sent directly to ArkUI.
- The API must be called after the UI of the specified window has been loaded.
- Complete validation of the window and the multimodal touch input event to ensure that the event parameters are correct, and then send the event to ArkUI. The specific parameters are described below:
  | Name | Description |
  | --- | --- |
  | windowId | ID of the target window. Only windows within the same process are supported. Otherwise, error code 1300002 is returned. The window must have completed UI loading. Otherwise, error code 1300003 is returned. |
  | touchEvent | Pointer to the multimodal touch event. For details, see [Input_TouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-input-input-touchevent). The event is defined in **oh_input_manager.h**. Call [OH_Input_CreateTouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createtouchevent) to create a touchEvent object, and call [OH_Input_DestroyTouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroytouchevent) to destroy the object after use. For specific parameter details, see the table below. |
  | windowX | X coordinate of the event relative to the target window. The parameter must be a non-negative integer; otherwise, error code 1300003 is returned. |
  | windowY | Y coordinate of the event relative to the target window. The parameter must be a non-negative integer; otherwise, error code 1300003 is returned. |

The specific parameters of the touchEvent multimodal touch input event are described as follows:

| Name | API | Description |
| --- | --- | --- |
| action | [OH_Input_SetTouchEventAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_settoucheventaction) | Event action. The default value is **0**. Only the following actions are supported: - **0**: cancel, indicating a cancel event. - **1**: down, indicating a press-down event. - **2**: move, indicating a move event. - **3**: up, indicating a lift event. - For other actions, error code 1300003 is returned. |
| id | [OH_Input_SetTouchEventFingerId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_settoucheventfingerid) | Finger ID. The default value is **0**. The parameter must be a non-negative integer; otherwise, error code 1300003 is returned. |
| displayX | [OH_Input_SetTouchEventDisplayX](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_settoucheventdisplayx) | X coordinate of the event relative to the screen. The default value is **0**. The parameter must be a non-negative integer; otherwise, error code 1300003 is returned. It is recommended that the value of this parameter be the same as that of **windowX**, although inconsistency will not return an error code. Only the input parameter's range is verified. You are advised to use [getWindowProperties()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowproperties9) to obtain the **windowRect** property and calculate the corresponding **windowX** by subtracting the horizontal coordinate of the window's top-left corner in **windowRect** from **displayX**. |
| displayY | [OH_Input_SetTouchEventDisplayY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_settoucheventdisplayy) | Y coordinate of the event relative to the screen. The default value is **0**. The parameter must be a non-negative integer; otherwise, error code 1300003 is returned. It is recommended that the value of this parameter be the same as that of **windowY**, although inconsistency will not return an error code. Only the input parameter's range is verified. You are advised to use [getWindowProperties()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowproperties9) to obtain the **windowRect** property and calculate the corresponding **windowY** by subtracting the vertical coordinate of the window's top-left corner in **windowRect** from **displayY**. |
| actionTime | [OH_Input_SetTouchEventActionTime](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_settoucheventactiontime) | Indicates the timestamp. The default value is -1. |
| windowId | [OH_Input_SetTouchEventWindowId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_settoucheventwindowid) | Window ID for event injection. The default value is **-1**. If the parameter is not the default value and does not match **windowId** in [OH_WindowManager_InjectTouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-window-h#oh_windowmanager_injecttouchevent), the input parameter is considered invalid. |
| displayId | [OH_Input_SetTouchEventDisplayId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_settoucheventdisplayid) | Display ID for event injection. The default value is **-1**. There are no restrictions, but you are advised to ensure that the display ID matches the window ID in [OH_WindowManager_InjectTouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-window-h#oh_windowmanager_injecttouchevent). You are advised to call [getWindowProperties()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowproperties9) to obtain the **displayId** property. |

#### Example

The following sample code describes how to inject multimodal touch input events into a target window, using a single event injection as an example.

```
#include "napi/native_api.h"
#include "window_manager/oh_window.h"
#include "multimodalinput/oh_input_manager.h"

const int32_t ARGS_TWO = 2;
const int32_t ARGS_THREE = 3;
const int32_t ARGS_FOUR = 4;
const int32_t ARGS_FIVE = 5;
const int32_t ARGS_SIX = 6;
const int32_t ARGS_SEVEN = 7;
const int32_t ARGS_EIGHT = 8;
const int32_t ARGS_NINE = 9;
const int32_t ARGS_TEN = 10;

static napi_value injectEvent(napi_env env, napi_callback_info info)
{
    size_t argc = ARGS_TEN;
    napi_value args[ARGS_TEN] = {nullptr};
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);

    int32_t windowId;
    napi_get_value_int32(env, args[0], &windowId);

    int32_t displayId;
    napi_get_value_int32(env, args[1], &displayId);

    int32_t windowX;
    napi_get_value_int32(env, args[ARGS_TWO], &windowX);

    int32_t windowY;
    napi_get_value_int32(env, args[ARGS_THREE], &windowY);

    int32_t action;
    napi_get_value_int32(env, args[ARGS_FOUR], &action);

    int32_t fingerId;
    napi_get_value_int32(env, args[ARGS_FIVE], &fingerId);

    int32_t displayX;
    napi_get_value_int32(env, args[ARGS_SIX], &displayX);

    int32_t displayY;
    napi_get_value_int32(env, args[ARGS_SEVEN], &displayY);

    int32_t actionTime;
    napi_get_value_int32(env, args[ARGS_EIGHT], &actionTime);

    int32_t TE_WindowId;
    napi_get_value_int32(env, args[ARGS_NINE], &TE_WindowId);
    
    // Construct a multimodal event touchEvent.
    Input_TouchEvent* touchEvent = OH_Input_CreateTouchEvent();
    OH_Input_SetTouchEventAction(touchEvent, action);
    OH_Input_SetTouchEventFingerId(touchEvent, fingerId);
    OH_Input_SetTouchEventDisplayX(touchEvent, displayX);
    OH_Input_SetTouchEventDisplayY(touchEvent, displayY);
    OH_Input_SetTouchEventActionTime(touchEvent, actionTime);
    OH_Input_SetTouchEventWindowId(touchEvent, TE_WindowId);
    OH_Input_SetTouchEventDisplayId(touchEvent, displayId);

    // Inject a multimodal touch event into the window corresponding to windowId.
    auto res = OH_WindowManager_InjectTouchEvent(windowId, touchEvent, windowX, windowY);

    // Destroy the object after using touchEvent.
    OH_Input_DestroyTouchEvent(&touchEvent);
    
    napi_value errCode;
    napi_create_int32(env, res, &errCode);
    return errCode;
}

EXTERN_C_START
static napi_value Init(napi_env env, napi_value exports)
{
    napi_property_descriptor desc[] = {
        {"injectEvent", nullptr, injectEvent, nullptr, nullptr, nullptr, napi_default, nullptr}};
    napi_define_properties(env, exports, sizeof(desc) / sizeof(desc[0]), desc);
    return exports;
}
EXTERN_C_END
```
