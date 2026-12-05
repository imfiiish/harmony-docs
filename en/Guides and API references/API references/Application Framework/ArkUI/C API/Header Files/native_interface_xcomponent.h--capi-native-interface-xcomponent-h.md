---
title: "native_interface_xcomponent.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h
fileName: capi-native-interface-xcomponent-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Header Files"
updated: "2026-12-02 11:58:29"
---
# native_interface_xcomponent.h

#### Overview

Declares the APIs for accessing Native XComponent features. Native XComponent provides capabilities such as surface lifecycle management, touch events, mouse events, key events, frame rate control, AI image analysis, and accessibility access. It is suitable for scenarios where self-rendered content (such as game rendering and media playback) needs to be embedded in ArkUI.

**File to include**: <ace/xcomponent/native_interface_xcomponent.h>

**Library**: libace_ndk.z.so

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Since**: 8

**Related module**: [OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)

**Sample**: [NativeXComponentSample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NativeXComponentSample)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_NativeXComponent_HistoricalPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-historicalpoint) | OH_NativeXComponent_HistoricalPoint | Represents a historical touch point. |
| [OH_NativeXComponent_TouchPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-touchpoint) | OH_NativeXComponent_TouchPoint | Describes the touch point of the touch event. |
| [OH_NativeXComponent_TouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-touchevent) | OH_NativeXComponent_TouchEvent | Describes the touch event. |
| [OH_NativeXComponent_MouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-mouseevent) | OH_NativeXComponent_MouseEvent | Describes the mouse event. |
| [OH_NativeXComponent_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-callback) | OH_NativeXComponent_Callback | Registers callbacks for the surface lifecycle and touch event. |
| [OH_NativeXComponent_MouseEvent_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-mouseevent-callback) | OH_NativeXComponent_MouseEvent_Callback | Registers callbacks for the mouse event. |
| [OH_NativeXComponent_ExpectedRateRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-expectedraterange) | OH_NativeXComponent_ExpectedRateRange | Defines the expected frame rate range. |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) | OH_NativeXComponent | Provides an encapsulated **OH_NativeXComponent** instance. |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent) | OH_NativeXComponent_KeyEvent | Provides an encapsulated **OH_NativeXComponent_KeyEvent** instance. |
| [OH_NativeXComponent_ExtraMouseEventInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-extramouseeventinfo) | OH_NativeXComponent_ExtraMouseEventInfo | Provides an encapsulated instance of extended mouse event information. |
| [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) | OH_ArkUI_SurfaceHolder | Provides an encapsulated **OH_ArkUI_SurfaceHolder** instance. |
| [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) | OH_ArkUI_SurfaceCallback | Defines surface lifecycle callback functions. |
| [NativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-nativewindow) | OHNativeWindow | Provides an encapsulated **NativeWindow** instance. |
| [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig) | ArkUI_XComponentSurfaceConfig | Defines the surface configuration for the **XComponent**, which specifies whether the **XComponent**'s surface should be treated as opaque during rendering. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [anonymous](#anonymous) | - | Enumerates API execution result states. |
| [ArkUI_XComponent_ImageAnalyzerState](#arkui_xcomponent_imageanalyzerstate) | ArkUI_XComponent_ImageAnalyzerState | Enumerates the AI image analyzer state codes of the **XComponent**. |
| [OH_NativeXComponent_TouchEventType](#oh_nativexcomponent_toucheventtype) | OH_NativeXComponent_TouchEventType | Enumerates the touch event types. |
| [OH_NativeXComponent_TouchPointToolType](#oh_nativexcomponent_touchpointtooltype) | OH_NativeXComponent_TouchPointToolType | Enumerates the touch point tool types. |
| [OH_NativeXComponent_EventSourceType](#oh_nativexcomponent_eventsourcetype) | OH_NativeXComponent_EventSourceType | Enumerates the event source types. |
| [OH_NativeXComponent_MouseEventAction](#oh_nativexcomponent_mouseeventaction) | OH_NativeXComponent_MouseEventAction | Enumerates the mouse event actions. |
| [OH_NativeXComponent_MouseEventButton](#oh_nativexcomponent_mouseeventbutton) | OH_NativeXComponent_MouseEventButton | Enumerates the mouse event buttons. |
| [OH_NativeXComponent_TouchEvent_SourceTool](#oh_nativexcomponent_touchevent_sourcetool) | OH_NativeXComponent_TouchEvent_SourceTool | Enumerates the source tool types of touch events. |

#### Macros

| Name | Description |
| --- | --- |
| OH_NATIVE_XCOMPONENT_OBJ ("__NATIVE_XCOMPONENT_OBJ__") | Native **XComponent** instance. |
| OH_NATIVE_XCOMPONENT_MAX_TOUCH_POINTS_NUMBER 10 | Maximum number of identifiable touch points in a touch event. |

#### Functions

| Name | Description |
| --- | --- |
| [int32_t OH_NativeXComponent_GetXComponentId(OH_NativeXComponent* component, char* id, uint64_t* size)](#oh_nativexcomponent_getxcomponentid) | Obtains the ID of ArkUI XComponent. |
| [int32_t OH_NativeXComponent_GetXComponentSize(OH_NativeXComponent* component, const void* window, uint64_t* width, uint64_t* height)](#oh_nativexcomponent_getxcomponentsize) | Obtains the size of the surface held by the ArkUI XComponent. |
| [int32_t OH_NativeXComponent_GetXComponentOffset(OH_NativeXComponent* component, const void* window, double* x, double* y)](#oh_nativexcomponent_getxcomponentoffset) | Obtains the offset of the surface held by the XComponent relative to the upper left corner of its parent component. |
| [int32_t OH_NativeXComponent_GetTouchEvent(OH_NativeXComponent* component, const void* window, OH_NativeXComponent_TouchEvent* touchEvent)](#oh_nativexcomponent_gettouchevent) | Obtains the touch event scheduled by the ArkUI XComponent. |
| [int32_t OH_NativeXComponent_GetTouchPointToolType(OH_NativeXComponent* component, uint32_t pointIndex, OH_NativeXComponent_TouchPointToolType* toolType)](#oh_nativexcomponent_gettouchpointtooltype) | Obtains the ArkUI XComponent touch point tool type. |
| [int32_t OH_NativeXComponent_GetTouchPointTiltX(OH_NativeXComponent* component, uint32_t pointIndex, float* tiltX)](#oh_nativexcomponent_gettouchpointtiltx) | Obtains the angle between the Y-Z plane of the ArkUI XComponent touch point and the x-axis. |
| [int32_t OH_NativeXComponent_GetTouchPointTiltY(OH_NativeXComponent* component, uint32_t pointIndex, float* tiltY)](#oh_nativexcomponent_gettouchpointtilty) | Obtains the angle between the X-Z plane of the ArkUI XComponent touch point and the y-axis. |
| [int32_t OH_NativeXComponent_GetTouchPointWindowX(OH_NativeXComponent* component, uint32_t pointIndex, float* windowX)](#oh_nativexcomponent_gettouchpointwindowx) | Obtains the x-coordinate of the touch point relative to the upper left corner of the application window where the ArkUI XComponent is located. |
| [int32_t OH_NativeXComponent_GetTouchPointWindowY(OH_NativeXComponent* component, uint32_t pointIndex, float* windowY)](#oh_nativexcomponent_gettouchpointwindowy) | Obtains the y-coordinate of the touch point relative to the upper left corner of the application window where the ArkUI XComponent is located. |
| [int32_t OH_NativeXComponent_GetTouchPointDisplayX(OH_NativeXComponent* component, uint32_t pointIndex, float* displayX)](#oh_nativexcomponent_gettouchpointdisplayx) | Obtains the x-coordinate of the touch point relative to the upper left corner of the screen where the ArkUI XComponent is located. |
| [int32_t OH_NativeXComponent_GetTouchPointDisplayY(OH_NativeXComponent* component, uint32_t pointIndex, float* displayY)](#oh_nativexcomponent_gettouchpointdisplayy) | Obtains the y-coordinate of the touch point relative to the upper left corner of the screen where the ArkUI XComponent is located. |
| [int32_t OH_NativeXComponent_GetHistoricalPoints(OH_NativeXComponent* component, const void* window, int32_t* size, OH_NativeXComponent_HistoricalPoint** historicalPoints)](#oh_nativexcomponent_gethistoricalpoints) | Obtains the historical point information of the current **XComponent** touch event. Some input devices report touch points at a very high frequency (up to once every 1 ms). Reporting to the application at this frequency would cause redundancy, so the touch event is reported to the application only once per frame. All touch points reported in the current frame are saved as historical points. If the application needs to process this data directly, it can call this API to obtain the historical point information. |
| [int32_t OH_NativeXComponent_GetMouseEvent(OH_NativeXComponent* component, const void* window, OH_NativeXComponent_MouseEvent* mouseEvent)](#oh_nativexcomponent_getmouseevent) | Obtains the mouse event scheduled by the ArkUI XComponent. |
| [int32_t OH_NativeXComponent_RegisterCallback(OH_NativeXComponent* component, OH_NativeXComponent_Callback* callback)](#oh_nativexcomponent_registercallback) | Registers surface lifecycle and touch event callbacks for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [int32_t OH_NativeXComponent_RegisterMouseEventCallback(OH_NativeXComponent* component, OH_NativeXComponent_MouseEvent_Callback* callback)](#oh_nativexcomponent_registermouseeventcallback) | Registers a mouse event callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [int32_t OH_NativeXComponent_GetExtraMouseEventInfo(OH_NativeXComponent* component, OH_NativeXComponent_ExtraMouseEventInfo** extraMouseEventInfo)](#oh_nativexcomponent_getextramouseeventinfo) | Obtains extended mouse event information from this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. This API must be called during the execution of the mouse event callback (registered via **OH_NativeXComponent_RegisterMouseEventCallback**). |
| [int32_t OH_NativeXComponent_GetMouseEventModifierKeyStates (OH_NativeXComponent_ExtraMouseEventInfo* extraMouseEventInfo, uint64_t* keys)](#oh_nativexcomponent_getmouseeventmodifierkeystates) | Obtains the state of modifier keys from an [OH_NativeXComponent_ExtraMouseEventInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-extramouseeventinfo) instance. |
| [int32_t OH_NativeXComponent_RegisterFocusEventCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, void* window))](#oh_nativexcomponent_registerfocuseventcallback) | Registers a focus event callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [int32_t OH_NativeXComponent_RegisterKeyEventCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, void* window))](#oh_nativexcomponent_registerkeyeventcallback) | Registers a key event callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. The callback registered by this API has no return value and cannot control whether the key event continues to be distributed. To intercept key events, use [OH_NativeXComponent_RegisterKeyEventCallbackWithResult](#oh_nativexcomponent_registerkeyeventcallbackwithresult). |
| [int32_t OH_NativeXComponent_RegisterBlurEventCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, void* window))](#oh_nativexcomponent_registerblureventcallback) | Registers a blur event callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [int32_t OH_NativeXComponent_GetKeyEvent(OH_NativeXComponent* component, OH_NativeXComponent_KeyEvent** keyEvent)](#oh_nativexcomponent_getkeyevent) | Obtains the key event scheduled by the ArkUI XComponent. |
| [int32_t OH_NativeXComponent_GetKeyEventAction(OH_NativeXComponent_KeyEvent* keyEvent, OH_NativeXComponent_KeyAction* action)](#oh_nativexcomponent_getkeyeventaction) | Obtains the action of the specified key event. |
| [int32_t OH_NativeXComponent_GetKeyEventCode(OH_NativeXComponent_KeyEvent* keyEvent, OH_NativeXComponent_KeyCode* code)](#oh_nativexcomponent_getkeyeventcode) | Obtains the key code of the specified key event. |
| [int32_t OH_NativeXComponent_GetKeyEventSourceType(OH_NativeXComponent_KeyEvent* keyEvent, OH_NativeXComponent_EventSourceType* sourceType)](#oh_nativexcomponent_getkeyeventsourcetype) | Obtains the source type of the specified key event. |
| [int32_t OH_NativeXComponent_GetKeyEventDeviceId(OH_NativeXComponent_KeyEvent* keyEvent, int64_t* deviceId)](#oh_nativexcomponent_getkeyeventdeviceid) | Obtains the device ID of the specified key event. |
| [int32_t OH_NativeXComponent_GetKeyEventTimestamp(OH_NativeXComponent_KeyEvent* keyEvent, int64_t* timestamp)](#oh_nativexcomponent_getkeyeventtimestamp) | Obtains the timestamp of the specified key event. |
| [int32_t OH_NativeXComponent_GetKeyEventModifierKeyStates(OH_NativeXComponent_KeyEvent* keyEvent, uint64_t* keys)](#oh_nativexcomponent_getkeyeventmodifierkeystates) | Obtains the state of modifier keys from a key event. |
| [int32_t OH_NativeXComponent_GetKeyEventNumLockState(OH_NativeXComponent_KeyEvent* keyEvent, bool* isNumLockOn)](#oh_nativexcomponent_getkeyeventnumlockstate) | Obtains the state of the NumLock key from a key event. |
| [int32_t OH_NativeXComponent_GetKeyEventCapsLockState(OH_NativeXComponent_KeyEvent* keyEvent, bool* isCapsLockOn)](#oh_nativexcomponent_getkeyeventcapslockstate) | Obtains the state of the CapsLock key from a key event. |
| [int32_t OH_NativeXComponent_GetKeyEventScrollLockState(OH_NativeXComponent_KeyEvent* keyEvent, bool* isScrollLockOn)](#oh_nativexcomponent_getkeyeventscrolllockstate) | Obtains the state of the ScrollLock key from a key event. |
| [int32_t OH_NativeXComponent_SetExpectedFrameRateRange(OH_NativeXComponent* component, OH_NativeXComponent_ExpectedRateRange* range)](#oh_nativexcomponent_setexpectedframeraterange) | Sets the expected frame rate range. This API is applicable to scenarios where operations are performed through the **OH_NativeXComponent** pointer. If **XComponent** is created using **NativeNode** (**ArkUI_NodeHandle**), use [OH_ArkUI_XComponent_SetExpectedFrameRateRange](#oh_arkui_xcomponent_setexpectedframeraterange). |
| [int32_t OH_NativeXComponent_RegisterOnFrameCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, uint64_t timestamp, uint64_t targetTimestamp))](#oh_nativexcomponent_registeronframecallback) | Registers the display update callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance and enables the callback for each frame. |
| [int32_t OH_NativeXComponent_UnregisterOnFrameCallback(OH_NativeXComponent* component)](#oh_nativexcomponent_unregisteronframecallback) | Unregisters the display update callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance and disables the callback for each frame. |
| [int32_t OH_NativeXComponent_AttachNativeRootNode(OH_NativeXComponent* component, ArkUI_NodeHandle root)](#oh_nativexcomponent_attachnativerootnode) | Attaches the UI component created through ArkUI native APIs to the current **XComponent**. **Call in pair:** When the attached component is no longer needed, [OH_NativeXComponent_DetachNativeRootNode](#oh_nativexcomponent_detachnativerootnode) must be called to detach it. |
| [int32_t OH_NativeXComponent_DetachNativeRootNode(OH_NativeXComponent* component, ArkUI_NodeHandle root)](#oh_nativexcomponent_detachnativerootnode) | Detaches the native component of ArkUI from this **OH_NativeXComponent** instance. |
| [int32_t OH_NativeXComponent_RegisterUIInputEventCallback(OH_NativeXComponent *component, void (*callback)(OH_NativeXComponent *component, ArkUI_UIInputEvent *event,ArkUI_UIInputEvent_Type type),ArkUI_UIInputEvent_Type type)](#oh_nativexcomponent_registeruiinputeventcallback) | Registers a UI input event callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance and enables this callback to be invoked when a UI input event is received. Currently, only axis events are supported. |
| [int32_t OH_NativeXComponent_RegisterOnTouchInterceptCallback(OH_NativeXComponent* component, HitTestMode (*callback)(OH_NativeXComponent* component, ArkUI_UIInputEvent* event))](#oh_nativexcomponent_registerontouchinterceptcallback) | Registers a custom event intercept callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance and enables the callback to be invoked during hit testing. This API is applicable to scenarios where touch event distribution logic needs to be customized, such as preventing touch events from being passed to child components or deciding the event consumption policy based on custom conditions. The event object obtained through this callback does not support **UIInput**-related information operation APIs. It is recommended to switch to the [NODE_ON_TOUCH_INTERCEPT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#arkui_nodeeventtype) general event registered on the native node instead. |
| [int32_t OH_NativeXComponent_SetNeedSoftKeyboard(OH_NativeXComponent* component, bool needSoftKeyboard)](#oh_nativexcomponent_setneedsoftkeyboard) | Sets whether the soft keyboard is required for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [int32_t OH_NativeXComponent_RegisterSurfaceShowCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, void* window))](#oh_nativexcomponent_registersurfaceshowcallback) | Registers a surface show callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. This callback is triggered when the application window returns from the background to the foreground. For **XComponent** created based on **NativeNode** (**ArkUI_NodeHandle**), it is recommended to use [OH_ArkUI_SurfaceCallback_SetSurfaceShowEvent](#oh_arkui_surfacecallback_setsurfaceshowevent). |
| [int32_t OH_NativeXComponent_RegisterSurfaceHideCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, void* window))](#oh_nativexcomponent_registersurfacehidecallback) | Registers a surface hiding callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. This callback is invoked after the application is switched to the background. |
| [int32_t OH_NativeXComponent_GetTouchEventSourceType(OH_NativeXComponent* component, int32_t pointId, OH_NativeXComponent_EventSourceType* sourceType)](#oh_nativexcomponent_gettoucheventsourcetype) | Obtains the touch event source type of an ArkUI XComponent instance. |
| [OH_NativeXComponent* OH_NativeXComponent_GetNativeXComponent(ArkUI_NodeHandle node)](#oh_nativexcomponent_getnativexcomponent) | Obtains a pointer of the [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) type based on the specified component instance created by the native API. |
| [int32_t OH_NativeXComponent_GetNativeAccessibilityProvider(OH_NativeXComponent* component, ArkUI_AccessibilityProvider** handle)](#oh_nativexcomponent_getnativeaccessibilityprovider) | Obtains the accessibility provider handle for an ArkUI XComponent. The handle is an address (double-pointer) used to receive the returned instance pointer. |
| [int32_t OH_NativeXComponent_RegisterKeyEventCallbackWithResult(OH_NativeXComponent* component, bool (*callback)(OH_NativeXComponent* component, void* window))](#oh_nativexcomponent_registerkeyeventcallbackwithresult) | Registers a key event callback with a return value for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. Unlike [OH_NativeXComponent_RegisterKeyEventCallback](#oh_nativexcomponent_registerkeyeventcallback), all key event callbacks registered through this API must return a result, that is, **true** or **false**. When the return value is **true**, the event will not be distributed further; when the return value is **false**, the event will continue to be distributed according to the event processing flow. Use this API if you need to control whether the key event continues to be distributed. If you only need to listen for key events, use **OH_NativeXComponent_RegisterKeyEventCallback**. |
| [int32_t OH_ArkUI_XComponent_StartImageAnalyzer(ArkUI_NodeHandle node, void* userData, void (*callback)(ArkUI_NodeHandle node, ArkUI_XComponent_ImageAnalyzerState statusCode, void* userData))](#oh_arkui_xcomponent_startimageanalyzer) | Starts image AI analysis for this **XComponent** instance. This API is applicable to scenarios where image intelligent recognition features need to be provided in the application. The image AI analysis capability must be enabled before use. |
| [int32_t OH_ArkUI_XComponent_StopImageAnalyzer(ArkUI_NodeHandle node)](#oh_arkui_xcomponent_stopimageanalyzer) | Stops image AI analysis for this **XComponent** instance. The image AI analysis capability must be enabled before use. **Call in pair:** This API is the paired API of **OH_ArkUI_XComponent_StartImageAnalyzer**. After calling **StartImageAnalyzer** to start the analysis, call this API to stop the analysis and release related resources when the analysis is complete or no longer needed. |
| [OH_ArkUI_SurfaceHolder* OH_ArkUI_SurfaceHolder_Create(ArkUI_NodeHandle node)](#oh_arkui_surfaceholder_create) | Creates an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) object for an **XComponent**. |
| [void OH_ArkUI_SurfaceHolder_Dispose(OH_ArkUI_SurfaceHolder* surfaceHolder)](#oh_arkui_surfaceholder_dispose) | Disposes of an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) object. |
| [int32_t OH_ArkUI_SurfaceHolder_SetUserData(OH_ArkUI_SurfaceHolder* surfaceHolder, void* userData)](#oh_arkui_surfaceholder_setuserdata) | Stores custom data in an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |
| [void* OH_ArkUI_SurfaceHolder_GetUserData(OH_ArkUI_SurfaceHolder* surfaceHolder)](#oh_arkui_surfaceholder_getuserdata) | Obtains the custom data stored in an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |
| [OH_ArkUI_SurfaceCallback* OH_ArkUI_SurfaceCallback_Create()](#oh_arkui_surfacecallback_create) | Creates an [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) object. |
| [void OH_ArkUI_SurfaceCallback_Dispose(OH_ArkUI_SurfaceCallback* callback)](#oh_arkui_surfacecallback_dispose) | Disposes of an [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) object. |
| [void OH_ArkUI_SurfaceCallback_SetSurfaceCreatedEvent(OH_ArkUI_SurfaceCallback* callback,void (*onSurfaceCreated)(OH_ArkUI_SurfaceHolder* surfaceHolder))](#oh_arkui_surfacecallback_setsurfacecreatedevent) | Sets the creation callback event in the surface lifecycle callbacks. |
| [void OH_ArkUI_SurfaceCallback_SetSurfaceChangedEvent(OH_ArkUI_SurfaceCallback* callback,void (*onSurfaceChanged)(OH_ArkUI_SurfaceHolder* surfaceHolder, uint64_t width, uint64_t height))](#oh_arkui_surfacecallback_setsurfacechangedevent) | Sets the size change callback event in the surface lifecycle callbacks. |
| [void OH_ArkUI_SurfaceCallback_SetSurfaceDestroyedEvent(OH_ArkUI_SurfaceCallback* callback,void (*onSurfaceDestroyed)(OH_ArkUI_SurfaceHolder* surfaceHolder))](#oh_arkui_surfacecallback_setsurfacedestroyedevent) | Sets the destruction callback event in the surface lifecycle callbacks. |
| [int32_t OH_ArkUI_SurfaceHolder_AddSurfaceCallback(OH_ArkUI_SurfaceHolder* surfaceHolder,OH_ArkUI_SurfaceCallback* callback)](#oh_arkui_surfaceholder_addsurfacecallback) | Adds a surface lifecycle callback to an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |
| [int32_t OH_ArkUI_SurfaceHolder_RemoveSurfaceCallback(OH_ArkUI_SurfaceHolder* surfaceHolder,OH_ArkUI_SurfaceCallback* callback)](#oh_arkui_surfaceholder_removesurfacecallback) | Removes a previously added surface lifecycle callback from an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |
| [OHNativeWindow* OH_ArkUI_XComponent_GetNativeWindow(OH_ArkUI_SurfaceHolder* surfaceHolder)](#oh_arkui_xcomponent_getnativewindow) | Obtains the **NativeWindow** instance associated with an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |
| [int32_t OH_ArkUI_XComponent_SetAutoInitialize(ArkUI_NodeHandle node, bool autoInitialize)](#oh_arkui_xcomponent_setautoinitialize) | Sets whether the **XComponent** needs to automatically initialize the surface. **API relationship (configuration dependency)**: This API controls the initialization mode of the surface and affects how **OH_ArkUI_XComponent_Initialize** and **OH_ArkUI_XComponent_Finalize** are used. When **autoInitialize** is set to **true** (default), the surface is automatically initialized/finalized when the component is attached to/detached from the tree, and there is no need to manually call **Initialize**/**Finalize**. When **autoInitialize** is set to **false**, you must manually call **Initialize** to initialize the surface and call **Finalize** to finalize the surface at the appropriate time. |
| [int32_t OH_ArkUI_XComponent_Initialize(ArkUI_NodeHandle node)](#oh_arkui_xcomponent_initialize) | Initializes the surface held by the **XComponent**. Before calling this API, set **autoInitialize** to **false** through **OH_ArkUI_XComponent_SetAutoInitialize()** to prevent the surface from being automatically initialized when the component is attached to the tree. **API relationship (prerequisites)**: This API needs to be called to manually initialize the surface only when **autoInitialize** is set to **false** through **OH_ArkUI_XComponent_SetAutoInitialize**. When **autoInitialize** is set to **true** (default), the surface is automatically initialized when the component is attached to the tree, and this API does not need to be called. **Call in pair:** After calling this API to initialize the surface, **OH_ArkUI_XComponent_Finalize** must be called to finalize the surface when it is no longer needed. **Status query:** The current initialization status can be queried through **OH_ArkUI_XComponent_IsInitialized**. **Status requirement:** This API can be called only when the surface is in the uninitialized state. Repeated initialization will return **ARKUI_ERROR_CODE_XCOMPONENT_STATE_INVALID**. |
| [int32_t OH_ArkUI_XComponent_Finalize(ArkUI_NodeHandle node)](#oh_arkui_xcomponent_finalize) | Finalizes the surface held by the **XComponent**. **Call in pair:** This API is the paired API of **OH_ArkUI_XComponent_Initialize**. It is called only after the surface has been initialized through **Initialize**, to finalize the surface and release the resources. **Status requirement:** This API can be called only when the surface is in the initialized state. Repeatedly calling this API on an already finalized surface will return **ARKUI_ERROR_CODE_XCOMPONENT_STATE_INVALID**. |
| [int32_t OH_ArkUI_XComponent_IsInitialized(ArkUI_NodeHandle node, bool* isInitialized)](#oh_arkui_xcomponent_isinitialized) | Checks whether the surface held by the **XComponent** component is initialized. |
| [int32_t OH_ArkUI_XComponent_SetExpectedFrameRateRange(ArkUI_NodeHandle node, OH_NativeXComponent_ExpectedRateRange range)](#oh_arkui_xcomponent_setexpectedframeraterange) | Sets an expected frame rate range for this **XComponent** instance. |
| [int32_t OH_ArkUI_XComponent_RegisterOnFrameCallback(ArkUI_NodeHandle node,void (*callback)(ArkUI_NodeHandle node, uint64_t timestamp, uint64_t targetTimestamp))](#oh_arkui_xcomponent_registeronframecallback) | Registers a frame callback function for this **XComponent** instance and enables the callback to be invoked on each frame. |
| [int32_t OH_ArkUI_XComponent_UnregisterOnFrameCallback(ArkUI_NodeHandle node)](#oh_arkui_xcomponent_unregisteronframecallback) | Unregisters the frame callback function for this **XComponent** instance and disables the callback to be invoked on each frame. |
| [int32_t OH_ArkUI_XComponent_SetNeedSoftKeyboard(ArkUI_NodeHandle node, bool needSoftKeyboard)](#oh_arkui_xcomponent_setneedsoftkeyboard) | Sets whether the soft keyboard is required for the XComponent. |
| [ArkUI_AccessibilityProvider* OH_ArkUI_AccessibilityProvider_Create(ArkUI_NodeHandle node)](#oh_arkui_accessibilityprovider_create) | Creates an [ArkUI_AccessibilityProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityprovider) instance for this **XComponent** instance. This API can be called only on the UI thread. |
| [void OH_ArkUI_AccessibilityProvider_Dispose(ArkUI_AccessibilityProvider* provider)](#oh_arkui_accessibilityprovider_dispose) | Disposes of the [ArkUI_AccessibilityProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityprovider) instance created using [OH_ArkUI_AccessibilityProvider_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_arkui_accessibilityprovider_create). This API can be called only on the UI thread. |
| [void OH_ArkUI_SurfaceCallback_SetSurfaceShowEvent(OH_ArkUI_SurfaceCallback* callback, void (*onSurfaceShow)(OH_ArkUI_SurfaceHolder* surfaceHolder))](#oh_arkui_surfacecallback_setsurfaceshowevent) | Sets a surface display callback for this [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) instance. This callback is invoked when the application window has moved from the background to the foreground. |
| [void OH_ArkUI_SurfaceCallback_SetSurfaceHideEvent(OH_ArkUI_SurfaceCallback* callback, void (*onSurfaceHide)(OH_ArkUI_SurfaceHolder* surfaceHolder))](#oh_arkui_surfacecallback_setsurfacehideevent) | Sets a surface hiding callback for this [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) instance. This callback is invoked when the application window has moved from the foreground to the background. |
| [ArkUI_XComponentSurfaceConfig* OH_ArkUI_XComponentSurfaceConfig_Create()](#oh_arkui_xcomponentsurfaceconfig_create) | Creates an [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig) object for an **XComponent**. |
| [void OH_ArkUI_XComponentSurfaceConfig_Dispose(ArkUI_XComponentSurfaceConfig* config)](#oh_arkui_xcomponentsurfaceconfig_dispose) | Disposes of an [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig) object. |
| [void OH_ArkUI_XComponentSurfaceConfig_SetIsOpaque(ArkUI_XComponentSurfaceConfig* config, bool isOpaque)](#oh_arkui_xcomponentsurfaceconfig_setisopaque) | Sets whether the surface held by the **XComponent** should be treated as opaque during rendering, regardless of the actual pixel transparency. |
| [int32_t OH_ArkUI_SurfaceHolder_SetSurfaceConfig(OH_ArkUI_SurfaceHolder* surfaceHolder, ArkUI_XComponentSurfaceConfig *config)](#oh_arkui_surfaceholder_setsurfaceconfig) | Sets the surface configuration for the [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |

#### Variables

| Name | Description |
| --- | --- |
| const uint32_t OH_XCOMPONENT_ID_LEN_MAX = 128 | Maximum length of the ArkUI XComponent ID. **Since**: 8 |
| const uint32_t OH_MAX_TOUCH_POINTS_NUMBER = 10 | Maximum number of identifiable touch points in a touch event. **Since**: 8 |

#### Enum Description

#### anonymous

```
enum anonymous
```

**Description**

Enumerates API execution result states.

**Since**: 8

| Value | Description |
| --- | --- |
| OH_NATIVEXCOMPONENT_RESULT_SUCCESS = 0 | Success. |
| OH_NATIVEXCOMPONENT_RESULT_FAILED = -1 | Failure, indicating the API execution failed, which may be caused by the following: 1. **XComponent** has not been initialized. 2. The surface has been finalized or released. 3. An internal system error occurs. Check the **XComponent** initialization status and surface lifecycle and try again. |
| OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER = -2 | Invalid parameter. The input parameter is a null pointer or does not meet the API requirements. Check whether the input parameter is valid. |

#### ArkUI_XComponent_ImageAnalyzerState

```
enum ArkUI_XComponent_ImageAnalyzerState
```

**Description**

Enumerates the AI image analyzer state codes of the XComponent.

**Since**: 18

| Value | Description |
| --- | --- |
| ARKUI_XCOMPONENT_AI_ANALYSIS_FINISHED = 0 | AI image analysis is complete. |
| ARKUI_XCOMPONENT_AI_ANALYSIS_DISABLED = 110000 | AI image analysis is disabled. |
| ARKUI_XCOMPONENT_AI_ANALYSIS_UNSUPPORTED = 110001 | The device does not support AI image analysis. |
| ARKUI_XCOMPONENT_AI_ANALYSIS_ONGOING = 110002 | AI image analysis is in progress. |
| ARKUI_XCOMPONENT_AI_ANALYSIS_STOPPED = 110003 | AI image analysis has been stopped. |

#### OH_NativeXComponent_TouchEventType

```
enum OH_NativeXComponent_TouchEventType
```

**Description**

Enumerates the touch event types.

**Since**: 8

| Value | Description |
| --- | --- |
| OH_NATIVEXCOMPONENT_DOWN = 0 | The touch event is triggered when a finger is pressed. |
| OH_NATIVEXCOMPONENT_UP = 1 | The touch event is triggered when a finger is lifted. |
| OH_NATIVEXCOMPONENT_MOVE = 2 | The touch event is triggered when a finger is moved on the screen. |
| OH_NATIVEXCOMPONENT_CANCEL = 3 | The event is triggered when a touch event is canceled. |
| OH_NATIVEXCOMPONENT_UNKNOWN = 4 | Invalid touch type. |

#### OH_NativeXComponent_TouchPointToolType

```
enum OH_NativeXComponent_TouchPointToolType
```

**Description**

Enumerates the touch point tool types.

**Since**: 9

| Value | Description |
| --- | --- |
| OH_NATIVEXCOMPONENT_TOOL_TYPE_UNKNOWN = 0 | Unknown tool type. |
| OH_NATIVEXCOMPONENT_TOOL_TYPE_FINGER = 1 | Finger. |
| OH_NATIVEXCOMPONENT_TOOL_TYPE_PEN = 2 | Pen. |
| OH_NATIVEXCOMPONENT_TOOL_TYPE_RUBBER = 3 | Rubber. |
| OH_NATIVEXCOMPONENT_TOOL_TYPE_BRUSH = 4 | Brush. |
| OH_NATIVEXCOMPONENT_TOOL_TYPE_PENCIL = 5 | Pencil. |
| OH_NATIVEXCOMPONENT_TOOL_TYPE_AIRBRUSH = 6 | Airbrush. |
| OH_NATIVEXCOMPONENT_TOOL_TYPE_MOUSE = 7 | Mouse. |
| OH_NATIVEXCOMPONENT_TOOL_TYPE_LENS = 8 | Lens. |

#### OH_NativeXComponent_EventSourceType

```
enum OH_NativeXComponent_EventSourceType
```

**Description**

Enumerates the touch event source types.

**Since**: 9

| Value | Description |
| --- | --- |
| OH_NATIVEXCOMPONENT_SOURCE_TYPE_UNKNOWN = 0 | Unknown source type. |
| OH_NATIVEXCOMPONENT_SOURCE_TYPE_MOUSE = 1 | Source that generates a mouse event. |
| OH_NATIVEXCOMPONENT_SOURCE_TYPE_TOUCHSCREEN = 2 | Source that generates a touchscreen multitouch event. |
| OH_NATIVEXCOMPONENT_SOURCE_TYPE_TOUCHPAD = 3 | Source that generates a touchpad multitouch event. |
| OH_NATIVEXCOMPONENT_SOURCE_TYPE_JOYSTICK = 4 | Source that generates a joystick event. |
| OH_NATIVEXCOMPONENT_SOURCE_TYPE_KEYBOARD = 5 | Source that generates a key event. **Since**: 10 |

#### OH_NativeXComponent_MouseEventAction

```
enum OH_NativeXComponent_MouseEventAction
```

**Description**

Enumerates the mouse event actions.

**Since**: 9

| Value | Description |
| --- | --- |
| OH_NATIVEXCOMPONENT_MOUSE_NONE = 0 | Invalid mouse event. |
| OH_NATIVEXCOMPONENT_MOUSE_PRESS = 1 | Mouse button press. |
| OH_NATIVEXCOMPONENT_MOUSE_RELEASE = 2 | Mouse button release. |
| OH_NATIVEXCOMPONENT_MOUSE_MOVE = 3 | Mouse movement. |
| OH_NATIVEXCOMPONENT_MOUSE_CANCEL = 4 | Mouse operation cancellation. **Since:** 18 **Note:** **OH_NATIVEXCOMPONENT_MOUSE_CANCEL** indicates that the mouse event is canceled. It is typically triggered in the following scenarios: 1. Component focus loss: This action is triggered when the currently focused **XComponent** loses focus due to a system event (such as a pop-up interruption or application switching). 2. Event interruption: A higher-priority event (such as a system-level gesture or forced event stream reclamation) occurs during the mouse operation, causing the current mouse operation to be forcibly terminated. 3. Abnormal state exit: In scenarios such as component destruction or abnormal rendering environment, unfinished mouse events are marked as canceled. |

#### OH_NativeXComponent_MouseEventButton

```
enum OH_NativeXComponent_MouseEventButton
```

**Description**

Enumerates the mouse event buttons.

**Since**: 9

| Value | Description |
| --- | --- |
| OH_NATIVEXCOMPONENT_NONE_BUTTON = 0 | No button. |
| OH_NATIVEXCOMPONENT_LEFT_BUTTON = 0x01 | Left mouse button. |
| OH_NATIVEXCOMPONENT_RIGHT_BUTTON = 0x02 | Right mouse button. |
| OH_NATIVEXCOMPONENT_MIDDLE_BUTTON = 0x04 | Middle mouse button. |
| OH_NATIVEXCOMPONENT_BACK_BUTTON = 0x08 | Back button on the left of the mouse. |
| OH_NATIVEXCOMPONENT_FORWARD_BUTTON = 0x10 | Forward key on the left of the mouse. |

#### OH_NativeXComponent_TouchEvent_SourceTool

```
enum OH_NativeXComponent_TouchEvent_SourceTool
```

**Description**

Enumerates the source tool types of touch events.

**Since**: 10

| Value | Description |
| --- | --- |
| OH_NATIVEXCOMPONENT_SOURCETOOL_UNKNOWN = 0 | Unknown source tool. |
| OH_NATIVEXCOMPONENT_SOURCETOOL_FINGER = 1 | Finger. |
| OH_NATIVEXCOMPONENT_SOURCETOOL_PEN = 2 | Pen. |
| OH_NATIVEXCOMPONENT_SOURCETOOL_RUBBER = 3 | Rubber. |
| OH_NATIVEXCOMPONENT_SOURCETOOL_BRUSH = 4 | Brush. |
| OH_NATIVEXCOMPONENT_SOURCETOOL_PENCIL = 5 | Pencil. |
| OH_NATIVEXCOMPONENT_SOURCETOOL_AIRBRUSH = 6 | Airbrush. |
| OH_NATIVEXCOMPONENT_SOURCETOOL_MOUSE = 7 | Mouse pointer. |
| OH_NATIVEXCOMPONENT_SOURCETOOL_LENS = 8 | Lens. |
| OH_NATIVEXCOMPONENT_SOURCETOOL_TOUCHPAD = 9 | Touchpad. |

#### Function Description

#### OH_NativeXComponent_GetXComponentId()

```
int32_t OH_NativeXComponent_GetXComponentId(OH_NativeXComponent* component, char* id, uint64_t* size)
```

**Description**

Obtains the ID of ArkUI XComponent.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to the [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance, used to access and manage the native capabilities of **XComponent**. |
| char* id | Pointer to the character buffer for storing the ID of the [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. Note that null terminators will be attached to the character buffer, so the size of the character buffer should be at least one unit greater than the length of the real ID. The recommended size is [[OH_XCOMPONENT_ID_LEN_MAX](#variables) + 1]. |
| uint64_t* size | Pointer to the length of the ID, used to receive the length information of the ID. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetXComponentSize()

```
int32_t OH_NativeXComponent_GetXComponentSize(OH_NativeXComponent* component, const void* window, uint64_t* width, uint64_t* height)
```

**Description**

Obtains the size of the surface held by the ArkUI XComponent.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| const void* window | Handle to the **NativeWindow** instance. |
| uint64_t* width | Pointer to the width of the current surface. Unit: px. |
| uint64_t* height | Pointer to the height of the current surface. Unit: px. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetXComponentOffset()

```
int32_t OH_NativeXComponent_GetXComponentOffset(OH_NativeXComponent* component, const void* window, double* x, double* y)
```

**Description**

Obtains the offset of the surface held by the XComponent relative to the upper left corner of its parent component.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| const void* window | Handle to the **NativeWindow** instance. |
| double* x | Pointer to the x-coordinate of the current surface relative to the upper left corner of the **XComponent**'s parent component. Unit: px. |
| double* y | Pointer to the y-coordinate of the current surface relative to the upper left corner of the **XComponent**'s parent component. Unit: px. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetTouchEvent()

```
int32_t OH_NativeXComponent_GetTouchEvent(OH_NativeXComponent* component, const void* window, OH_NativeXComponent_TouchEvent* touchEvent)
```

**Description**

Obtains the touch event scheduled by the ArkUI XComponent.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| const void* window | Handle to the **NativeWindow** instance. |
| [OH_NativeXComponent_TouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-touchevent)* touchEvent | Pointer to the current touch event. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetTouchPointToolType()

```
int32_t OH_NativeXComponent_GetTouchPointToolType(OH_NativeXComponent* component, uint32_t pointIndex,OH_NativeXComponent_TouchPointToolType* toolType)
```

**Description**

Obtains the ArkUI XComponent touch point tool type.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| uint32_t pointIndex | Index of the touch point. The value range is [0, OH_NATIVE_XCOMPONENT_MAX_TOUCH_POINTS_NUMBER - 1]. A value out of this range will return a parameter error. |
| [OH_NativeXComponent_TouchPointToolType](#oh_nativexcomponent_touchpointtooltype)* toolType | Pointer to the tool type. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetTouchPointTiltX()

```
int32_t OH_NativeXComponent_GetTouchPointTiltX(OH_NativeXComponent* component, uint32_t pointIndex, float* tiltX)
```

**Description**

Obtains the angle between the Y-Z plane of the ArkUI XComponent touch point and the x-axis.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| uint32_t pointIndex | Pointer index of the touch point. The value range is [0, Number of touch points in the touch event - 1]. If an invalid index is passed, **OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER** is returned. |
| float* tiltX | Pointer to the tilt angle of the touch point along the X-axis. The value range is [-90, 90], in degrees. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetTouchPointTiltY()

```
int32_t OH_NativeXComponent_GetTouchPointTiltY(OH_NativeXComponent* component, uint32_t pointIndex, float* tiltY)
```

**Description**

Obtains the angle between the X-Z plane of the ArkUI XComponent touch point and the y-axis.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| uint32_t pointIndex | Index of the touch point. The value range is [0, OH_NATIVE_XCOMPONENT_MAX_TOUCH_POINTS_NUMBER). The information can be correctly obtained only when the passed index is a valid touch point index in the current touch event. |
| float* tiltY | Pointer to the tilt angle of the touch point along the Y-axis. The value ranges from [-90, 90], in degrees. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetTouchPointWindowX()

```
int32_t OH_NativeXComponent_GetTouchPointWindowX(OH_NativeXComponent* component, uint32_t pointIndex, float* windowX)
```

**Description**

Obtains the x-coordinate of the touch point relative to the upper left corner of the application window where the ArkUI XComponent is located.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| uint32_t pointIndex | Index of the touch point. The value range is [0, Number of touch points in the current touch event - 1], and does not exceed **OH_NATIVE_XCOMPONENT_MAX_TOUCH_POINTS_NUMBER** minus 1. If an out-of-bounds index is passed, **OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER** is returned. |
| float* windowX | Pointer to the X-coordinate of the touch point relative to the upper left corner of the application window. Unit: px. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if **windowX** is obtained successfully. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if **component** is a null pointer, **windowX** is a null pointer, or **Native XComponent** is a null pointer. |

#### OH_NativeXComponent_GetTouchPointWindowY()

```
int32_t OH_NativeXComponent_GetTouchPointWindowY(OH_NativeXComponent* component, uint32_t pointIndex, float* windowY)
```

**Description**

Obtains the y-coordinate of the touch point relative to the upper left corner of the application window where the ArkUI XComponent is located.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| uint32_t pointIndex | Pointer index of the touch point. The value range is [0, OH_NATIVE_XCOMPONENT_MAX_TOUCH_POINTS_NUMBER - 1]. |
| float* windowY | Pointer to the Y-coordinate of the touch point relative to the upper left corner of the application window. Unit: px. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if **windowY** is obtained successfully. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if **component** is a null pointer, **windowY** is a null pointer, or **Native XComponent** is a null pointer. |

#### OH_NativeXComponent_GetTouchPointDisplayX()

```
int32_t OH_NativeXComponent_GetTouchPointDisplayX(OH_NativeXComponent* component, uint32_t pointIndex, float* displayX)
```

**Description**

Obtains the x-coordinate of the touch point relative to the upper left corner of the screen where the ArkUI XComponent is located.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| uint32_t pointIndex | Pointer index of the touch point. |
| float* displayX | Pointer to the X-coordinate of the touch point relative to the upper left corner of the display where the application is located. Unit: px. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if **displayX** is obtained successfully. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if **component** is a null pointer, **displayX** is a null pointer, or **Native XComponent** is a null pointer. |

#### OH_NativeXComponent_GetTouchPointDisplayY()

```
int32_t OH_NativeXComponent_GetTouchPointDisplayY(OH_NativeXComponent* component, uint32_t pointIndex, float* displayY)
```

**Description**

Obtains the y-coordinate of the touch point relative to the upper left corner of the screen where the ArkUI XComponent is located.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| uint32_t pointIndex | Pointer index of the touch point. |
| float* displayY | Pointer to the Y-coordinate of the touch point relative to the upper left corner of the display where the application is located. Unit: px. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if **displayY** is obtained successfully. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if **component** is a null pointer, **displayY** is a null pointer, or **Native XComponent** is a null pointer. |

#### OH_NativeXComponent_GetHistoricalPoints()

```
int32_t OH_NativeXComponent_GetHistoricalPoints(OH_NativeXComponent* component, const void* window,int32_t* size, OH_NativeXComponent_HistoricalPoint** historicalPoints)
```

**Description**

Obtains the historical point information of the current **XComponent** touch event. Some input devices report touch points at a very high frequency (up to once every 1 ms), while the response to input events is usually intended to change the UI in response to user operations. If touch events are reported to the application at the same frequency as touch point reporting, most of them will cause redundancy. Therefore, touch events are reported to the application only once per frame. All touch points reported within the current frame are saved as historical points. If the application needs to process this data directly, it can call this API to obtain the historical point information.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| const void* window | Handle to the **NativeWindow** instance. |
| int32_t* size | Pointer to the length of the current historical point array. |
| [OH_NativeXComponent_HistoricalPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-historicalpoint)** historicalPoints | Pointer to the historical touch point array. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetMouseEvent()

```
int32_t OH_NativeXComponent_GetMouseEvent(OH_NativeXComponent* component, const void* window, OH_NativeXComponent_MouseEvent* mouseEvent)
```

**Description**

Obtains the mouse event scheduled by the ArkUI XComponent.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| const void* window | Handle to the **NativeWindow** instance. |
| [OH_NativeXComponent_MouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-mouseevent)* mouseEvent | Pointer to the current mouse event. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_RegisterCallback()

```
int32_t OH_NativeXComponent_RegisterCallback(OH_NativeXComponent* component, OH_NativeXComponent_Callback* callback)
```

**Description**

Registers a callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [OH_NativeXComponent_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-callback)* callback | Pointer to the surface lifecycle and touch event callback. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_RegisterMouseEventCallback()

```
int32_t OH_NativeXComponent_RegisterMouseEventCallback(OH_NativeXComponent* component, OH_NativeXComponent_MouseEvent_Callback* callback)
```

**Description**

Registers a mouse event callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance.

**Since**: 9

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [OH_NativeXComponent_MouseEvent_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-mouseevent-callback)* callback | Pointer to the mouse event callback. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetExtraMouseEventInfo()

```
int32_t OH_NativeXComponent_GetExtraMouseEventInfo(OH_NativeXComponent* component, OH_NativeXComponent_ExtraMouseEventInfo** extraMouseEventInfo)
```

**Description**

Obtains extended mouse event information from this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [OH_NativeXComponent_ExtraMouseEventInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-extramouseeventinfo)** extraMouseEventInfo | Address of a pointer to the [OH_NativeXComponent_ExtraMouseEventInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-extramouseeventinfo) type. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_NativeXComponent_GetMouseEventModifierKeyStates()

```
int32_t OH_NativeXComponent_GetMouseEventModifierKeyStates(OH_NativeXComponent_ExtraMouseEventInfo* extraMouseEventInfo, uint64_t* keys)
```

**Description**

Obtains the state of modifier keys from an [OH_NativeXComponent_ExtraMouseEventInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-extramouseeventinfo) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent_ExtraMouseEventInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-extramouseeventinfo)* extraMouseEventInfo | Pointer to the extended mouse event information instance. |
| uint64_t* keys | Pointer to the 64-bit unsigned integer used to receive the modifier key press state. Each bit corresponds to the press state of a modifier key (for example, a bit value of 1 indicates that the corresponding key is pressed). For the mapping between specific bits and modifier keys, see the definition of modifier key state bits. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_NativeXComponent_RegisterFocusEventCallback()

```
int32_t OH_NativeXComponent_RegisterFocusEventCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, void* window))
```

**Description**

Registers a focus event callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| void (*callback)(OH_NativeXComponent* component, void* window) | Pointer to the callback invoked when the component gains focus. - **window**: **NativeWindow** handle. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_RegisterKeyEventCallback()

```
int32_t OH_NativeXComponent_RegisterKeyEventCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, void* window))
```

**Description**

Registers a key event callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| void (*callback)(OH_NativeXComponent* component, void* window) | Pointer to the key event callback. - **window**: handle to the **NativeWindow** instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_RegisterBlurEventCallback()

```
int32_t OH_NativeXComponent_RegisterBlurEventCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, void* window))
```

**Description**

Registers a blur event callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| void (*callback)(OH_NativeXComponent* component, void* window) | Pointer to the blur event callback. - **window**: handle to the **NativeWindow** instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetKeyEvent()

```
int32_t OH_NativeXComponent_GetKeyEvent(OH_NativeXComponent* component, OH_NativeXComponent_KeyEvent** keyEvent)
```

**Description**

Obtains the key event scheduled by the ArkUI XComponent.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent)** keyEvent | Pointer to the current key event. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetKeyEventAction()

```
int32_t OH_NativeXComponent_GetKeyEventAction(OH_NativeXComponent_KeyEvent* keyEvent, OH_NativeXComponent_KeyAction* action)
```

**Description**

Obtains the action of the specified key event.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent)* keyEvent | Pointer to an [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent) instance. |
| [OH_NativeXComponent_KeyAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-xcomponent-key-event-h#oh_nativexcomponent_keyaction)* action | Pointer to the key event action. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetKeyEventCode()

```
int32_t OH_NativeXComponent_GetKeyEventCode(OH_NativeXComponent_KeyEvent* keyEvent, OH_NativeXComponent_KeyCode* code)
```

**Description**

Obtains the key code of the specified key event.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent)* keyEvent | Pointer to an [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent) instance. |
| [OH_NativeXComponent_KeyCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-xcomponent-key-event-h#oh_nativexcomponent_keycode)* code | Pointer to the key code of the key event. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetKeyEventSourceType()

```
int32_t OH_NativeXComponent_GetKeyEventSourceType(OH_NativeXComponent_KeyEvent* keyEvent, OH_NativeXComponent_EventSourceType* sourceType)
```

**Description**

Obtains the source type of the specified key event.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent)* keyEvent | Pointer to an [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent) instance. |
| [OH_NativeXComponent_EventSourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_eventsourcetype)* sourceType | Pointer to the event source type of the key event. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetKeyEventDeviceId()

```
int32_t OH_NativeXComponent_GetKeyEventDeviceId(OH_NativeXComponent_KeyEvent* keyEvent, int64_t* deviceId)
```

**Description**

Obtains the device ID of the specified key event.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent)* keyEvent | Pointer to an [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent) instance. |
| int64_t* deviceId | Pointer to the device ID of the key event. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetKeyEventTimestamp()

```
int32_t OH_NativeXComponent_GetKeyEventTimestamp(OH_NativeXComponent_KeyEvent* keyEvent, int64_t* timestamp)
```

**Description**

Obtains the timestamp of the specified key event.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent)* keyEvent | Pointer to an [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent) instance. |
| int64_t* timestamp | Pointer to the key event timestamp. Unit: nanoseconds. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetKeyEventModifierKeyStates()

```
int32_t OH_NativeXComponent_GetKeyEventModifierKeyStates(OH_NativeXComponent_KeyEvent* keyEvent, uint64_t* keys)
```

**Description**

Obtains the state of modifier keys from a key event.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent)* keyEvent | Pointer to the key event. |
| uint64_t* keys | Pointer to the 64-bit unsigned integer used to receive modifier key press state information. Each bit corresponds to the press state of a modifier key. For the mapping between bits and modifier keys, see the definition of modifier key state bits in **ArkUI_UIInputEvent**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_NativeXComponent_GetKeyEventNumLockState()

```
int32_t OH_NativeXComponent_GetKeyEventNumLockState(OH_NativeXComponent_KeyEvent* keyEvent, bool* isNumLockOn)
```

**Description**

Obtains the state of the NumLock key from a key event.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent)* keyEvent | Pointer to the key event. |
| bool* isNumLockOn | Pointer to a boolean variable to receive the state of the NumLock key. **true**: NumLock is enabled. **false**: NumLock is disabled. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_NativeXComponent_GetKeyEventCapsLockState()

```
int32_t OH_NativeXComponent_GetKeyEventCapsLockState(OH_NativeXComponent_KeyEvent* keyEvent, bool* isCapsLockOn)
```

**Description**

Obtains the state of the CapsLock key from a key event.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent)* keyEvent | Pointer to the key event. |
| bool* isCapsLockOn | Pointer to a boolean variable to receive the state of the CapsLock key. **true**: CapsLock is enabled. **false**: CapsLock is disabled. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_NativeXComponent_GetKeyEventScrollLockState()

```
int32_t OH_NativeXComponent_GetKeyEventScrollLockState(OH_NativeXComponent_KeyEvent* keyEvent, bool* isScrollLockOn)
```

**Description**

Obtains the state of the ScrollLock key from a key event.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent_KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-keyevent)* keyEvent | Pointer to the key event. |
| bool* isScrollLockOn | Pointer to a boolean variable to receive the state of the ScrollLock key. **true**: ScrollLock is enabled. **false**: ScrollLock is disabled. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_NativeXComponent_SetExpectedFrameRateRange()

```
int32_t OH_NativeXComponent_SetExpectedFrameRateRange(OH_NativeXComponent* component, OH_NativeXComponent_ExpectedRateRange* range)
```

**Description**

Sets the expected frame rate range.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [OH_NativeXComponent_ExpectedRateRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-expectedraterange)* range | Pointer to the expected frame rate information object of the [OH_NativeXComponent_ExpectedRateRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-expectedraterange) type. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_RegisterOnFrameCallback()

```
int32_t OH_NativeXComponent_RegisterOnFrameCallback(OH_NativeXComponent* component,void (*callback)(OH_NativeXComponent* component, uint64_t timestamp, uint64_t targetTimestamp))
```

**Description**

Registers the display update callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance and enables the callback for each frame.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| void (*callback)(OH_NativeXComponent* component, uint64_t timestamp, uint64_t targetTimestamp) | Pointer to the display update callback. - **timestamp**: time when the current frame arrives, in ns. - **targetTimestamp**: expected arrival time of the next frame, in ns. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_UnregisterOnFrameCallback()

```
int32_t OH_NativeXComponent_UnregisterOnFrameCallback(OH_NativeXComponent* component)
```

**Description**

Unregisters the display update callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance and disables the callback for each frame.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_AttachNativeRootNode()

```
int32_t OH_NativeXComponent_AttachNativeRootNode(OH_NativeXComponent* component, ArkUI_NodeHandle root)
```

**Description**

Attaches the UI component created through the native API of ArkUI to this **OH_NativeXComponent** instance.

When the attached component is no longer needed, [OH_NativeXComponent_DetachNativeRootNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_detachnativerootnode) must be called to detach it to avoid memory leaks.

**Since**: 12

**Deprecated from**: 20

**Substitute**: [OH_ArkUI_NodeContent_AddNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_nodecontent_addnode)

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) root | Pointer to the component instance created through the native API. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_DetachNativeRootNode()

```
int32_t OH_NativeXComponent_DetachNativeRootNode(OH_NativeXComponent* component, ArkUI_NodeHandle root)
```

**Description**

Detaches the native component of ArkUI from this **OH_NativeXComponent** instance.

**Since**: 12

**Deprecated from**: 20

**Substitute**: [OH_ArkUI_NodeContent_RemoveNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#oh_arkui_nodecontent_removenode)

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) root | Pointer to the component instance created through the native API. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_RegisterUIInputEventCallback()

```
int32_t OH_NativeXComponent_RegisterUIInputEventCallback(OH_NativeXComponent *component,void (*callback)(OH_NativeXComponent *component, ArkUI_UIInputEvent *event,ArkUI_UIInputEvent_Type type),ArkUI_UIInputEvent_Type type)
```

**Description**

Registers a UI input event callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance and enables this callback to be invoked when a UI input event is received. Currently, only axis events are supported.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) *component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| void (*callback)(OH_NativeXComponent *component, ArkUI_UIInputEvent *event,ArkUI_UIInputEvent_Type type) | Pointer to the UI input event callback. - **event**: pointer to the UI input event. |
| [ArkUI_UIInputEvent_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ui-input-event-h#arkui_uiinputevent_type) type | Type of the UI input event for which the callback is registered. Currently, only the axis event type is supported. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_NativeXComponent_RegisterOnTouchInterceptCallback()

```
int32_t OH_NativeXComponent_RegisterOnTouchInterceptCallback(OH_NativeXComponent* component, HitTestMode (*callback)(OH_NativeXComponent* component, ArkUI_UIInputEvent* event))
```

**Description**

Registers a custom event intercept callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance and enables this callback to be invoked during hit testing. UI input–related operations are not supported on event objects received through this callback. For full functionality, use the [NODE_ON_TOUCH_INTERCEPT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#arkui_nodeeventtype) event on native nodes instead.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| HitTestMode (*callback)(OH_NativeXComponent* component, ArkUI_UIInputEvent* event) | Pointer to the custom event intercept callback. - **event**: pointer to the UI input event. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_NativeXComponent_SetNeedSoftKeyboard()

```
int32_t OH_NativeXComponent_SetNeedSoftKeyboard(OH_NativeXComponent* component, bool needSoftKeyboard)
```

**Description**

Sets whether the soft keyboard is required for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| bool needSoftKeyboard | Whether the soft keyboard is required for the current [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. **true** if the soft keyboard is required, **false** otherwise. The default value is **false**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_RegisterSurfaceShowCallback()

```
int32_t OH_NativeXComponent_RegisterSurfaceShowCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, void* window))
```

**Description**

Registers a surface display callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. This callback is invoked after the application is switched to the foreground.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| void (*callback)(OH_NativeXComponent* component, void* window) | Pointer to the surface display callback. - **window**: handle to the **NativeWindow** instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_RegisterSurfaceHideCallback()

```
int32_t OH_NativeXComponent_RegisterSurfaceHideCallback(OH_NativeXComponent* component, void (*callback)(OH_NativeXComponent* component, void* window))
```

**Description**

Registers a surface hiding callback for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. This callback is invoked after the application is switched to the background.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| void (*callback)(OH_NativeXComponent* component, void* window) | Pointer to the surface hiding callback. - **window**: handle to the **NativeWindow** instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_NativeXComponent_GetTouchEventSourceType()

```
int32_t OH_NativeXComponent_GetTouchEventSourceType(OH_NativeXComponent* component, int32_t pointId, OH_NativeXComponent_EventSourceType* sourceType)
```

**Description**

Obtains the touch event source type of an ArkUI XComponent instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| int32_t pointId | ID of the touch point. The input device type can be correctly returned only when the passed-in ID is the touch point ID that triggers the touch event; otherwise, **OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER** is returned. |
| [OH_NativeXComponent_EventSourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_eventsourcetype)* sourceType | Pointer to the touch event source type. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. Returns [OH_NATIVEXCOMPONENT_RESULT_FAILED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if any other error occurs. |

#### OH_NativeXComponent_GetNativeXComponent()

```
OH_NativeXComponent* OH_NativeXComponent_GetNativeXComponent(ArkUI_NodeHandle node)
```

**Description**

Obtains a pointer of the [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) type based on the specified component instance created by the native API.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | Pointer to the component instance created by the native API. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |

#### OH_NativeXComponent_GetNativeAccessibilityProvider()

```
int32_t OH_NativeXComponent_GetNativeAccessibilityProvider(OH_NativeXComponent* component, ArkUI_AccessibilityProvider** handle)
```

**Description**

Obtains the accessibility provider handle for an ArkUI XComponent.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| [ArkUI_AccessibilityProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityprovider)** handle | Double pointer to the [ArkUI_AccessibilityProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityprovider) instance (that is, the address used to receive the instance pointer). |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. Returns [OH_NATIVEXCOMPONENT_RESULT_FAILED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if any other error occurs. |

#### OH_NativeXComponent_RegisterKeyEventCallbackWithResult()

```
int32_t OH_NativeXComponent_RegisterKeyEventCallbackWithResult(OH_NativeXComponent* component, bool (*callback)(OH_NativeXComponent* component, void* window))
```

**Description**

Registers a key event callback with a return value for this [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. The callback must return a result (**true** or **false**). If the callback returns **true**, the event will not be further propagated. If it returns **false**, the event will continue to be processed according to the normal event handling flow.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent)* component | Pointer to an [OH_NativeXComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent) instance. |
| bool (*callback)(OH_NativeXComponent* component, void* window) | Pointer to the key event callback. - **window**: handle to the **NativeWindow** instance. If the callback returns **true**, the event will not be further propagated. If it returns **false**, the event will continue to be processed according to the normal event handling flow. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [OH_NATIVEXCOMPONENT_RESULT_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if the operation is successful. Returns [OH_NATIVEXCOMPONENT_RESULT_BAD_PARAMETER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#anonymous) if a parameter error occurs. |

#### OH_ArkUI_XComponent_StartImageAnalyzer()

```
int32_t OH_ArkUI_XComponent_StartImageAnalyzer(ArkUI_NodeHandle node, void* userData,void (*callback)(ArkUI_NodeHandle node, ArkUI_XComponent_ImageAnalyzerState statusCode, void* userData))
```

**Description**

Starts AI image analysis for this **XComponent** instance. Before calling this API, make sure the AI image analysis capability is enabled (for example, through the **enableAnalyzer** attribute of the **XComponent** component).

- Prerequisite: Before calling this API, enable the AI image analysis capability through the component attribute. For details, see the XComponent image analysis configuration instructions.
- Call in pair: This API is used in pair with OH_ArkUI_XComponent_StopImageAnalyzer. After starting the analysis, call Stop when the analysis is complete or no longer needed.
- Status description: The analysis status can be obtained through the ArkUI_XComponent_ImageAnalyzerState returned by the callback function, such as ARKUI_XCOMPONENT_AI_ANALYSIS_FINISHED and ARKUI_XCOMPONENT_AI_ANALYSIS_ONGOING.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | Pointer to the **XComponent** instance. |
| void* userData | Pointer to the data that you need to obtain when the callback function is executed. |
| void (*callback)(ArkUI_NodeHandle node, ArkUI_XComponent_ImageAnalyzerState statusCode, void* userData) | Pointer to the callback function triggered when the AI image analysis status is updated. - **statusCode**: one of the input parameters of the callback function, indicating the current image analysis status. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_XComponent_StopImageAnalyzer()

```
int32_t OH_ArkUI_XComponent_StopImageAnalyzer(ArkUI_NodeHandle node)
```

**Description**

Stops AI image analysis for this XComponent instance.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | XComponent instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SurfaceHolder_Create()

```
OH_ArkUI_SurfaceHolder* OH_ArkUI_SurfaceHolder_Create(ArkUI_NodeHandle node)
```

**Description**

Creates an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) object for an **XComponent**.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | Pointer to the XComponent instance created through the native API. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder)* | Pointer to the created [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) object. |

#### OH_ArkUI_SurfaceHolder_Dispose()

```
void OH_ArkUI_SurfaceHolder_Dispose(OH_ArkUI_SurfaceHolder* surfaceHolder)
```

**Description**

Disposes of an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) object.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder)* surfaceHolder | Pointer to the target [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |

#### OH_ArkUI_SurfaceHolder_SetUserData()

```
int32_t OH_ArkUI_SurfaceHolder_SetUserData(OH_ArkUI_SurfaceHolder* surfaceHolder, void* userData)
```

**Description**

Stores custom data in an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder)* surfaceHolder | Pointer to the target [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |
| void* userData | Pointer to the custom data to be stored. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SurfaceHolder_GetUserData()

```
void* OH_ArkUI_SurfaceHolder_GetUserData(OH_ArkUI_SurfaceHolder* surfaceHolder)
```

**Description**

Obtains the custom data stored in an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder)* surfaceHolder | Pointer to the target [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |

**Returns**

| Type | Description |
| --- | --- |
| void* | Custom data. |

#### OH_ArkUI_SurfaceCallback_Create()

```
OH_ArkUI_SurfaceCallback* OH_ArkUI_SurfaceCallback_Create()
```

**Description**

Creates an [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) object.

**Since**: 19

**Returns**

| Type | Description |
| --- | --- |
| [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback)* | Pointer to the created [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) object. |

#### OH_ArkUI_SurfaceCallback_Dispose()

```
void OH_ArkUI_SurfaceCallback_Dispose(OH_ArkUI_SurfaceCallback* callback)
```

**Description**

Disposes of an [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) object.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback)* callback | Pointer to the target [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) instance. |

#### OH_ArkUI_SurfaceCallback_SetSurfaceCreatedEvent()

```
void OH_ArkUI_SurfaceCallback_SetSurfaceCreatedEvent(OH_ArkUI_SurfaceCallback* callback,void (*onSurfaceCreated)(OH_ArkUI_SurfaceHolder* surfaceHolder))
```

**Description**

Sets the creation callback event in the surface lifecycle callbacks.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback)* callback | Pointer to the surface lifecycle callback. |
| void (*onSurfaceCreated)(OH_ArkUI_SurfaceHolder* surfaceHolder) | Callback event triggered when the surface is created. - **surfaceHolder**: pointer to the target [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |

#### OH_ArkUI_SurfaceCallback_SetSurfaceChangedEvent()

```
void OH_ArkUI_SurfaceCallback_SetSurfaceChangedEvent(OH_ArkUI_SurfaceCallback* callback,void (*onSurfaceChanged)(OH_ArkUI_SurfaceHolder* surfaceHolder, uint64_t width, uint64_t height))
```

**Description**

Sets the size change callback event in the surface lifecycle callbacks.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback)* callback | Pointer to the surface lifecycle callback. |
| void (*onSurfaceChanged)(OH_ArkUI_SurfaceHolder* surfaceHolder, uint64_t width, uint64_t height) | Callback event triggered when the surface size changes. - **surfaceHolder**: pointer to the target [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. - **width**: new width of the surface after the size change. Unit: vp. - **height**: new height of the surface after the size change. Unit: vp. |

#### OH_ArkUI_SurfaceCallback_SetSurfaceDestroyedEvent()

```
void OH_ArkUI_SurfaceCallback_SetSurfaceDestroyedEvent(OH_ArkUI_SurfaceCallback* callback,void (*onSurfaceDestroyed)(OH_ArkUI_SurfaceHolder* surfaceHolder))
```

**Description**

Sets the destruction callback event in the surface lifecycle callbacks.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback)* callback | Pointer to the surface lifecycle callback. |
| void (*onSurfaceDestroyed)(OH_ArkUI_SurfaceHolder* surfaceHolder) | Callback event triggered when the surface is destroyed. - **surfaceHolder**: pointer to the target [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |

#### OH_ArkUI_SurfaceHolder_AddSurfaceCallback()

```
int32_t OH_ArkUI_SurfaceHolder_AddSurfaceCallback(OH_ArkUI_SurfaceHolder* surfaceHolder,OH_ArkUI_SurfaceCallback* callback)
```

**Description**

Adds a surface lifecycle callback to an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder)* surfaceHolder | Pointer to the target [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |
| [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback)* callback | Pointer to the new callback. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_SurfaceHolder_RemoveSurfaceCallback()

```
int32_t OH_ArkUI_SurfaceHolder_RemoveSurfaceCallback(OH_ArkUI_SurfaceHolder* surfaceHolder,OH_ArkUI_SurfaceCallback* callback)
```

**Description**

Removes a previously added surface lifecycle callback from an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder)* surfaceHolder | Pointer to the target [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |
| [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback)* callback | Pointer to the callback to be removed. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_XComponent_GetNativeWindow()

```
OHNativeWindow* OH_ArkUI_XComponent_GetNativeWindow(OH_ArkUI_SurfaceHolder* surfaceHolder)
```

**Description**

Obtains the **NativeWindow** instance associated with an [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder)* surfaceHolder | Pointer to the target [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |

**Returns**

| Type | Description |
| --- | --- |
| [OHNativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-nativewindow)* | Pointer to **OHNativeWindow** associated with the [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |

#### OH_ArkUI_XComponent_SetAutoInitialize()

```
int32_t OH_ArkUI_XComponent_SetAutoInitialize(ArkUI_NodeHandle node, bool autoInitialize)
```

**Description**

Sets whether the **XComponent** component needs to automatically initialize the surface.

**Configuration dependency:**

- When autoInitialize is set to true (default), the surface is automatically initialized or finalized when the component is attached to or detached from the component tree, without the need to manually call OH_ArkUI_XComponent_Initialize and OH_ArkUI_XComponent_Finalize.
- When autoInitialize is set to false, you must manually call OH_ArkUI_XComponent_Initialize to initialize the surface, and call OH_ArkUI_XComponent_Finalize to finalize the surface when it is no longer needed.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | Pointer to the **XComponent** component instance. |
| bool autoInitialize | Whether the **XComponent** needs to automatically initialize the surface. If the value is **true**, the **OnSurfaceCreated** callback is triggered when the component is attached to the component tree, and the **OnSurfaceDestroyed** callback is triggered when the component is detached from the component tree. The value **false** indicates that the component does not need to automatically initialize the surface. The default value of **autoInitialize** is **true**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_XComponent_Initialize()

```
int32_t OH_ArkUI_XComponent_Initialize(ArkUI_NodeHandle node)
```

**Description**

Initializes the surface held by the **XComponent** component.

**Call in pair:**

- After calling this API to initialize the surface, OH_ArkUI_XComponent_Finalize must be called to finalize the surface when it is no longer needed.
- If the surface is already initialized, calling this API again will return ARKUI_ERROR_CODE_XCOMPONENT_STATE_INVALID.
- The current initialization status can be queried through OH_ArkUI_XComponent_IsInitialized.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | Pointer to the **XComponent** component instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_XCOMPONENT_STATE_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the surface held by the **XComponent** component has been initialized. |

#### OH_ArkUI_XComponent_Finalize()

```
int32_t OH_ArkUI_XComponent_Finalize(ArkUI_NodeHandle node)
```

**Description**

Destroys the surface held by the **XComponent** component.

**Call in pair:**

- This API is used to finalize the surface initialized by OH_ArkUI_XComponent_Initialize, and must be called after Initialize.
- If the surface has not been initialized or has already been finalized, calling this API will return ARKUI_ERROR_CODE_XCOMPONENT_STATE_INVALID.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | Pointer to the **XComponent** component instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. Returns [ARKUI_ERROR_CODE_XCOMPONENT_STATE_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the surface held by the **XComponent** component has been finalized. |

#### OH_ArkUI_XComponent_IsInitialized()

```
int32_t OH_ArkUI_XComponent_IsInitialized(ArkUI_NodeHandle node, bool* isInitialized)
```

**Description**

Checks whether the surface held by the **XComponent** component is initialized.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | Pointer to the **XComponent** component instance. |
| bool* isInitialized | Whether the surface held by the **XComponent** component is initialized. **true**: The surface is initialized. **false**: The surface is not initialized. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_XComponent_SetExpectedFrameRateRange()

```
int32_t OH_ArkUI_XComponent_SetExpectedFrameRateRange(ArkUI_NodeHandle node, OH_NativeXComponent_ExpectedRateRange range)
```

**Description**

Sets an expected frame rate range for this **XComponent** instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | XComponent instance. |
| [OH_NativeXComponent_ExpectedRateRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-expectedraterange) range | Expected frame rate information object of the [OH_NativeXComponent_ExpectedRateRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-expectedraterange) type. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_XComponent_RegisterOnFrameCallback()

```
int32_t OH_ArkUI_XComponent_RegisterOnFrameCallback(ArkUI_NodeHandle node,void (*callback)(ArkUI_NodeHandle node, uint64_t timestamp, uint64_t targetTimestamp))
```

**Description**

Registers a frame callback function for the XComponent.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | **XComponent** instance. |
| void (*callback)(ArkUI_NodeHandle node, uint64_t timestamp, uint64_t targetTimestamp) | Pointer to the frame callback function. - **timestamp**: arrival time of the current frame (number of nanoseconds since the system startup), in nanoseconds. - **targetTimestamp**: expected arrival time of the next frame (number of nanoseconds from system startup to the expected moment of the next frame), in nanoseconds. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_XComponent_UnregisterOnFrameCallback()

```
int32_t OH_ArkUI_XComponent_UnregisterOnFrameCallback(ArkUI_NodeHandle node)
```

**Description**

Unregisters the frame callback function for the XComponent.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | XComponent instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_XComponent_SetNeedSoftKeyboard()

```
int32_t OH_ArkUI_XComponent_SetNeedSoftKeyboard(ArkUI_NodeHandle node, bool needSoftKeyboard)
```

**Description**

Sets whether the soft keyboard is required for the XComponent.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | XComponent instance. |
| bool needSoftKeyboard | Whether the soft keyboard is required. **true** if the soft keyboard is required, **false** otherwise. The default value is **false**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |

#### OH_ArkUI_AccessibilityProvider_Create()

```
ArkUI_AccessibilityProvider* OH_ArkUI_AccessibilityProvider_Create(ArkUI_NodeHandle node)
```

**Description**

Creates an [ArkUI_AccessibilityProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityprovider) instance for this **XComponent** instance. This API can be called only on the UI thread.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_NodeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-node8h) node | XComponent instance. |

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_AccessibilityProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityprovider)* | Pointer to the created [ArkUI_AccessibilityProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityprovider) object, which is used for accessibility access. |

#### OH_ArkUI_AccessibilityProvider_Dispose()

```
void OH_ArkUI_AccessibilityProvider_Dispose(ArkUI_AccessibilityProvider* provider)
```

**Description**

Disposes of the [ArkUI_AccessibilityProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityprovider) instance created using [OH_ArkUI_AccessibilityProvider_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_arkui_accessibilityprovider_create). Only the UI thread is supported for calling.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_AccessibilityProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityprovider)* provider | [ArkUI_AccessibilityProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-accessibility-arkui-accessibilityprovider) instance created using [OH_ArkUI_AccessibilityProvider_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_arkui_accessibilityprovider_create). |

#### OH_ArkUI_SurfaceCallback_SetSurfaceShowEvent()

```
void OH_ArkUI_SurfaceCallback_SetSurfaceShowEvent(OH_ArkUI_SurfaceCallback* callback,void (*onSurfaceShow)(OH_ArkUI_SurfaceHolder* surfaceHolder))
```

**Description**

Sets a surface display callback for this [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) instance. This callback is invoked when the application window has moved from the background to the foreground.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback)* callback | Pointer to the [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) instance. |
| void (*onSurfaceShow)(OH_ArkUI_SurfaceHolder* surfaceHolder) | Pointer to the callback invoked when the surface is displayed. - **surfaceHolder**: pointer to the [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |

#### OH_ArkUI_SurfaceCallback_SetSurfaceHideEvent()

```
void OH_ArkUI_SurfaceCallback_SetSurfaceHideEvent(OH_ArkUI_SurfaceCallback* callback,void (*onSurfaceHide)(OH_ArkUI_SurfaceHolder* surfaceHolder))
```

**Description**

Sets a surface hiding callback for this [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) instance. This callback is invoked when the application window has moved from the foreground to the background.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback)* callback | Pointer to the [OH_ArkUI_SurfaceCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfacecallback) instance. |
| void (*onSurfaceHide)(OH_ArkUI_SurfaceHolder* surfaceHolder) | Pointer to the callback invoked when the surface is hidden. - **surfaceHolder**: pointer to the [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |

#### OH_ArkUI_XComponentSurfaceConfig_Create()

```
ArkUI_XComponentSurfaceConfig* OH_ArkUI_XComponentSurfaceConfig_Create()
```

**Description**

Creates an [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig) object for an **XComponent**.

**Since**: 22

**Returns**

| Type | Description |
| --- | --- |
| [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig)* | Pointer to the created [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig) object. |

#### OH_ArkUI_XComponentSurfaceConfig_Dispose()

```
void OH_ArkUI_XComponentSurfaceConfig_Dispose(ArkUI_XComponentSurfaceConfig* config)
```

**Description**

Disposes of an [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig) object.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig)* config | Pointer to the target [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig) object. |

#### OH_ArkUI_XComponentSurfaceConfig_SetIsOpaque()

```
void OH_ArkUI_XComponentSurfaceConfig_SetIsOpaque(ArkUI_XComponentSurfaceConfig* config, bool isOpaque)
```

**Description**

Sets whether the surface held by the **XComponent** should be treated as opaque during rendering, regardless of the actual pixel transparency.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig)* config | Pointer to the target [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig) instance. |
| bool isOpaque | Whether the surface held by the **XComponent** should be treated as opaque during rendering. **true** if the surface should be treated as opaque, **false** otherwise. The default value is **false**, which means pixel opacity of the surface content will be applied during rendering. |

#### OH_ArkUI_SurfaceHolder_SetSurfaceConfig()

```
int32_t OH_ArkUI_SurfaceHolder_SetSurfaceConfig(OH_ArkUI_SurfaceHolder* surfaceHolder, ArkUI_XComponentSurfaceConfig *config)
```

**Description**

Sets the surface configuration for the [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder)* surfaceHolder | Pointer to the target [OH_ArkUI_SurfaceHolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-arkui-surfaceholder) instance. |
| [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig) *config | Pointer to the target [ArkUI_XComponentSurfaceConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-arkui-xcomponentsurfaceconfig) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code. Returns [ARKUI_ERROR_CODE_NO_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if the operation is successful. Returns [ARKUI_ERROR_CODE_PARAM_INVALID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-error-code-h#arkui_errorcode) if a parameter error occurs. |
