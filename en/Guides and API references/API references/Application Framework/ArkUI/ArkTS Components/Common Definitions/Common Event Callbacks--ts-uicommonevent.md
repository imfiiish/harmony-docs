---
title: "Common Event Callbacks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-uicommonevent
fileName: ts-uicommonevent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Common Definitions"
updated: "2026-12-02 11:57:09"
---
# Common Event Callbacks

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### UICommonEvent

Implements a common event callback. Passing **undefined** as the input parameter resets the corresponding event callback.

#### setOnClick

setOnClick(callback: Callback<ClickEvent> | undefined): void

Set the callback for the [click event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[ClickEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#clickevent)> \| undefined | Yes | Callback for the click event. |

#### setOnTouch

setOnTouch(callback: Callback<TouchEvent> | undefined): void

Sets the callback for the [touch event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[TouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch#touchevent)> \| undefined | Yes | Callback for the touch event. |

#### setOnAppear

setOnAppear(callback: Callback<void> | undefined): void

Sets the callback for the [onAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-show-hide#onappear) event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> \| undefined | Yes | Callback invoked when the component appears. |

#### setOnDisappear

setOnDisappear(callback: Callback<void> | undefined): void

Sets the callback for the [onDisAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-show-hide#ondisappear) event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> \| undefined | Yes | Callback invoked when the component disappears. |

#### setOnKeyEvent

setOnKeyEvent(callback: Callback<KeyEvent> | undefined): void

Sets the callback for the [key event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[KeyEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key#keyevent)> \| undefined | Yes | Callback for the key event. |

#### setOnFocus

setOnFocus(callback: Callback<void> | undefined): void

Sets the callback for the [onFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event#onfocus) event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> \| undefined | Yes | Callback for the focus event. |

#### setOnBlur

setOnBlur(callback: Callback<void> | undefined): void

Sets the callback for the [onBlur](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event#onblur) event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> \| undefined | Yes | Callback for the blur event. |

#### setOnHover

setOnHover(callback: HoverCallback | undefined): void

Sets the callback for the [onHover](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-hover#onhover) event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [HoverCallback](#hovercallback) \| undefined | Yes | Callback for the hover event. |

#### setOnMouse

setOnMouse(callback: Callback<MouseEvent> | undefined): void

Sets the callback for the [onMouse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key#onmouse) event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<[MouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key#mouseevent)> \| undefined | Yes | Callback for the mouse event. |

#### setOnSizeChange

setOnSizeChange(callback: SizeChangeCallback | undefined): void

Sets the callback for the [onSizeChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-size-change-event#onsizechange) event, which is triggered when the component's size changes.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [SizeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-size-change-event#sizechangecallback) \| undefined | Yes | Callback invoked when the component's size changes. |

#### setOnVisibleAreaApproximateChange

setOnVisibleAreaApproximateChange(options: VisibleAreaEventOptions, event: VisibleAreaChangeCallback | undefined): void

Sets the callback for the [onVisibleAreaChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-visible-area-change-event#onvisibleareachange) visible area change event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [VisibleAreaEventOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-visible-area-change-event#visibleareaeventoptions12) | Yes | Configuration options for visible area change detection. |
| event | [VisibleAreaChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-visible-area-change-event#visibleareachangecallback12) \| undefined | Yes | Callback invoked when the ratio of the component's visible area to its total area crosses the threshold specified in **options**. |

Difference from [onVisibleAreaChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-visible-area-change-event#onvisibleareachange): **onVisibleAreaChange** calculates the visible area ratio every frame, which can lead to high power consumption when many nodes are registered. This API reduces the calculation frequency: The interval is controlled by the **expectedUpdateInterval** parameter in [VisibleAreaEventOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-visible-area-change-event#visibleareaeventoptions12).

By default, the interval threshold of the visible area change callback includes 0. This means that, if the provided threshold is [0.5], the effective threshold will be [0.0, 0.5].

#### HoverCallback

type HoverCallback = (isHover: boolean, event: HoverEvent)=> void

Defines the callback type for hover events.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isHover | boolean | Yes | Whether the element is in the hover state. **true**: yes; **false**: no. |
| event | [HoverEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-hover#hoverevent10) | Yes | Position coordinates of the hovered mouse or stylus. |
