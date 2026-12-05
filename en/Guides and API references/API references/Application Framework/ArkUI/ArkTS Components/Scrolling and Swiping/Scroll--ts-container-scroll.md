---
title: "Scroll"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll
fileName: ts-container-scroll
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Scrolling and Swiping"
updated: "2026-12-02 11:57:47"
---
# Scroll

A scrollable container component. When the layout size of a child component exceeds the size of its parent component, the content can be scrolled. It supports setting the scroll direction, scroll bar, edge effect, nested scroll, and free scroll zoom, and is suitable for scenarios where the content exceeds the display area or complex scroll interactions are required.

- This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.
- When a List child component is nested in this component for scrolling, if the width and height of the List are not set, all items are loaded by default. In performance-sensitive scenarios, developers should specify the width and height of the List to avoid the performance impact caused by loading all items by default. For best practices, see Optimizing Performance Using LazyForEach - On-Demand Loading Failure Due to the Scroll-Nested List.
- The prerequisite for this component to scroll is that the size along the main axis is smaller than the content size.
- The default value of the universal attribute clip of the Scroll component is true.
- When the height of the Scroll component exceeds the display range of the screen, you can set the universal attribute layoutWeight to make the height of the Scroll component adapt to the remaining space along the main axis.
- When a finger touches the screen, the scroll animations of all scroll components within the current touch range are stopped (except for the scroll animations triggered by the scrollTo and scrollToIndex APIs), including the edge bounce animation.
- The component has built-in gestures for functions such as finger-following scrolling. To add custom gesture operations, see Gesture Blocking Enhancement.

#### Child Components

This component supports only one child component.

Starting from API version 21, the maximum width or height for a single child component inside a **Scroll** container is 16,777,216 px. In API version 20 and earlier versions, the limit was 1,000,000 px. If a child component exceeds the applicable size limit, scrolling or display behavior may become abnormal.

#### APIs

Scroll(scroller?: Scroller)

