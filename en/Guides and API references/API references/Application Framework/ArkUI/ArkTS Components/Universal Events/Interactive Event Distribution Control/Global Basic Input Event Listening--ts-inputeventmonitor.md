---
title: "Global Basic Input Event Listening"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-inputeventmonitor
fileName: ts-inputeventmonitor
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Events > Interactive Event Distribution Control"
updated: "2026-12-02 11:59:38"
---
# Global Basic Input Event Listening

Listens for basic input events and uniformly intercepts and filters input events before they are dispatched by [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext). This is applicable to scenarios that require unified control before events reach components, such as global shortcut key handling, input security filtering, and unified blocking of mouse, touch, or key input on specific pages. For usage examples, see [addLocalInputEventMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#addlocalinputeventmonitor).

**Since:** 26.0.0

#### InputEventMonitor

Defines an identifier object for an input event listener.

This object is created and returned by the system and serves as the unique identifier of the listener.

- The object is an empty object and does not contain any accessible members.
- You cannot actively construct this object. It can only be obtained by registering through the addLocalInputEventMonitor API.
- It is used for identity verification during subsequent unregistration.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

#### InputEventListener

type InputEventListener = (event: RawInputEventWrapper) => InputEventInterceptResult

Defines the callback function type for the input event listener.

- RawInputEventWrapper is an abstract class. You cannot use the new operator to create an instance.
- The system automatically creates an instance when an event is triggered and passes it to the callback function through this parameter.
- The current callback parameter event encapsulates only the following raw input event types: MouseEvent, TouchEvent, and KeyEvent. You can obtain the corresponding event object through asMouseEvent, asTouchEvent, or asKeyEvent.
- Do not perform time-consuming operations (such as complex computations or network requests) in the callback, as this may cause app freeze.
- Listeners executed synchronously on the UI thread will directly block the event processing flow. It is recommended to perform only local condition checks and simple computations that do not block the UI thread.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [RawInputEventWrapper](#rawinputeventwrapper) | Yes | Input event wrapper, which is automatically created and passed by the system. You do not need to create it. |

**Return value**

| Type | Description |
| --- | --- |
| [InputEventInterceptResult](#inputeventinterceptresult) | Event interception result. |

#### InputEventInterceptResult

Defines the input event intercept result API, which is used by the listener callback [InputEventListener](#inputeventlistener) to return a decision on whether to block event propagation.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| action | [InputEventInterceptAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#inputeventinterceptaction) | No | No | Input event intercept action. **CONTINUE**: Allows the event to continue propagating to the UI framework. **BLOCK**: Blocks the event from propagating to the UI framework. |

#### RawInputEventWrapper

Defines the raw input event wrapper class.

Provides a unified API for accessing different types of input events, ensuring type safety and backward compatibility.

This class encapsulates raw **MouseEvent**, **TouchEvent**, or **KeyEvent** objects and provides access through type-safe methods.

This class is abstract, and you cannot create its instances. The system automatically creates an instance when an input event listener is triggered and passes the instance to the callback function.

**Since:** 26.0.0

Defines the raw input event wrapper class.

Provides a unified API for accessing different types of input events, ensuring type safety and backward compatibility.

This class encapsulates raw **MouseEvent**, **TouchEvent**, or **KeyEvent** objects and provides access through type-safe methods.

This class is abstract, and you cannot create its instances. The system automatically creates an instance when an input event listener is triggered and passes the instance to the callback function.

Since the listener is executed before events are dispatched to specific components, the following fields and methods in the event will not provide valid values: the target object [target](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#eventtarget8), coordinates relative to the component ([x](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key#attributes), [y](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key#attributes)), the [getCurrentLocalPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch#getcurrentlocalposition) and [stopPropagation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch#touchevent) methods, the [preventDefault](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch#touchevent) and [getHistoricalPoints](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch#gethistoricalpoints10) methods of **TouchEvent**, and the [metaKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key#keyevent) property and [getModifierKeyState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key#getmodifierkeystate12) method of **KeyEvent**.

**Example**

```
const listener: InputEventListener = (wrapper: RawInputEventWrapper) => {
  // Use type checking and obtain the event object.
  if (wrapper.isMouseEvent()) {
    const mouseEvent = wrapper.asMouseEvent()!;
    console.info(`Mouse: (${mouseEvent.windowX}, ${mouseEvent.windowY})`);
    return { action: InputEventInterceptAction.CONTINUE };
  }
  if (wrapper.isTouchEvent()) {
    const touchEvent = wrapper.asTouchEvent()!;
    console.info(`Touch: ${touchEvent.touches.length} points`);
    return { action: InputEventInterceptAction.CONTINUE };
  }
  if (wrapper.isKeyEvent()) {
    const keyEvent = wrapper.asKeyEvent()!;
    console.info(`Key: ${keyEvent.keyText}`);
    return { action: InputEventInterceptAction.CONTINUE };
  }
  return { action: InputEventInterceptAction.CONTINUE };
};
```

#### isMouseEvent

isMouseEvent(): boolean

Checks whether this is a mouse event.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether this is a mouse event. Returns **true** if it is a mouse event; returns **false** otherwise. |

#### isTouchEvent

isTouchEvent(): boolean

Checks whether it is a touch event.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether it is a touch event. The value **true** is returned if it is a touch event; otherwise, **false** is returned. |

#### isKeyEvent

isKeyEvent(): boolean

Determines whether this is a key event.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether this is a key event. **true** if this is a key event; **false** otherwise. |

#### asMouseEvent

asMouseEvent(): MouseEvent | null

Obtains the mouse event.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

**Return value**

| Type | Description |
| --- | --- |
| [MouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key#mouseevent) \| null | Mouse event to obtain. If it is a mouse event, the event object is returned; otherwise, **null** is returned. Since the listener is executed before the event is dispatched to a specific component, fields such as the target object and the coordinates x and y relative to the component in the returned **MouseEvent** cannot provide valid values. |

#### asTouchEvent

asTouchEvent(): TouchEvent | null

Obtains the touch event.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

**Return value**

| Type | Description |
| --- | --- |
| [TouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch#touchevent) \| null | Touch event to obtain. If it is a touch event, the event object is returned; otherwise, **null** is returned. Since the listener is executed before the event is dispatched to a specific component, methods such as **getCurrentLocalPosition**, **stopPropagation**, **preventDefault**, and **getHistoricalPoints** in the returned **TouchEvent** cannot provide valid values. |

#### asKeyEvent

asKeyEvent(): KeyEvent | null

Obtains the key event.

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the stage model.

**Return value**

| Type | Description |
| --- | --- |
| [KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key#keyevent) \| null | Key event to obtain. If it is a key event, the event object is returned; otherwise, **null** is returned. Since the listener is executed before the event is dispatched to a specific component, the **metaKey** attribute and **getModifierKeyState** method in the returned **KeyEvent** cannot provide valid values. |