Creates a **Scroll** component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scroller | [Scroller](#scroller) | No | Controller of the scrollable component. It is used to bind to the scrollable component and control scrolling through the controller APIs. When not passed, the Scroll component cannot be controlled through the controller APIs. **NOTE** It is not allowed to bind the same scroll control object to other scrollable components, such as [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist), [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), and [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow). |

#### Attributes

In addition to [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) and [scrollable component common attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#attributes), the following attributes are also supported.

#### scrollable

scrollable(value: ScrollDirection)

Sets the scroll direction. After this value is modified, the scroll offset is reset. You can select vertical scroll, horizontal scroll, or free scroll based on the layout.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ScrollDirection](#scrolldirection) | Yes | Scrolling direction. Default value: **ScrollDirection.Vertical** |

When the scrolling direction is set to [ScrollDirection.FREE](#scrolldirection), the **Scroll** component supports only partial capabilities. For details, see the capabilities supported in [ScrollDirection.FREE](#scrolldirection).

#### scrollBar

scrollBar(barState: BarState)

Sets the scroll bar state. If the container component cannot scroll, the scroll bar is not displayed. If the size of the child component of the container component is infinite, the scroll bar does not support dragging and accompanying scrolling. This attribute can be used to control whether the scroll bar is always displayed, automatically displayed, or hidden.

Since API version 10, when the scrollable component has rounded corners, to prevent the scrollbar from being cut off by the corners, the scrollbar will automatically calculate the clearance distance from the top and bottom.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| barState | [BarState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#barstate) | Yes | Scrollbar state. Default value: **BarState.Auto** |

#### scrollBarColor

scrollBarColor(color: Color | number | string)

Sets the scrollbar color.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| color | [Color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#color) \| number \| string | Yes | Scrollbar color. Default value: **'#66182431'** A number value indicates a HEX color in RGB or ARGB format, value range: [0x0, 0xFFFFFFFF], for example, **0xffffff**. A string value indicates a color in RGB or ARGB format, for example, **'#ffffff'**. |

#### scrollBarColor22+

scrollBarColor(color: Color | number | string | Resource)

Sets the scrollbar color. Compared with [scrollBarColor](#scrollbarcolor), this API supports the Resource type for the **color** parameter.

**Atomic service API**: This API can be used in atomic services since API version 22.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| color | [Color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#color) \| number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Scrollbar color. Default value: **'#66182431'** A number value indicates a HEX color in RGB or ARGB format, with a value range of [0x0, 0xFFFFFFFF], for example, **0xffffff**. A string value indicates a color in RGB or ARGB format, for example, **'#ffffff'**. |

#### scrollBarWidth

scrollBarWidth(value: number | string)

Sets the width of the scroll bar. Percentage values are not supported. After the width is set, the scroll bar width in both the normal state and the pressed state is the set value. If the scroll bar width exceeds the visible size of the **Scroll** component along the main axis, the default value of 4 vp is used.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number \| string | Yes | Width of the scrollbar. Default value: **4** Unit: vp Value range: If the value is less than 0, the default value 4 vp is used. If the value is 0, the scrollbar is not displayed. |

#### scrollBarWidth

scrollBarWidth(value: number | string | Resource)

Sets the width of the scrollbar. Percentage values are not supported. After the width is set, the scrollbar width in both the normal state and the pressed state is the set value. If the scrollbar width exceeds the visible size of the **Scroll** component along the main axis, the scrollbar width changes to the default value of 4 vp. Resource type is supported.

If this attribute is not set, the scrollbar width is 4 vp.

**Since**: 26.0.0

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Scrollbar width. Default value: **4** Unit: vp The value range is [0, +∞). If this parameter is set to a value less than 0, the default value **4vp** is used. The value **0** means not to show the scrollbar. |

#### scrollSnap10+

scrollSnap(value: ScrollSnapOptions)

Sets the scroll snap mode of the **Scroll** component, which is used to implement scenarios such as paging scroll and card alignment that require positioning to a specified position after scrolling ends.

During the snap animation, the scroll operation source type reported by the [onWillScroll](#onwillscroll12) event is **ScrollSource.FLING**.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ScrollSnapOptions](#scrollsnapoptions10) | Yes | Scroll snap mode of the **Scroll** component. This object contains attributes such as **snapAlign** (alignment), **snapPagination** (pagination), **enableSnapToStart** (whether to snap to the start), and **enableSnapToEnd** (whether to snap to the end). |

#### edgeEffect

edgeEffect(edgeEffect: EdgeEffect, options?: EdgeEffectOptions)

Sets the effect used when the scroll boundary is reached.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| edgeEffect | [EdgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edgeeffect) | Yes | Effect used when the scroll boundary is reached. The spring and shadow effects are supported. Default value: **EdgeEffect.None** |
| options11+ | [EdgeEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#edgeeffectoptions11) | No | Whether to enable the effect when the component content is smaller than the component itself. The value **{ alwaysEnabled: true }** enables the sliding effect, and **{ alwaysEnabled: false }** disables it. When not passed, the default value is used. Default value: **{ alwaysEnabled: true }** **Model restriction:** This API can be used only in the stage model. |

#### enableScrollInteraction10+

enableScrollInteraction(value: boolean)

Sets whether to support scroll gestures. It can be used to temporarily disable user gesture scrolling of the scroll component in scenarios where services such as custom dragging and custom scrolling need to take over the swipe gesture.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to enable scroll gestures. With the value **true**, scrolling via finger or mouse is enabled. With the value **false**, scrolling via finger or mouse is disabled, but this does not affect the scrolling APIs of the [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller). Default value: **true** |

The component cannot be scrolled by dragging the mouse.

#### nestedScroll10+

nestedScroll(value: NestedScrollOptions)

Sets the nested scroll mode in both forward and backward directions to implement scroll linkage with the parent component. It is applicable to nested scroll scenarios such as linkage between a list in a page and an outer scroll area.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [NestedScrollOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#nestedscrolloptions10) | Yes | Nested scroll options, used to configure the nested scroll modes in the forward and backward directions, including the **scrollForward** (forward scroll mode) and **scrollBackward** (backward scroll mode) fields. **NestedScrollMode.SELF_ONLY** indicates that only the component itself scrolls, **NestedScrollMode.SELF_FIRST** indicates that the component itself scrolls first, **NestedScrollMode.PARENT_FIRST** indicates that the parent component scrolls first, and **NestedScrollMode.PARALLEL** indicates that the component itself and the parent component scroll simultaneously. Default value: **{ scrollForward: NestedScrollMode.SELF_ONLY, scrollBackward: NestedScrollMode.SELF_ONLY }** When **Scroll** sets [enablePaging](#enablepaging11) or [scrollSnap](#scrollsnap10) and also sets parent-first nested scroll, the nested scroll does not take effect. |

#### friction10+

friction(value: number | Resource)

Sets the friction coefficient. It takes effect when the scroll area is swiped, and affects only the inertial scrolling process. It has an indirect impact on the chained effect during inertial scrolling.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Friction coefficient. Default value: **0.9** for wearable devices and **0.6** for non-wearable devices Since API version 11, the default value for non-wearable devices is **0.7**. Since API version 12, the default value for non-wearable devices is **0.75**. Value range: (0, +∞). If the value is less than or equal to 0, the default value is used. |

#### enablePaging11+

enablePaging(value: boolean)

Sets whether to enable swipe paging. If both swipe paging (**enablePaging**) and **scrollSnap** are set, **scrollSnap** takes effect first and **enablePaging** does not take effect. This attribute can be used in scenarios such as book page turning and card paging browsing.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to support swipe paging. The value **true** means that swipe paging is supported, and **false** means the opposite. Default value: **false** |

#### initialOffset12+

initialOffset(value: OffsetOptions)

Sets the initial scroll offset. It takes effect only during the first layout, and subsequent dynamic changes to this attribute value do not take effect. It can be used to locate a specified scroll position when the page is displayed for the first time.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [OffsetOptions](#offsetoptions12) | Yes | Initial scrolling offset. When the value specified is a percentage, the initial scrolling offset is calculated as the product of the **Scroll** component's size in the main axis direction and the percentage value. |

#### maxZoomScale20+

maxZoomScale(scale: number)

Sets the maximum gesture-based zoom scale for the **Scroll** component's content.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scale | number | Yes | Maximum gesture-based zoom scale for the **Scroll** component's content. Default value: **1**. Value range: (0, +∞). If the value is less than or equal to 0, the default value 1 is used. |

#### minZoomScale20+

minZoomScale(scale: number)

Sets the minimum gesture-based zoom scale for the **Scroll** component's content.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scale | number | Yes | Minimum gesture-based zoom scale for the **Scroll** component's content. Default value: **1**. Value range: (0, maxZoomScale]. If the value is less than or equal to 0, the default value **1** is used. If the value is greater than **maxZoomScale**, **maxZoomScale** is used. |

Setting either **maxZoomScale** and **minZoomScale** to a value other than 1 automatically enables the zoom gesture.

#### zoomScale20+

zoomScale(scale: number)

Sets the zoom scale of the **Scroll** component's content.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scale | number | Yes | Zoom scale of the **Scroll** component's content. This parameter supports two-way binding through [!!](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-binding). Default value: **1**. Value range: (0, +∞). If the value is less than or equal to 0, the default value 1 is used. |

#### enableBouncesZoom20+

enableBouncesZoom(enable: boolean)

Sets whether to enable the zoom bounce effect.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enable | boolean | Yes | Whether to enable the zoom bounce effect. When the user zooms beyond the maximum or minimum zoom ratio, the content bounces back to the maximum or minimum zoom ratio after the gesture is released. The value **true** means to enable the effect, and **false** means to disable it. Default value: **true** |

#### ScrollDirection

Enumerates the scrolling directions.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| Vertical | 0 | Vertical scrolling only. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Horizontal | 1 | Horizontal scrolling only. **Atomic service API**: This API can be used in atomic services since API version 11. |
| Free(deprecated) | 2 | Both vertical and horizontal scrolling. Note: This API is supported since API version 7 and deprecated since API version 9. You are advised to use **FREE** instead. The enum value **FREE** is supported since API version 20. |
| None | 3 | Scrolling disabled. **Atomic service API**: This API can be used in atomic services since API version 11. |
| FREE20+ | 4 | Free scrolling in both directions. **Atomic service API**: This API can be used in atomic services since API version 20. **Model restriction:** This API can be used only in the stage model. |

**Capabilities Supported in Free Scrolling Mode**

| Supported Attribute | Supported Event | Supported [Scroller](#scroller) API |
| --- | --- | --- |
| [scrollBar](#scrollbar) | [onWillScroll](#onwillscroll12) | [scrollTo](#scrollto) |
| [scrollBarColor](#scrollbarcolor) | [onDidScroll](#ondidscroll12) | [scrollEdge](#scrolledge) |
| [scrollBarWidth](#scrollbarwidth) | [onScrollEdge](#onscrolledge) | [scrollPage](#scrollpage9) |
| [scrollBarMargin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#scrollbarmargin20) | [onScrollStart](#onscrollstart9) | [currentOffset](#currentoffset) |
| [edgeEffect](#edgeeffect) | [onScrollStop](#onscrollstop9) | [offset](#offset23) |
| [enableScrollInteraction](#enablescrollinteraction10) | - | [scrollBy](#scrollby9) |
| [friction](#friction10) | - | [getItemRect](#getitemrect11) |
| [clipContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#clipcontent14) | - | - |
| [initialOffset](#initialoffset12) | - | - |
| [scrollable](#scrollable) | - | - |

- The edgeEffect attribute supports only the Spring and None edge scrolling effects.
- The onWillScroll callback supports reloading the offset only during the finger-following scrolling phase.
- The onScrollEdge callback is triggered only once when the edge is reached, and is not triggered repeatedly after the bounce.
- Switching the edge mode during a fling animation does not interrupt the animation.

#### ScrollSnapOptions10+

Defines a scroll snapping mode object.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| snapAlign | [ScrollSnapAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#scrollsnapalign10) | No | No | Alignment mode for scroll snapping of the **Scroll** component. **NOTE** 1. The default value of this attribute is **ScrollSnapAlign.NONE**. |
| snapPagination | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| Array<Dimension> | No | Yes | Pagination points for scroll snapping of the **Scroll** component. **NOTE** 1. When the attribute is of the **Dimension** type, **Dimension** indicates the size of each page, and the system paginates based on this size. 2. When the attribute is of the **Array<Dimension>** type, each **Dimension** indicates a pagination point, and the system paginates based on these pagination points. The value range of each **Dimension** is [0, scrollable distance]. 3. When this attribute is not set or **Dimension** is less than or equal to 0, the value is treated as an abnormal value, and no scroll snapping is applied. When the attribute value is an **Array<Dimension>** array, the values in the array must be monotonically increasing. 4. When the input is a percentage, the actual size is the product of the viewport of the **Scroll** component and the percentage value. |
| enableSnapToStart | boolean | No | Yes | In the scroll snapping mode of the **Scroll** component, when this attribute is set to **true**, the **Scroll** component is not allowed to slide freely between the start and the first page. When this attribute is set to **false**, the **Scroll** component is allowed to scroll freely between the start and the first page. **NOTE** 1. The default value of this attribute is **true**. 2. This attribute takes effect only when **snapPagination** is set to **Array<Dimension>**. It does not support **Dimension**. |
| enableSnapToEnd | boolean | No | Yes | In the scroll snapping mode of the **Scroll** component, when this attribute is set to **true**, the **Scroll** component is not allowed to scroll freely between the last page and the end. When this attribute is set to **false**, the **Scroll** component is allowed to scroll freely between the last page and the end. **NOTE** 1. The default value of this attribute is **true**. 2. This attribute takes effect only when **snapPagination** is set to **Array<Dimension>**. It does not support **Dimension**. |

#### Events

In addition to [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) and [scrollable component common events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#events), the following events are also supported.

The [onWillScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#onwillscroll12) and [onDidScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#ondidscroll12) events are not supported.

#### onScrollFrameBegin9+

onScrollFrameBegin(event: OnScrollFrameBeginCallback)

Triggered at the beginning of each scroll frame. The event parameter provides the pending scroll offset. The event handler can calculate the actual scroll amount based on the use case and return this value as its result. The **Scroll** component then scrolls according to the returned actual scroll amount.

The value of [offsetRemain](#onscrollframebeginhandlerresult18) can be negative.

If the **onScrollFrameBegin** event and [scrollBy](#scrollby9) method are used to implement nested scrolling, set the [EdgeEffect](#edgeeffect) attribute of the scrollable child component to **None**. For example, if a **List** component is nested in the **Scroll** container, [edgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#edgeeffect) of the **List** component must be set to **EdgeEffect.None**. Otherwise, swiping the **List** triggers its edge bounce animation, which results in failed nested scrolling.

This event is triggered when any of the following conditions is met:

1. Scrolling is initiated by user interaction (for example, finger swipe, keyboard, or mouse operation).
2. The Scroll component scrolls by inertia.
3. Scrolling is triggered by calling the fling API.

This event is not triggered when any of the following conditions is met:

1. A scroll control API other than fling is called.
2. The out-of-bounds bounce effect is active.
3. The scrollbar is dragged.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [OnScrollFrameBeginCallback](#onscrollframebegincallback18) | Yes | Callback triggered when each frame scrolling starts. |

#### onScroll(deprecated)

onScroll(event: (xOffset: number, yOffset: number) => void)

Triggered to return the horizontal and vertical offsets, in vp, during scrolling when the specified scroll event occurs.

Trigger conditions:

1. Triggered when the scroll component triggers scrolling. It supports keyboard and mouse operations and other input settings that trigger scrolling.
2. The scroll controller API is called.
3. The out-of-bounds bounce effect is active.

This API is supported since API version 7 and deprecated since API version 12. You are advised to use [onWillScroll](#onwillscroll12) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| xOffset | number | Yes | Horizontal offset relative to the previous frame. A positive offset indicates scrolling to the left, and a negative offset indicates scrolling to the right. Unit: vp |
| yOffset | number | Yes | Vertical offset relative to the previous frame. A positive offset indicates scrolling upward, and a negative offset indicates scrolling downward. Unit: vp |

#### onWillScroll12+

onWillScroll(handler: ScrollOnWillScrollCallback)

Triggered before scrolling.

The callback provides the amount of offset that is about to be scrolled in the current frame, along with the current scroll status and the source of the scrolling operation. The offset provided in the callback is the calculated intended scrolling offset, not the final actual scrolling offset. You can specify the intended scrolling offset for the **Scroll** through the return value of this callback.

Trigger conditions:

1. Triggered when the scroll component triggers scrolling. It supports keyboard and mouse operations and other input settings that trigger scrolling.
2. The scroll controller API is called.
3. The out-of-bounds bounce effect is active.

The scrolling event callback is triggered frequently during scrolling. To avoid frame freezing or dropped frames, do not perform time-consuming operations in this callback. For best practices, see [High-Frequency Callback Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-time-optimization-of-the-main-thread#section10112623611).

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [ScrollOnWillScrollCallback](#scrollonwillscrollcallback12) | Yes | Callback triggered before scrolling. |

#### onDidScroll12+

onDidScroll(handler: ScrollOnScrollCallback)

Triggered when the **Scroll** component scrolls.

The return value is the scrolling offset amount in the current frame, along with the current scroll state.

Trigger conditions:

1. Triggered when the scroll component triggers scrolling. It supports keyboard and mouse operations and other input settings that trigger scrolling.
2. The scroll controller API is called.
3. The out-of-bounds bounce effect is active.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [ScrollOnScrollCallback](#scrollonscrollcallback12) | Yes | Represents the callback triggered when the **Scroll** component scrolls. |

#### onScrollEdge

onScrollEdge(event: OnScrollEdgeCallback)

Triggered when scrolling reaches the edge.

Trigger conditions:

1. Triggered when the scroll component scrolls to the edge. It supports keyboard and mouse operations and other input settings that trigger scrolling.
  2. The scroll controller API is called.
  3. The out-of-bounds bounce effect is active.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [OnScrollEdgeCallback](#onscrolledgecallback18) | Yes | Edge position to scroll to. For horizontal scrolling, [Edge.Center](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edge) represents the start position, and [Edge.Baseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edge) represents the end position. Note: The enum values [Edge.Center](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edge) and [Edge.Baseline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edge) are deprecated. You are advised to use the [onReachStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#onreachstart11) and [onReachEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#onreachend11) to detect when the component reaches its boundary. |

#### onScrollEnd(deprecated)

onScrollEnd(event: () => void)

Triggered when scrolling stops.

Trigger conditions:

1. Triggered when the scroll component stops after scrolling is triggered. It supports keyboard and mouse operations and other input settings that trigger scrolling.
  2. The scroll controller API is called and then stops, with a transition animation.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [onScrollStop](#onscrollstop9) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | () => void | Yes | Callback triggered when scrolling stops. |

#### onScrollStart9+

onScrollStart(event: VoidCallback)

Triggered when scrolling starts and is initiated by the user's finger dragging the **Scroll** component or its scrollbar. This event is also triggered when the animation contained in the scrolling triggered by [Scroller](#scroller) starts.

Trigger conditions:

1. Triggered when the scroll component starts scrolling. It supports keyboard and mouse operations and other input settings that trigger scrolling.
  2. The scroll controller API is called and then starts, with a transition animation.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | Yes | Callback triggered when scrolling starts. |

#### onScrollStop9+

onScrollStop(event: VoidCallback)

Triggered when scrolling stops after the user's finger leaves the screen. This event is also triggered when the animation contained in the scrolling triggered by [Scroller](#scroller) stops.

Trigger conditions:

1. Triggered when the scroll component stops after scrolling is triggered. It supports keyboard and mouse operations and other input settings that trigger scrolling.
  2. The scroll controller API is called and then starts, with a transition animation.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | Yes | Callback triggered when scrolling stops. |

#### onDidZoom20+

onDidZoom(event: ScrollOnDidZoomCallback)

Triggered when the zoom operation of each frame is completed.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [ScrollOnDidZoomCallback](#scrollondidzoomcallback20) | Yes | Callback triggered when the zoom operation of each frame is completed. |

#### onZoomStart20+

onZoomStart(event: VoidCallback)

Triggered when a zoom gesture starts.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | Yes | Callback triggered when the zoom gesture starts. |

#### onZoomStop20+

onZoomStop(event: VoidCallback)

Triggered when a zoom gesture stops.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | Yes | Callback triggered when the zoom gesture stops. |

#### ScrollOnScrollCallback12+

type ScrollOnScrollCallback = (xOffset: number, yOffset: number, scrollState: ScrollState) => void

Represents the callback triggered when the **Scroll** component scrolls.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| xOffset | number | Yes | Horizontal offset relative to the previous frame. A positive offset indicates scrolling to the left, and a negative offset indicates scrolling to the right. Unit: vp |
| yOffset | number | Yes | Vertical offset relative to the previous frame. A positive offset indicates scrolling upward, and a negative offset indicates scrolling downward. Unit: vp |
| scrollState | [ScrollState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#scrollstate) | Yes | Current scroll state. Idle indicates the idle state, Scroll indicates the scrolling state, and Fling indicates the inertial scroll state. |

If the [onScrollFrameBegin](#onscrollframebegin9) event and [scrollBy](#scrollby9) method are used to implement nested scrolling, set the **EdgeEffect** attribute of the scrollable child component to **None**. For example, if a **List** component is nested in the **Scroll** container, [edgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#edgeeffect) of the **List** component must be set to **EdgeEffect.None**.

#### ScrollOnWillScrollCallback12+

type ScrollOnWillScrollCallback = (xOffset: number, yOffset: number, scrollState: ScrollState, scrollSource: ScrollSource) => void | OffsetResult

Callback triggered before scrolling.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| xOffset | number | Yes | Horizontal offset relative to the previous frame. A positive offset indicates scrolling to the left, and a negative offset indicates scrolling to the right. Unit: vp |
| yOffset | number | Yes | Vertical offset relative to the previous frame. A positive offset indicates scrolling upward, and a negative offset indicates scrolling downward. Unit: vp |
| scrollState | [ScrollState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#scrollstate) | Yes | Current scroll state. **Idle** indicates the idle state, **Scroll** indicates the scroll state, and **Fling** indicates the inertial scroll state. |
| scrollSource | [ScrollSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#scrollsource12) | Yes | Source of the current scroll operation. **DRAG** indicates that the scroll is triggered by dragging, **FLING** indicates that the scroll is triggered by inertial sliding, **SCROLLER** indicates that the scroll is triggered by a Scroller method without animation, and **SCROLLER_ANIMATION** indicates that the scroll is triggered by a Scroller method with animation. |

**Return value**

| Type | Description |
| --- | --- |
| void \| [OffsetResult](#offsetresult11) | If **OffsetResult** is returned, the scrolling will be performed with the offsets specified. Otherwise, the scrolling will be performed with the offsets determined by **(xOffset, yOffset)**. |

#### OnScrollEdgeCallback18+

type OnScrollEdgeCallback = (side: Edge) => void

Represents the callback triggered when scrolling reaches an edge.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| side | [Edge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edge) | Yes | Edge position to scroll to. In vertical scroll, **Edge.Top** and **Edge.Start** indicate the start edge, and **Edge.Bottom** and **Edge.End** indicate the end edge. In horizontal scroll, **Edge.Center** indicates the start position in the horizontal direction, and **Edge.Baseline** indicates the end position in the horizontal direction. |

#### OnScrollFrameBeginCallback18+

type OnScrollFrameBeginCallback = (offset: number, state: ScrollState) => OnScrollFrameBeginHandlerResult;

Represents the callback triggered before each frame scrolling starts.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| offset | number | Yes | Amount to scroll by, in vp. |
| state | [ScrollState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#scrollstate) | Yes | Current scroll state. Idle indicates the idle state, Scroll indicates the scroll state, and Fling indicates the inertial scroll state. |

**Return value**

| Type | Description |
| --- | --- |
| [OnScrollFrameBeginHandlerResult](#onscrollframebeginhandlerresult18) | Actual scroll amount. The **Scroll** component will scroll based on the **offsetRemain** in the return value. |

#### OnScrollFrameBeginHandlerResult18+

Represents the actual scroll offset relative to the previous frame returned by [OnScrollFrameBeginCallback](#onscrollframebegincallback18).

To standardize anonymous object definitions, the element definitions here have been revised in API version 18. While historical version information is preserved for anonymous objects, there may be cases where the outer element's @since version number is higher than inner elements'. This does not affect interface usability.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| offsetRemain9+ | number | No | No | Actual scroll offset relative to the previous frame. Unit: vp **Atomic service API**: This API can be used in atomic services since API version 11. |

#### ScrollOnDidZoomCallback20+

type ScrollOnDidZoomCallback = (scale: number) => void

Defines the callback triggered when the scroll scaling of each frame is complete.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scale | number | Yes | Current scale factor. |

#### Scroller

Defines a controller for scrollable container components. It can be bound to a container component to control its scrolling behavior. A single **Scroller** instance cannot control multiple container components simultaneously. Currently, it can be bound to the following components: **ArcList**, **ArcScrollBar**, **List**, **Scroll**, **ScrollBar**, **Grid**, and **WaterFlow**.

1. The binding between the **Scroller** controller and the scroll container component occurs during component creation.
2. The **Scroller** methods can be called normally only after the **Scroller** controller is bound to the scroll container component. Otherwise, depending on the API called, the call may not take effect or may throw an exception.
3. Take [aboutToAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear) as an example. **aboutToAppear** is executed after a new instance of the custom component is created and before its **build()** method is executed. Therefore, if the scroll component is inside the **build()** of a custom component, the internal scroll component has not been created yet when **aboutToAppear** of the custom component is executed, and the **Scroller** methods cannot be called normally.
4. Take onAppear as an example. This callback is triggered after the component is mounted and displayed. Therefore, when the onAppear callback of the scroll component is executed, the scroll component has been created and successfully bound to the Scroller, and the Scroller methods can be called normally.

#### Objects to Import

```
scroller: Scroller = new Scroller();
```

#### constructor

constructor()

A constructor used to create a **Scroller** object.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### scrollTo

scrollTo(options: ScrollOptions)

Scrolls to a specified position. This API can be used for scenarios such as directory navigation, returning to the top, and locating search results.

- If the scrolling speed of the **scrollTo** animation exceeds 200 vp/s, the components within the scrollable area will not respond to click events.
- Component behavior varies:
  - The [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) and [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) components load and lay out all items that are passed through.
  - The **Grid** components and the [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) components in [SLIDING_WINDOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#waterflowlayoutmode12) mode directly estimate the items to be displayed when the jump distance is large (greater than twice the component main axis height). A jump refers to a one-frame scroll.
  - The **WaterFlow** components in [ALWAYS_TOP_DOWN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#waterflowlayoutmode12) mode load and lay out all items passed through when jumping backward (when **dx** or **dy** is positive), and jump directly to the corresponding position when jumping forward (when **dx** or **dy** is negative). A jump refers to a one-frame scroll.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ScrollOptions](#scrolloptions18) | Yes | Parameters for scrolling to a specified position, including fields such as **xOffset**, **yOffset**, **animation**, and **canOverScroll**, used to specify the scroll target position and scroll behavior. |

#### scrollEdge

scrollEdge(value: Edge, options?: ScrollEdgeOptions)

Scrolls to the edge of the container, regardless of the scroll axis direction. **Edge.Top** and **Edge.Start** behave the same, and **Edge.Bottom** and **Edge.End** behave the same. This API can be used for scenarios such as returning to the top and jumping to the end of the content.

By default, the **Scroll** component comes with an animation, while the **Grid**, **List**, and **WaterFlow** components do not.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Edge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edge) | Yes | Edge position to scroll to. |
| options12+ | [ScrollEdgeOptions](#scrolledgeoptions12) | No | Mode for scrolling to the edge position. The fixed scroll speed can be set through the **velocity** field. **Model restriction:** This API can be used only in the stage model. |

#### fling12+

fling(velocity: number): void

The scroll component performs inertial scrolling based on the initial velocity passed in. This API can be used to simulate a fling effect.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| velocity | number | Yes | Initial velocity of the inertial scroll. Unit: vp/s **Note:** If **velocity** is set to **0**, the current scroll does not take effect and no scroll animation is generated. If the value is positive, the component scrolls toward the top; if the value is negative, the component scrolls toward the bottom. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Scrollable Component Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scroll).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100004 | Controller not bound to a component. |

#### scrollPage9+

scrollPage(value: ScrollPageOptions)

Scrolls to the next or previous page.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ScrollPageOptions](#scrollpageoptions14) | Yes | Paging mode. It contains the **next** (whether to page down) and **animation** (whether to enable the paging animation) fields, which are used to specify the paging behavior. |

#### scrollPage(deprecated)

scrollPage(value: { next: boolean, direction?: Axis })

Scrolls to the next or previous page.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [scrollPage9+](#scrollpage9) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| next | boolean | Yes | Whether to turn to the next page. The value **true** means to scroll to the next page, and **false** means to scroll to the previous page. |
| direction | [Axis](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#axis) | No | Scrolling direction: horizontal or vertical. |

#### currentOffset

currentOffset(): OffsetResult

Obtains the current scroll offset.

1. When the **Scroller** is not bound to a component, this API returns **undefined**, which is not declared in the API. It is recommended to use the [offset](#offset23) function, whose return type explicitly includes **undefined**.
2. The **Grid**, **List**, and **WaterFlow** components have a lazy loading mechanism. When the component content has not been loaded and laid out, the total content offset is obtained through estimation, and the estimation result may contain errors. For the **List** component, the [childrenMainSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#childrenmainsize12) attribute can be used to resolve the inaccurate estimation. For **Grid** and **WaterFlow**, there is currently no solution for the inaccurate estimation.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [OffsetResult11+](#offsetresult11) | Current total scroll offset. **xOffset** indicates the total horizontal scroll offset, and **yOffset** indicates the total vertical scroll offset. **Model restriction:** This API can be used only in the stage model. |

#### offset23+

offset(): OffsetResult | undefined

Obtains the current scroll offset. Except for **undefined** in the API declaration, other information is the same as that of the [currentOffset](#currentoffset) API.

**Atomic service API**: This API can be used in atomic services since API version 23.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [OffsetResult](#offsetresult11) \| undefined | Current total scroll offset. **xOffset** indicates the total horizontal scroll offset, and **yOffset** indicates the total vertical scroll offset. If the **Scroller** is not bound to a component, this API returns **undefined**. |

#### scrollToIndex

scrollToIndex(value: number, smooth?: boolean, align?: ScrollAlign, options?: ScrollToIndexOptions)

Scrolls to a specified index, with support for setting an extra offset for the scroll.

When the smooth animation is enabled, all items passed through are loaded and laid out. Loading a large number of items may cause performance issues. To optimize performance, you should first call **scrollToIndex** without animation to jump to a position near the target, and then call **scrollToIndex** with animation to scroll to the target position.

1. This API is supported only by the **ArcList**, **Grid**, **List**, and **WaterFlow** components.
2. When refreshing the data source in [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach), [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-foreach), or [Repeat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-repeat), ensure that this API is called after the data refresh is complete.
3. Since API version 11, [contentStartOffset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#contentstartoffset11) and [contentEndOffset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#contentendoffset11) are supported in **List**. Since API version 22, [contentStartOffset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#contentstartoffset22) and [contentEndOffset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#contentendoffset22) can be set in the **Grid** and **WaterFlow** components.
  - When **contentStartOffset** is set for the scroll container component and **ScrollAlign** is set to **START**, the head of the specified item is aligned with the **contentStartOffset** position of the scroll container component when scrolling ends.
  - When **contentEndOffset** is set for the scroll container component and **ScrollAlign** is set to **END**, the tail of the specified item is aligned with the **contentEndOffset** position of the scroll container component when scrolling ends.
  - When **contentStartOffset** or **contentEndOffset** is set for the scroll container component and **ScrollAlign** is set to **AUTO**, no adjustment is made if the specified item is completely within the display area. Otherwise, based on the principle of the shortest scrolling distance, the head of the specified item is aligned with the **contentStartOffset** position of the scroll component, or the tail of the specified item is aligned with the **contentEndOffset** position of the scroll component, so that the specified item is fully displayed.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Index of the item to be scrolled to in the container. **NOTE** If the value set is a negative value or greater than the maximum index of the items in the container, the value is deemed abnormal, and no scrolling will be performed. |
| smooth | boolean | No | Whether to animate scrolling to the index of a list item. The value **true** indicates that animation is used, and **false** indicates that no animation is used. When not passed, no animation is used by default. Default value: **false**. |
| align | [ScrollAlign](#scrollalign10) | No | Alignment between the element to scroll to and the current container. You can select the corresponding alignment based on whether the item is expected to be displayed at the start, end, or center. Default value: **ScrollAlign.START** for **List**, **ScrollAlign.AUTO** for **Grid**, and **ScrollAlign.START** for **WaterFlow**. **NOTE** This parameter is supported only by the **List**, **Grid**, and **WaterFlow** components. |
| options12+ | [ScrollToIndexOptions](#scrolltoindexoptions12) | No | Options for scrolling to the specified index, including the **extraOffset** field, which specifies the extra offset after scrolling. When not passed, there is no extra offset. **Model restriction:** This API can be used only in the stage model. |

#### scrollBy9+

scrollBy(dx: Length, dy: Length)

Scrolls by the specified amount.

- This API is available for the **ArcList**, **Scroll**, **List**, **Grid**, and **WaterFlow** components.
- Component behavior varies:
  - The [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist) and [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) components load and lay out all items that are passed through.
  - The **Grid** components and the **WaterFlow** components in [SLIDING_WINDOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#waterflowlayoutmode12) mode directly estimate the items to be displayed when the jump distance is large (greater than twice the component main axis height). A jump refers to a one-frame scroll.
  - The **WaterFlow** components in [ALWAYS_TOP_DOWN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#waterflowlayoutmode12) mode load and lay out all items passed through when jumping backward (when **dx** or **dy** is positive), and jump directly to the corresponding position when jumping forward (when **dx** or **dy** is negative). A jump refers to a one-frame scroll.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| dx | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Yes | Amount to scroll by in the horizontal direction. The percentage format is not supported. Value range: (-∞, +∞). |
| dy | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Yes | Amount to scroll by in the vertical direction. The percentage format is not supported. Value range: (-∞, +∞). |

#### isAtEnd10+

isAtEnd(): boolean

Checks whether the component has scrolled to the bottom.

This API is available for the **ArcList**, **Scroll**, **List**, **Grid**, and **WaterFlow** components.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| boolean | The value **true** means that the component has scrolled to the bottom, and **false** means the opposite. |

#### getItemRect11+

getItemRect(index: number): RectResult

Obtains the size and position of a child component relative to its container.

This API is available for the **ArcList**, **Scroll**, **List**, **Grid**, and **WaterFlow** components.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index of the target child component. |

- The value of index must be the index of a child component visible in the display area. Otherwise, the value is considered invalid.
- The size and position returned for an invalid value are both 0.

**Return value**

| Type | Description |
| --- | --- |
| [RectResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-on-child-touch-test#rectresult) | Size and position of the child component relative to the component. Unit: vp |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Scrollable Component Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scroll).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100004 | Controller not bound to a component. |

#### getItemIndex14+

getItemIndex(x: number, y: number): number

Obtains the index of a child component based on coordinates.

This API is available for the **List**, **Grid**, and **WaterFlow** components.

**Atomic service API**: This API can be used in atomic services since API version 14.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X-coordinate, in vp. |
| y | number | Yes | Y-coordinate, in vp. |

**Note:** If the coordinates do not hit any child component, **-1** is returned.

**Return value**

| Type | Description |
| --- | --- |
| number | Index of the child component hit by the coordinates. If the coordinates do not hit any child component, **-1** is returned. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Scrollable Component Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scroll).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100004 | Controller not bound to a component. |

#### contentSize22+

contentSize(): SizeResult

Obtains the total size of the scrollable component's content.

- For the **Grid**, **List**, **WaterFlow**, and **Scroll** components, the content size along the main axis is the total size of all child components after layout, and the content size along the cross axis is the component's own cross-axis size minus the **padding** and **border**.
- The **Grid**, **List**, and **WaterFlow** components have a lazy loading mechanism. This API relies on the laid-out child nodes for estimation. If the component content is not fully laid out and the child component heights are inconsistent, the estimation result may be inaccurate, and developers need to adapt accordingly. For example, the **List** component can use the **childrenMainSize** attribute to resolve the estimation inaccuracy.
- If the app dynamically adds or removes child nodes, the app needs to dynamically obtain the total content size to ensure the timeliness of the result returned by this API.
- When **scrollable** of the **Scroll** component is set to **ScrollDirection.FREE** (free scroll mode), the total content size obtained is the total size of the child components after scaling.
- When **scrollable** of the **Scroll** component is set to **ScrollDirection.None** (non-scrollable), the total content size obtained is **0**.
- When the **Grid** component has both **columnsTemplate** and **rowsTemplate** set, or neither of them set, it is in a non-scrollable scenario. In this case, the total content size obtained has a height of 0 and a width equal to the width of the Grid component's content area.

**Atomic service API**: This API can be used in atomic services since API version 22.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [SizeResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-layout#sizeresult10) | Total size of the scroll component content. The content size in the main axis direction is the total size of all child components after layout, and the content size in the cross axis direction is the size of the component itself in the cross axis direction minus the **padding** and **border**. Unit: vp |

**Error codes**

For details about the error codes, see [Scrollable Component Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scroll).

| ID | Error Message |
| --- | --- |
| 100004 | Controller not bound to a component. |

#### getFrameNode

getFrameNode(): FrameNode | undefined

Obtains the **FrameNode** bound to the current **Scroller**.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Since**: 26.0.0

**Return value**

| Type | Description |
| --- | --- |
| [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) \| undefined | If the scroller has been bound to a scrolling component such as **Scroll**, **List**, **Grid**, or **WaterFlow**, the **FrameNode** of the corresponding component is returned. Otherwise, **undefined** is returned. |

#### OffsetResult11+

Represents the offset values resulting from a scroll operation.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| xOffset | number | No | No | Horizontal scroll offset. Unit: vp. |
| yOffset | number | No | No | Vertical scroll offset. Unit: vp. |

#### ScrollAnimationOptions12+

Provides parameters for customizing scroll animations.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| duration | number | No | Yes | Scrolling duration. Default value: **1000** Unit: ms **NOTE** A value less than 0 evaluates to the default value. |
| curve | [Curve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#curve) \| [ICurve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-curve#icurve9) | No | Yes | Scrolling curve. Default value: **Curve.Ease** |
| canOverScroll | boolean | No | Yes | Whether the scroll animation is converted to an out-of-bounds bounce animation after reaching the boundary. Default value: **false** **NOTE** This conversion occurs only when **canOverScroll** is **true** and the component's **edgeEffect** attribute is set to [EdgeEffect.Spring](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edgeeffect). When **canOverScroll** is **false**, the animation stops directly at the boundary without converting to a bounce animation. Since API version 20, if **canOverScroll** in [ScrollOptions](#scrolloptions18) is **true**, the scroll animation can remain at the boundary. After exceeding the boundary, it will not be converted to a bounce animation. |

#### ScrollAlign10+

Enumerates alignment modes.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| START | 0 | Start alignment. Aligns the start of the specified item with the start of the scrollable container. |
| CENTER | 1 | Center alignment. Centers the specified item along the main axis within the scrollable container. |
| END | 2 | End alignment. Aligns the end of the specified item with the end of the scrollable container. |
| AUTO | 3 | Automatic alignment. If the specified item is entirely within the visible area, no adjustment is made. Otherwise, following the shortest-scroll-distance principle, either the start or the end of the item is aligned with the scrollable container to make the item fully visible. |

#### ScrollToIndexOptions12+

Provides parameters for scrolling to a specific index.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| extraOffset | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Extra offset for scrolling to a specified index. A positive value offsets the scroll position downward (or toward the end); a negative value offsets it upward (or toward the start). |

#### ScrollPageOptions14+

Provides parameters for page scrolling behavior.

**Atomic service API**: This API can be used in atomic services since API version 14.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| next | boolean | No | No | Whether to turn to the next page. The value **true** means to scroll to the next page, and **false** means to scroll to the previous page. |
| animation | boolean | No | Yes | Whether to enable the page-turning animation. The value **true** means to enable the page-turning animation, and **false** means the opposite. Default value: **false** |

#### OffsetOptions12+

Provides parameters for setting the initial scrolling offset.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| xOffset | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Horizontal scroll offset. Default value: 0 The unit is vp when the parameter type is number. |
| yOffset | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Vertical scroll offset. Default value: 0 The unit is vp when the parameter type is number. |

#### ScrollEdgeOptions12+

Provides parameters for scrolling to the edge of a scrollable container.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| velocity | number | No | Yes | Fixed velocity for scrolling to the container edge. When not set or set to a value less than or equal to 0, the fixed velocity setting does not take effect. Default value: **0** Unit: vp/s |

#### ScrollOptions18+

Provides parameters for scrolling to a specific position in a scrollable container.

To standardize anonymous object definitions, the element definitions here have been revised in API version 18. While historical version information is preserved for anonymous objects, there may be cases where the outer element's @since version number is higher than inner elements'. This does not affect interface usability.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| xOffset10+ | number \| string | No | No | Total horizontal scroll offset. **NOTE** Percentage is not supported. This parameter takes effect only when the scroll axis is the x-axis. Value range: when the value is less than 0, for scrolling without animation, the value is processed as 0. For scrolling with animation, scrolling stops after reaching the start position by default. The **animation** parameter can be set to enable the bounce animation when scrolling goes beyond the boundary. When the parameter type is number, the unit is vp. **Atomic service API:** This API can be used in atomic services since API version 11. |
| yOffset10+ | number \| string | No | No | Total vertical scroll offset. **Note:** Setting a percentage is not supported. It takes effect only when the scroll axis is the y-axis. Value range: when the value is less than 0, for scrolling without animation, the value is handled as 0. For scrolling with animation, the scroll stops at the start position by default. The **animation** parameter can be set to start a bounce animation when the scroll overscrolls. When the parameter type is number, the unit is vp. **Atomic service API:** Since API version 11, this API can be used in atomic services. |
| animation10+ | [ScrollAnimationOptions](#scrollanimationoptions12) \| boolean | No | Yes | Animation configuration. - **ScrollAnimationOptions**: custom scroll animation effect. - **boolean**: enables the default spring animation effect. Default value: **ScrollAnimationOptions: { duration: 1000, curve: Curve.Ease, canOverScroll: false }** **boolean: false** **NOTE** Currently, **List**, **Scroll**, **Grid**, and **WaterFlow** all support the boolean type and the ICurve curve. **Atomic service API:** This API can be used in atomic services since API version 11. |
| canOverScroll20+ | boolean | No | Yes | Whether the scroll target position is allowed to stay beyond the boundary. This setting only takes effect when the component's **edgeEffect** is set to **EdgeEffect.Spring**. **true**: The scroll position can stay beyond the boundary. **false**: The scroll position cannot stay beyond the boundary. Default value: **false** **Atomic service API**: This API can be used in atomic services since API version 20. |

#### UIScrollEvent19+

Represents the return value of the [getEvent('Scroll')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#geteventscroll19) method in **frameNode**, which can be used to set scroll events for a **Scroll** node.

**UIScrollEvent** inherits from [UIScrollableCommonEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common#uiscrollablecommonevent19).

#### setOnWillScroll19+

setOnWillScroll(callback: ScrollOnWillScrollCallback | undefined): void

Triggered for the [onWillScroll](#onwillscroll12) event.

Passing **undefined** as the input parameter resets the event callback.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [ScrollOnWillScrollCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollonwillscrollcallback12) \| undefined | Yes | Callback for the **onWillScroll** event. |

#### setOnDidScroll19+

setOnDidScroll(callback: ScrollOnScrollCallback | undefined): void

Triggered for the [onDidScroll](#ondidscroll12) event.

Passing **undefined** as the input parameter resets the event callback.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [ScrollOnScrollCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollonscrollcallback12) \| undefined | Yes | Callback for the **onDidScroll** event. |

#### Examples

#### Example 1: Setting the Scroller

This example demonstrates the use of some attributes of the **Scroll** component and the **Scroller**.

```
// xxx.ets
import { curves } from '@kit.ArkUI';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct ScrollExample {
  scroller: Scroller = new Scroller();
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];

  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      Scroll(this.scroller) {
        Column() {
          ForEach(this.arr, (item: number) => {
            Text(item.toString())
              .width('90%')
              .height(150)
              .backgroundColor(0xFFFFFF)
              .borderRadius(15)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .margin({ top: 10 })
          }, (item: number) => item.toString())
        }.width('100%')
      }
      .scrollable(ScrollDirection.Vertical) // The scrollbar scrolls in the vertical direction.
      .scrollBar(BarState.On) // The scrollbar is always displayed.
      .scrollBarColor(Color.Gray) // The scrollbar color is gray.
      .scrollBarWidth(10) // The scrollbar width is 10.
      .friction(0.6)
      .edgeEffect(EdgeEffect.None)
      .onWillScroll((xOffset: number, yOffset: number, scrollState: ScrollState) => {
        console.info(`onWillScroll xOffset = ${xOffset}, yOffset = ${yOffset}, scrollState = ${scrollState}`);
      })
      .onScrollEdge((side: Edge) => {
        console.info('To the edge');
      })
      .onScrollStop(() => {
        console.info('Scroll Stop');
      })

      Button('scroll 150')
        .height('5%')
        .onClick(() => { // Scroll down 150.0vp.
          this.scroller.scrollBy(0, 150);
        })
        .margin({ top: 10, left: 20 })
      Button('scroll 100')
        .height('5%')
        .onClick(() => { // Click to scroll down by 100.0 vp.
          const yOffset: number = this.scroller.currentOffset().yOffset;
          this.scroller.scrollTo({ xOffset: 0, yOffset: yOffset + 100 });
        })
        .margin({ top: 60, left: 20 })
      Button('scroll 100')
        .height('5%')
        .onClick(() => {// Click to scroll down by 100.0 vp. An animation is applied to the scrolling.
          let curve = curves.interpolatingSpring(10, 1, 228, 30); // Create a spring curve.
          const yOffset: number = this.scroller.currentOffset().yOffset;
          this.scroller.scrollTo({ xOffset: 0, yOffset: yOffset + 100, animation: { duration: 1000, curve: curve } });
        })
        .margin({ top: 110, left: 20 })
      Button('back top')
        .height('5%')
        .onClick(() => { // Click to go back to the top.
          this.scroller.scrollEdge(Edge.Top);
        })
        .margin({ top: 160, left: 20 })
      Button('next page')
        .height('5%')
        .onClick(() => { // Click to go to the next page.
          this.scroller.scrollPage({ next: true ,animation: true });
        })
        .margin({ top: 210, left: 20 })
      Button('fling -3000')
        .height('5%')
        .onClick(() => { // Trigger a fling with an initial velocity of -3000 vp/s.
          try {
            this.scroller.fling(-3000);
          } catch (error) {
            let err: BusinessError = error as BusinessError;
            console.error(`Failed to execute fling scroll. Code: ${err.code}, message: ${err.message}`);
          }
        })
        .margin({ top: 260, left: 20 })
      Button('scroll to bottom 700')
        .height('5%')
        .onClick(() => {// After the button is clicked, the component scrolls to the bottom edge at a velocity of 700 vp/s.
          this.scroller.scrollEdge(Edge.Bottom, { velocity: 700 });
        })
        .margin({ top: 310, left: 20 })
    }.width('100%').height('100%').backgroundColor(0xDCDCDC)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/YOym_06hT7q4AhV3zJAHRQ/en-us_image_0000002828550979.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B660BFB643DE04283AD5362D3D5ABEAB25CEA0AA98FE95D8145F4C0A761AE4A)

#### Example 2: Implementing Nested Scrolling (Method 1)

This example uses the **onScrollFrameBegin** event to achieve nested scrolling between an inner **List** component and an outer **Scroll** component.

```
import { LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct NestedScroll {
  @State listPosition: number = 0; // 0 indicates scrolling to the top of the list, 1 indicates scrolling to the middle of the list, and 2 indicates scrolling to the bottom of the list.
  private arr: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
  private scrollerForScroll: Scroller = new Scroller();
  private scrollerForList: Scroller = new Scroller();

  build() {
    Flex() {
      Scroll(this.scrollerForScroll) {
        Column() {
          Text('Scroll Area')
            .width('100%')
            .height('40%')
            .backgroundColor(0X330000FF)
            .fontSize(16)
            .textAlign(TextAlign.Center)
            .onClick(() => {
              this.scrollerForList.scrollToIndex(5, false, ScrollAlign.START, { extraOffset: LengthMetrics.vp(5) });
            })

          List({ space: 20, scroller: this.scrollerForList }) {
            ForEach(this.arr, (item: number) => {
              ListItem() {
                Text('ListItem' + item)
                  .width('100%')
                  .height('100%')
                  .borderRadius(15)
                  .fontSize(16)
                  .textAlign(TextAlign.Center)
                  .backgroundColor(Color.White)
              }.width('100%').height(100)
            }, (item: number) => item.toString())
          }
          .width('100%')
          .height('50%')
          .edgeEffect(EdgeEffect.None)
          .friction(0.6)
          .onReachStart(() => {
            this.listPosition = 0;
          })
          .onReachEnd(() => {
            this.listPosition = 2;
          })
          .onScrollFrameBegin((offset: number) => {
            if ((this.listPosition == 0 && offset <= 0) || (this.listPosition == 2 && offset >= 0)) {
              this.scrollerForScroll.scrollBy(0, offset);
              return { offsetRemain: 0 };
            }
            this.listPosition = 1;
            return { offsetRemain: offset };
          })

          Text('Scroll Area')
            .width('100%')
            .height('40%')
            .backgroundColor(0X330000FF)
            .fontSize(16)
            .textAlign(TextAlign.Center)
        }
      }
      .width('100%').height('100%')
    }.width('100%').height('100%').backgroundColor(0xDCDCDC).padding(20)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/0OHjEUYlQTyILWJU5MV4Ww/en-us_image_0000002828670911.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=517C6D217D1655CBF619226707395ADD189BC9ADD177B5AD2F58DAC8279DB57E)

#### Example 3: Implementing Nested Scrolling (Method 2)

This example uses the [nestedScroll](#nestedscroll10) attribute to achieve nested scrolling between an inner **List** component and an outer **Scroll** component.

```
@Entry
@Component
struct StickyNestedScroll {
  @State arr: number[] = [];

  @Styles
  listCard() {
    .backgroundColor(Color.White)
    .height(72)
    .width('100%')
    .borderRadius(12)
  }

  build() {
    Scroll() {
      Column() {
        Text('Scroll Area')
          .width('100%')
          .height('40%')
          .backgroundColor('#0080DC')
          .textAlign(TextAlign.Center)
        Tabs({ barPosition: BarPosition.Start }) {
          TabContent() {
            List({ space: 10 }) {
              ForEach(this.arr, (item: number) => {
                ListItem() {
                  Text('item' + item)
                    .fontSize(16)
                }.listCard()
              }, (item: number) => item.toString())
            }.width('100%')
            .edgeEffect(EdgeEffect.Spring)
            .nestedScroll({
              scrollForward: NestedScrollMode.PARENT_FIRST,
              scrollBackward: NestedScrollMode.SELF_FIRST
            })
          }.tabBar('Tab1')

          TabContent() {
          }.tabBar('Tab2')
        }
        .vertical(false)
        .height('100%')
      }.width('100%')
    }
    .edgeEffect(EdgeEffect.Spring)
    .friction(0.6)
    .backgroundColor('#DCDCDC')
    .scrollBar(BarState.Off)
    .width('100%')
    .height('100%')
  }

  aboutToAppear() {
    for (let i = 0; i < 30; i++) {
      this.arr.push(i);
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/l6Yzolf-RISKL7x3kKEYzg/en-us_image_0000002800271028.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=74BD12F3772BBAA9134DCD3AB8C23608CFF652EBABF90F1175933EE686A0CAAF)

#### Example 4: Implementing Nested Scrolling with Parent-to-Child Scrolling Propagation

This example demonstrates how to propagate scrolling from a parent component to a child component using the [enableScrollInteraction](#enablescrollinteraction10) attribute and the [onScrollFrameBegin](#onscrollframebegin9) event.

```
@Entry
@Component
struct NestedScroll {
  private headerHeight: number = 0;
  private arr: number[] = [];
  private scrollerForParent: Scroller = new Scroller();
  private scrollerForChild: Scroller = new Scroller();

  aboutToAppear(): void {
    for (let i = 0; i < 10; i++) {
      this.arr.push(i);
    }
  }

  build() {
    Scroll(this.scrollerForParent) {
      Column() {
        Text('Scroll Area')
          .width('100%')
          .height('40%')
          .backgroundColor(0X330000FF)
          .fontSize(16)
          .textAlign(TextAlign.Center)
          .onClick(() => {
            this.scrollerForChild.scrollToIndex(5);
          })
          .onSizeChange((oldValue: SizeOptions, newValue: SizeOptions) => {
            this.headerHeight = newValue.height! as number;
          })
        List({ space: 20, scroller: this.scrollerForChild }) {
          ForEach(this.arr, (item: number) => {
            ListItem() {
              Text('ListItem' + item)
                .width('100%')
                .height('100%')
                .borderRadius(15)
                .fontSize(16)
                .textAlign(TextAlign.Center)
                .backgroundColor(Color.White)
            }.width('100%').height(100)
          }, (item: number) => item.toString())
        }
        .width('100%')
        .height('100%')
        .edgeEffect(EdgeEffect.None)
        .scrollBar(BarState.Off)
        .enableScrollInteraction(false)

        Text('Scroll Area')
          .width('100%')
          .height('40%')
          .backgroundColor(0X330000FF)
          .fontSize(16)
          .textAlign(TextAlign.Center)
      }
    }
    .scrollBar(BarState.Off)
    .edgeEffect(EdgeEffect.Spring)
    .onScrollFrameBegin((offset: number, state: ScrollState) => {
      let retOffset = offset;
      let currOffset = this.scrollerForParent.currentOffset().yOffset;
      let newOffset = currOffset + offset;
      if (offset > 0) {
        if (this.scrollerForChild.isAtEnd()) {
          return { offsetRemain: offset };
        }
        if (newOffset > this.headerHeight) {
          retOffset = this.headerHeight - currOffset;
        }
        this.scrollerForChild.scrollBy(0, offset - retOffset);
      } else {
        if (this.scrollerForChild.currentOffset().yOffset <= 0) {
          return { offsetRemain: offset };
        }
        if (newOffset < this.headerHeight) {
          retOffset = this.headerHeight - currOffset;
        }
        this.scrollerForChild.scrollBy(0, offset - retOffset);
      }
      return { offsetRemain: retOffset };
    })
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/RgomgujSSimZwZfv3fdBuQ/en-us_image_0000002800111090.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=530FDC068EA7B247AB6968B0ED7FC57AFD9BEE77BC821842F1462240A9E97601)

#### Example 5: Setting Scroll Snapping

This example shows how to set scroll snapping for a **Scroll** component.

```
@Entry
@Component
struct Index {
  scroller: Scroller = new Scroller();
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15];
  build() {
    Scroll(this.scroller) {
      Column() {
        ForEach(this.arr, (item: number) => {
          Text(item.toString())
            .width('90%')
            .height(200)
            .backgroundColor(0xFFFFFF)
            .borderWidth(1)
            .borderColor(Color.Black)
            .borderRadius(15)
            .fontSize(16)
            .textAlign(TextAlign.Center)
        }, (item: number) => item.toString())
      }.width('100%').backgroundColor(0xDCDCDC)
    }
    .backgroundColor(Color.Yellow)
    .height('100%')
    .edgeEffect(EdgeEffect.Spring)
    .scrollSnap({snapAlign:ScrollSnapAlign.START, snapPagination:400, enableSnapToStart:true, enableSnapToEnd:true})
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/sMROyHYBT8-rlSn0E_4iHA/en-us_image_0000002828550981.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=10AD9724E86D0C6A88816599A9B234A984EF9C3A021620F54226E8943CE61CC3)

#### Example 6: Obtaining the Index of a Child Component

This example demonstrates how to obtain the index of a child component in a **List** component.

```
// xxx.ets
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct ListExample {
  private arr: number[] = [];
  private scroller: ListScroller = new ListScroller();
  @State listSpace: number = 10;
  @State listChildrenSize: ChildrenMainSize = new ChildrenMainSize(120);
  @State listIndex: number = -1;
  @State itemBackgroundColorArr: boolean[] = [];
  aboutToAppear(){
    // Initialize the data source.
    for (let i = 0; i < 10; i++) {
      this.arr.push(i);
      this.itemBackgroundColorArr.push(false);
    }
    try {
      this.listChildrenSize.splice(0, 5, [100, 100, 100, 100, 100]);
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      console.error(`Failed to splice childrenMainSize for first 5 items. Code: ${err.code}, message: ${err.message}`);
    }
  }
  build() {
    Column() {
      List({ space: this.listSpace, initialIndex: 4, scroller: this.scroller }) {
        ForEach(this.arr, (item: number) => {
          ListItem() {
            Text('item-' + item)
              .height( item < 5 ? 100 : this.listChildrenSize.childDefaultSize)
              .width('90%')
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor( this.itemBackgroundColorArr[item] ? 0x68B4FF: 0xFFFFFF)
          }
        }, (item: number) => item.toString())
      }
      .backgroundColor(Color.Gray)
      .layoutWeight(1)
      .scrollBar(BarState.On)
      .childrenMainSize(this.listChildrenSize)
      .alignListItem(ListItemAlign.Center)
      .gesture(
        PanGesture()
          .onActionUpdate((event: GestureEvent) => {
            if (event.fingerList[0] != undefined && event.fingerList[0].localX != undefined && event.fingerList[0].localY != undefined) {
              try {
                this.listIndex = this.scroller.getItemIndex(event.fingerList[0].localX, event.fingerList[0].localY);
              } catch (error) {
                let err: BusinessError = error as BusinessError;
                console.error(`Failed to get item index from scroller. Code: ${err.code}, message: ${err.message}`);
              }
              if (this.listIndex >= 0 && this.listIndex < this.itemBackgroundColorArr.length) {
                this.itemBackgroundColorArr[this.listIndex] = true;
              }
            }
          })
      )
      .gesture(
        TapGesture({ count: 1 })
          .onAction((event: GestureEvent) => {
            if (event) {
              this.itemBackgroundColorArr = this.arr.map(() => false);
            }
          })
      )

      Text('You are currently at index '+ this.listIndex)
        .fontColor(Color.Red)
        .height(50)
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/MIokQ0seTJKj25pHcLqAPw/en-us_image_0000002828670913.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=6ABE92769AE228ADDA9DCA6B510564BBAA59A7121ED0CBA4D6D789CAA9A58E92)

#### Example 7: Setting Edge Fading

This example demonstrates how to implement a **Scroll** component with an edge fading effect and set the length of the fading edge.

```
// xxx.ets
import { LengthMetrics } from '@kit.ArkUI';
@Entry
@Component
struct ScrollExample {
  scroller: Scroller = new Scroller();
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];

  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      Scroll(this.scroller) {
        Column() {
          ForEach(this.arr, (item: number) => {
            Text(item.toString())
              .width('90%')
              .height(150)
              .backgroundColor(0xFFFFFF)
              .borderRadius(15)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .margin({ top: 10 })
          }, (item: number) => item.toString())
        }.width('100%')
      }
      .fadingEdge(true,{fadingEdgeLength:LengthMetrics.vp(80)})

    }.width('100%').height('100%').backgroundColor(0xDCDCDC)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/qkbtzfKhR36KKDObuUBWVg/en-us_image_0000002800271030.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1647BC5C1264E926EE105C53724AD043715316DF074D9455A77F18BE5F72308)

#### Example 8: Setting the Single-Side Edge Effect

This example demonstrates how to set a single-side edge effect for the **Scroll** component using the [edgeEffect](#edgeeffect) API.

```
// xxx.ets
@Entry
@Component
struct ScrollExample {
  scroller: Scroller = new Scroller();
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];

  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      Scroll(this.scroller) {
        Column() {
          ForEach(this.arr, (item: number) => {
            Text(item.toString())
              .width('90%')
              .height(150)
              .backgroundColor(0xFFFFFF)
              .borderRadius(15)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .margin({ top: 10 })
          }, (item: number) => item.toString())
        }.width('100%')
      }
      .edgeEffect(EdgeEffect.Spring,{alwaysEnabled:true,effectEdge:EffectEdge.START})
    }.width('100%').height('100%').backgroundColor(0xDCDCDC)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/y2V1h8lZQy2Ur_fdqVDfmA/en-us_image_0000002800111092.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AF0DBC856A312640D597A39799D83FD1BEEEA3960C089150B85922C70FAA877)

#### Example 9: Implementing the Swipe-to-Turn-Pages Effect

This example demonstrates how to implement the swipe-to-turn-pages feature for a **Scroll** component using the [enablePaging](#enablepaging11) API.

```
// xxx.ets
@Entry
@Component
struct EnablePagingExample {
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

  build() {
    Stack({ alignContent: Alignment.Center }) {
      Scroll() {
        Column() {
          ForEach(this.arr, (item: number) => {
            Text(item.toString())
              .width('100%')
              .height('100%')
              .borderRadius(15)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .backgroundColor(0xFFFFFF)
          }, (item: number) => item.toString())
        }
      }.width('90%').height('90%')
      .enablePaging(true)
    }.width('100%').height('100%').backgroundColor(0xDCDCDC)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/ivpgKXBTQ3qokoVdcpI6ew/en-us_image_0000002828550983.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=E92B85A975A33AD230587404C05AAC66AB983447D4A6C7CB4ED18C225413D2BF)

#### Example 10: Implementing the Overscroll Stay Effect

This example demonstrates how to implement the overscroll stay effect for a **Scroll** component using the [scrollTo](#scrollto) API.

```
// xxx.ets
import { curves } from '@kit.ArkUI';

@Entry
@Component
struct StickyNestedScroll {
  scroller: Scroller = new Scroller();

  build() {
    Column() {
      Row() {
        Button('scrollTo: Animation').onClick(() => {
          let curve = curves.interpolatingSpring(0.5, 5, 10, 15) // Create a spring curve.
          const yOffset: number = this.scroller.currentOffset().yOffset;
          this.scroller.scrollTo({
            xOffset: 0,
            yOffset: yOffset - 100,
            animation: { duration: 1000, curve: curve, canOverScroll: true },
            canOverScroll: true
          })
        }).margin({ top: 10 })
        Button('scrollTo: No Animation').onClick(() => {
          const yOffset: number = this.scroller.currentOffset().yOffset;
          this.scroller.scrollTo({
            xOffset: 0,
            yOffset: yOffset - 100,
            animation: false,
            canOverScroll: true
          })
        }).margin({ top: 10, left: 20 })
      }.margin({ bottom: 20 })

      Scroll(this.scroller) {
        Column() {
          Text('Scroll Area')
            .width('100%')
            .height('100%')
            .backgroundColor('#0080DC')
            .textAlign(TextAlign.Center)
        }
        .width('100%')
        .height('100%')
      }
      .scrollable(ScrollDirection.Vertical)
      .edgeEffect(EdgeEffect.Spring) // Set the edge effect.
      .fadingEdge(false) // Disable the edge fading effect.
      .scrollBar(BarState.Auto)
      .friction(undefined)
      .backgroundColor('#DCDCDC')
      .width('100%')
      .height('50%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/7Y0FZJHmQ96PCnP7bAUoYg/en-us_image_0000002828670915.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=14BC45E8B682FAA2BF9E9B0F82C15FE5DA337C2B94DCEA3E953131AC53976ED8)

#### Example 11: Implementing Free Scrolling and Scaling

This example demonstrates how to implement free scrolling and scaling of the **Scroll** component. This functionality is supported since API version 20.

```
@Entry
@Component
struct ScrollZoomExample {
  @State currScale:number = 1;
  build() {
    Column() {
      Scroll() {
        Image($r('app.media.image1')) // 'app.media.image1' is only as an example. Replace it with the actual image.
      }
      .height(400)
      .scrollable(ScrollDirection.FREE)
      .minZoomScale(1)
      .maxZoomScale(2)
      .zoomScale(this.currScale!!)
      .enableBouncesZoom(true)
      .onDidZoom((scale: number) => {
        console.info(`onDidZoom:${scale}`);
      })
      .onZoomStart(() => {
        console.info('onZoomStart');
      })
      .onZoomStop(() => {
        console.info('onZoomStop');
      })
    }.width('100%').height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/RrsSrr11RhOz4YUtTWad7A/en-us_image_0000002800271032.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=17981E3440D96BD6DECECDF13DD0359A6DDA30E9897D1FBE3BCB81E87452E476)

#### Example 12: Obtaining the Total Content Size

This example demonstrates how to obtain the total content size. This functionality is supported since API version 22.

```
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct ScrollExample1 {
  scroller: Scroller = new Scroller();
  private arr: number[] = []

  aboutToAppear() {
    for (let j = 0; j < 10; j++) {
      this.arr.push(j);
    }
  }

  @State contentWidth: number = -1;
  @State contentHeight: number = -1;

  build() {
    Column() {
      Text('Set Scroller Controller and ForEach')
      Row() {
        // Button to obtain the content size.
        Button('GetContentSize')
          .onClick(() => {
            // Scroller throws an exception when not bound to a component; wrap with try-catch for safety.
            try {
              // Obtain the content width using contentSize.
              this.contentWidth = this.scroller.contentSize().width;
              // Obtain the content height using contentSize.
              this.contentHeight = this.scroller.contentSize().height;
            } catch (error) {
              let err: BusinessError = error as BusinessError;
              console.error(`Failed to get contentSize. Code: ${err.code}, message: ${err.message}`);
            }
          })
        // Display the obtained content size.
        Text('Width: ' + this.contentWidth + ', Height: ' + this.contentHeight)
          .fontColor(Color.Red)
          .height(50)
      }

      Stack({ alignContent: Alignment.TopStart }) {
        Scroll(this.scroller) {
          Column() {
            ForEach(this.arr, (item: number) => {
              Text(item.toString())
                .width('90%')
                .height(150)
                .backgroundColor(0xFFFFFF)
                .borderRadius(15)
                .fontSize(16)
                .textAlign(TextAlign.Center)
                .margin({ top: 10 })
            }, (item: number) => item.toString())
          }.width('100%')
        }
        .scrollable(ScrollDirection.Vertical) // The scrollbar scrolls in the vertical direction.
        .scrollBar(BarState.On) // The scrollbar is always displayed.
        .scrollBarColor(Color.Gray) // The scrollbar color is gray.
        .scrollBarWidth(10) // The scrollbar width is 10.
        .friction(0.6)
        .edgeEffect(EdgeEffect.None)
      }.width('100%').height('100%').backgroundColor(0xDCDCDC)
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/DwiGrhgBQCGhIpRFlbQVPw/en-us_image_0000002800111094.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=89FC233709489A48DCAAD8455E74C5A10B003176522DD1B0D1E30BF978045AB2)

#### Example 13: Setting Scrolling Events

This example obtains a [UIScrollEvent](#uiscrollevent19) instance via [getEvent('Scroll')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#geteventscroll19) on a FrameNode and sets scroll event callbacks for a **Scroll** component. This approach is intended for scenarios where the page code cannot be directly modified to use declarative callbacks.

The **UIScrollEvent** API is supported since API version 19.

```
import { NodeController, FrameNode, typeNode } from '@kit.ArkUI';

class MyNodeController extends NodeController {
  public rootNode: FrameNode | null = null;

  makeNode(uiContext: UIContext): FrameNode | null {
    this.rootNode = new FrameNode(uiContext);
    this.rootNode.commonAttribute.width(100);
    return this.rootNode;
  }

  addCommonEvent(frameNode: FrameNode) {
    // Obtain the Scroll event object.
    let scrollEvent: UIScrollEvent | undefined = typeNode.getEvent(frameNode, 'Scroll');

    // Set the OnWillScroll callback.
    scrollEvent?.setOnWillScroll((xOffset: number, yOffset: number, scrollState: ScrollState,
      scrollSource: ScrollSource) => {
      console.info(`onWillScroll xOffset = ${xOffset}, yOffset = ${yOffset}, scrollState = ${scrollState}, scrollSource = ${scrollSource}`);
    });

    // Set the OnDidScroll callback.
    scrollEvent?.setOnDidScroll((xOffset: number, yOffset: number, scrollState: ScrollState) => {
      console.info(`onDidScroll xOffset = ${xOffset}, yOffset = ${yOffset}, scrollState = ${scrollState}`);
    });

    // Set the OnReachStart callback.
    scrollEvent?.setOnReachStart(() => {
      console.info('onReachStart');
    });

    // Set the OnReachEnd callback.
    scrollEvent?.setOnReachEnd(() => {
      console.info('onReachEnd');
    });

    // Set the OnScrollStart callback.
    scrollEvent?.setOnScrollStart(() => {
      console.info('onScrollStart');
    });

    // Set the OnScrollStop callback.
    scrollEvent?.setOnScrollStop(() => {
      console.info('onScrollStop');
    });

    // Set the OnScrollFrameBegin callback.
    scrollEvent?.setOnScrollFrameBegin((offset: number, state: ScrollState) => {
      console.info(`onScrollFrameBegin offset = ${offset}, state = ${state}`);
      return undefined;
    });
  }
}

@Entry
@Component
struct Index {
  @State index: number = 0;
  private myNodeController: MyNodeController = new MyNodeController();
  @State numbers: string[] = [];

  aboutToAppear() {
    for (let i = 0; i < 30; i++) {
      this.numbers.push(`${i + 1}`);
    }
  }

  build() {
    Column() {
      Button('add CommonEvent to Scroll')
        .onClick(() => {
          this.myNodeController!.addCommonEvent(this.myNodeController!.rootNode!.getParent()!.getPreviousSibling()!)
        })
      Scroll() {
        Column() {
          ForEach(this.numbers, (day: string, index: number) => {
            Column() {
              Text(day)
                .fontSize(16)
                .backgroundColor(0xF9CF93)
                .width('90%')
                .height(80)
                .textAlign(TextAlign.Center)
                .margin({ top: 10 })
            }
            .width('100%')
            .justifyContent(FlexAlign.Center)
            .alignItems(HorizontalAlign.Center)
          }, (day: string, index: number) => index.toString() + day)
        }
      }
      .scrollable(ScrollDirection.Vertical)
      .edgeEffect(EdgeEffect.Spring)
      .width('90%')
      .backgroundColor(0xFAEEE0)
      .height(300)
      NodeContainer(this.myNodeController)
    }
  }
}
```
