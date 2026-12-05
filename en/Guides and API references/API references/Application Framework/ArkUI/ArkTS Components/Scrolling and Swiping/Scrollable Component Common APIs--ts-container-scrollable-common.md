---
title: "Scrollable Component Common APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scrollable-common
fileName: ts-container-scrollable-common
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Scrolling and Swiping"
updated: "2026-12-02 11:58:40"
---
# Scrollable Component Common APIs

The common scrollable component APIs currently support only the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), and [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) components. They provide common attributes such as scrollbar style, edge effect, nested scrolling, friction coefficient control, and content clipping, as well as event callbacks such as scroll start, scroll stop, and reaching the boundary. You can use these APIs to uniformly manage the behavior of various scrollable components, which are applicable to scenarios such as list display, grid layout, waterfall flow arrangement, and page scrolling.

The initial APIs of this module are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.

#### Attributes

#### scrollBar11+

scrollBar(barState: BarState): T

Sets the scrollbar state.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| barState | [BarState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#barstate) | Yes | Scrollbar state. **BarState.Off** indicates that the scrollbar is not displayed; **BarState.Auto** indicates that the scrollbar is displayed as needed; **BarState.On** indicates that the scrollbar is always displayed. Default value: **BarState.Auto** for the **List**, **Grid**, and **Scroll** components, and **BarState.Off** for the **WaterFlow** component. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### scrollBarColor11+

scrollBarColor(color: Color | number | string): T

Sets the scrollbar color.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| color | [Color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#color) \| number \| string | Yes | Scrollbar color. The default color for children's smartwatches is '#ffffff', which indicates white (100% opacity). The default value for other devices is '#182431', which indicates dark blue-gray (40% opacity). The number is a color in HEX format, which supports rgb or argb, for example, 0xffffff. The string is a color in rgb or argb format, for example, '#ffffff'. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### scrollBarColor22+

scrollBarColor(color: Color | number | string | Resource): T

Sets the scrollbar color. Compared with [scrollBarColor11+](#scrollbarcolor11), this API supports the Resource type for the **color** parameter.

**Atomic service API**: This API can be used in atomic services since API version 22.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| color | [Color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#color) \| number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Scrollbar color. The default color for children's smartwatches is '#ffffff', which indicates white (100% opacity). The default value for other devices is '#182431', which indicates dark blue-gray (40% opacity). number is a color in HEX format, which supports rgb or argb, for example, 0xffffff. string is a color in rgb or argb format, for example, '#ffffff'. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### scrollBarWidth11+

scrollBarWidth(value: number | string): T

Sets the width of the scrollbar. Percentage values are not supported. After the width is set, the scrollbar width in both the normal state and the pressed state is the set value. If the scrollbar width exceeds the visible size of the scrollable component along the main axis, the scrollbar width changes to the default value of 4 vp.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number \| string | Yes | Scrollbar width. Default value: **4** Unit: vp Value range: [0, +∞). When set to a value less than 0, it is processed based on the default value; for children's smartwatches, it is restored to the default value of 5 vp. When set to 0, the scrollbar is not displayed. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### scrollBarWidth

scrollBarWidth(value: number | string | Resource): T

Sets the width of the scrollbar. Percentage values are not supported. After the width is set, the scrollbar width in both the normal state and the pressed state is the set value. If the scrollbar width exceeds the visible size of the scrollable component along the main axis, the scrollbar width changes to the default value of 4 vp. Resource type is supported.

If this API is not used, the scrollbar width is 4 vp.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Scrollbar width. Unit: vp Value range: [0, +∞). When the value is set to less than 0, it is handled as 4vp; for children's smartwatches, it is restored to 5vp. When set to 0, the scrollbar is not displayed. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### scrollBarHeight

scrollBarHeight(height: LengthMetrics | undefined): T

Sets the height of the scrollbar track.

If this API is not called, the height of the scrollbar track adapts to the height of the scrollable component by default. The default height on a wearable is 37 vp.

Ensure that the sum of the values set for **scrollBarHeight** and [scrollBarMargin](#scrollbarmargin20) does not exceed the height of the scrollable component. Otherwise, the scrollbar may fail to display properly.

**Since:** 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| height | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) \| undefined | Yes | Height of the scrollbar track. The value must be greater than or equal to 0. When set to **undefined** or a value less than 0, the height adapts to the height of the scrollable component; for children's smartwatches, it is restored to the default value of 37 vp. When set to 0, the scrollbar is not displayed. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### edgeEffect11+

edgeEffect(edgeEffect: EdgeEffect, options?: EdgeEffectOptions): T

Sets the effect used when the scroll boundary is reached.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| edgeEffect | [EdgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edgeeffect) | Yes | Effect used when the scroll boundary is reached. The spring and shadow effects are supported. Default value: **EdgeEffect.None** for the **Grid**, **Scroll**, and **WaterFlow** components and **EdgeEffect.Spring** for the **List** component |
| options | [EdgeEffectOptions](#edgeeffectoptions11) | No | Whether to enable the scroll effect when the component content size is smaller than the component itself. Since API version 18, the edge where the edge effect takes effect can be set. Setting it to **{ alwaysEnabled: true }** enables the scroll effect, and **{ alwaysEnabled: false }** disables it. Default value: For the **List**, **Grid**, and **WaterFlow** components, the default value is **{ alwaysEnabled: false }**; for the **Scroll** component, the default value is **{ alwaysEnabled: true }**. Since API version 18, the **effectEdge** field is added by default, with the value **EffectEdge.START \| EffectEdge.END**. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### nestedScroll11+

nestedScroll(value: NestedScrollOptions): T

Sets the nested scrolling mode in the forward and backward directions to implement scrolling linkage with the parent component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [NestedScrollOptions](#nestedscrolloptions10) | Yes | Nested scrolling options. Default value: **{ scrollForward: NestedScrollMode.SELF_ONLY, scrollBackward: NestedScrollMode.SELF_ONLY }** |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### enableScrollInteraction11+

enableScrollInteraction(value: boolean): T

Sets whether to support scroll gestures.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether to support finger or mouse wheel gestures. The value **true** means supported, and **false** means not supported. However, this does not affect the scrolling APIs of the controller [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) or the [backToTop](#backtotop15) attribute. Default value: **true** |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### friction11+

friction(value: number | Resource): T

Sets the friction coefficient. It takes effect when the scroll area is swiped manually, and affects only the inertial scrolling process. It indirectly affects the linkage effect between nested scrollable components during inertial scrolling (for example, the chain animation [chainAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#chainanimation) of the **List** component). It applies to scenarios where the deceleration speed of inertial scrolling needs to be adjusted. If the value is set to less than or equal to 0, the default value is used.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Friction coefficient. Default value: **0.6** for non-wearable devices and **0.9** for wearable devices. Since API version 11, the default value for non-wearable devices is **0.7**. Since API version 12, the default value for non-wearable devices is **0.75**. Value range: (0, +∞). If this parameter is set to a value less than or equal to 0, the default value is used. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### flingSpeedLimit11+

flingSpeedLimit(speedLimit: number): T

Sets the maximum initial speed for inertial animation after a fling gesture.

- Inertial animation is the effect that the scrolling content continues to scroll and gradually decelerates and stops after the finger quickly flings and leaves the screen. It is also called inertial scrolling.
- Inertial animation is triggered when the finger quickly flings and leaves the screen, or when the [fling](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#fling12) method is called.
- Inertial animation is not generated when the mouse wheel or keyboard arrow keys are used to scroll, or when the [scrollTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollto) method is used to scroll to a specified position.
- If the inertial animation is triggered by the [fling](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#fling12) method, the **flingSpeedLimit** setting does not take effect.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| speedLimit | number | Yes | Maximum initial speed for inertial animation. Default value: **9000** Unit: vp/s Value range: (0, +∞). If this parameter is set to a value less than or equal to 0, the default value is used. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### fadingEdge14+

fadingEdge(enabled: Optional<boolean>, options?: FadingEdgeOptions): T

Sets whether to enable the edge fading effect and the length of the fading edge.

fadingEdge is implemented by setting the [overlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-overlay#overlay) attribute and the [blendMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#blendmode11) attribute (with the parameter values **BlendMode.SRC_OVER** and **BlendApplyType.OFFSCREEN**). When **fadingEdge** takes effect, it overrides the **.overlay()** and **.blendMode()** attributes of the original component, and causes the APIs that require screenshots of the current component and its child components to fail to capture the correct image. The APIs that require screenshots include: [blur](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#blur), [linearGradientBlur](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#lineargradientblur12), [brightness](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#brightness), [visualEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#visualeffect), [grayscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#grayscale), [saturate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#saturate), [contrast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#contrast), [invert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#invert), [sepia](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#sepia), [hueRotate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#huerotate), [colorBlend](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#colorblend), [lightUpEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#lightupeffect12), [pixelStretchEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#pixelstretcheffect12), [blendMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#blendmode11), and [backgroundBrightness](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundbrightness12).

When **fadingEdge** takes effect, it is recommended not to set [background](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#background10)-related attributes on the component on which the **fadingEdge** attribute is set, as this will affect the fading display effect.

When fadingEdge takes effect, it is recommended not to set [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial)-related attributes on the component on which the fadingEdge attribute is set or on its child components, as this will affect the display effect of the system material and cause the material effect to be inconsistent with the expected effect.

When **fadingEdge** takes effect, the component on which the **fadingEdge** attribute is set is clipped to the boundary, and setting the [clip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping#clip12) attribute to **false** on this component does not take effect.

**Atomic service API**: This API can be used in atomic services since API version 14.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enabled | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<boolean> | Yes | Whether to enable the edge fading effect. **true** to enable, **false** otherwise. Default value: **false**. |
| options | [FadingEdgeOptions](#fadingedgeoptions14) | No | Object defining edge fading effect properties, such as the fading edge length. If the value is less than 0, undefined, or not set, the default value is used. The default length is 32 vp. If the value exceeds half the height of the container, it is adjusted to exactly half the height of the container. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### clipContent14+

clipContent(clip: ContentClipMode | RectShape): T

Sets the content clipping area for this scrollable component.

Since API version 26.0.0, child components within the content-layer clipping area can be displayed normally. In versions earlier than API version 26.0.0, when the content-layer clipping area of the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component is larger than the component itself, child components that are completely outside the component area but within the clipping area are not displayed by default. To display them, set the **show** parameter of the **cachedCount** attribute of the component to **true**. However, because the preloaded child components set by the **cachedCount** attribute are executed only in idle time slots, flickering may occur due to untimely updates in scenarios such as component size changes and data updates.

**Atomic service API**: This API can be used in atomic services since API version 14.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| clip | [ContentClipMode](#contentclipmode14) \| [RectShape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-shape#rectshape) | Yes | Clipping applies only to the content of the scroll container, that is, its child nodes, and the background is not affected. When a custom rectangular area is passed in through **RectShape**, only the width, height, and the [offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-shape#offset) relative to the upper left corner of the component are supported, and rounded corners are not supported. Default value: the default value of **Grid** and **Scroll** is **ContentClipMode.BOUNDARY**, and the default value of **List** and **WaterFlow** is **ContentClipMode.CONTENT_ONLY**. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### backToTop15+

backToTop(backToTop: boolean): T

Sets whether to enable the back-to-top feature for the scrollable component when the status bar is touched.

When a status bar touch event is received, the scrollable component on the current page can scroll to the top with an animation. This behavior does not affect scrollable components in background applications, which will not scroll to the top. This attribute is independent of the [enableScrollInteraction](#enablescrollinteraction11) setting.

**Atomic service API**: This API can be used in atomic services since API version 15.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| backToTop | boolean | Yes | Whether to enable the back-to-top feature for the scrollable component when the status bar is touched. **true** to enable, **false** otherwise. Default value: Versions earlier than API version 18: **false** API version 18 and later: **false** for horizontal scrolling and **true** for vertical scrolling |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### scrollBarMargin20+

scrollBarMargin(margin: ScrollBarMargin): T

Sets the margin of the scrollbar. The margin is calculated based on the distance by which the scrollbar avoids the rounded corner area of the scrollable component. If the scrollbar area is smaller than the minimum length of the scrollbar, the scrollbar is not displayed. If this attribute is set, the automatic margin adjustment of [autoAdjustScrollBarMargin](#autoadjustscrollbarmargin) does not take effect. Ensure that the sum of [scrollBarHeight](#scrollbarheight) and the value of this attribute does not exceed the height of the scrollable component; otherwise, the scrollbar may not be displayed properly.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| margin | [ScrollBarMargin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#scrollbarmargin20) | Yes | Start and end margins of the scrollbar. Default value for children's smartwatches: **{start: LengthMetrics.vp(42), end: LengthMetrics.vp(0)}** Default value for other devices: **{start: LengthMetrics.vp(0), end: LengthMetrics.vp(0)}** |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### autoAdjustScrollBarMargin

autoAdjustScrollBarMargin(enable: boolean | undefined): T

Sets whether to automatically adjust the margin of the scrollbar. By default, the margin is not automatically adjusted.

When the automatic margin adjustment feature is enabled, the scrolling direction of the scrollbar avoids the [padding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#padding), [safeAreaPadding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#safeareapadding14) and [contentStartOffset](#contentstartoffset22)/[contentEndOffset](#contentendoffset22) areas of the component. If the [scrollBarMargin](#scrollbarmargin20) attribute is set, this feature does not take effect. If the sum of the horizontal [padding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#padding), [safeAreaPadding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#safeareapadding14), [contentStartOffset](#contentstartoffset22) and [contentEndOffset](#contentendoffset22) values is greater than the width of the component, or the sum of the vertical values is greater than the height of the component, the scrollbar is not displayed.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enable | boolean \| undefined | Yes | Whether to automatically adjust the margin. **true**: yes. **false**: no. **undefined**: no. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### digitalCrownSensitivity18+

digitalCrownSensitivity(sensitivity: Optional<CrownSensitivity>): T

Sets the sensitivity of the digital crown's response to events.

A component must have focus to receive [crown events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-crown). Focus control can be managed using [focusable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focusable), [defaultFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#defaultfocus9), and [focusOnTouch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focusontouch9).

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sensitivity | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[CrownSensitivity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#crownsensitivity18)> | Yes | Crown response sensitivity. **CrownSensitivity.LOW** indicates low sensitivity, with a slower scrolling response; **CrownSensitivity.MEDIUM** indicates medium sensitivity, with a moderate scrolling response; **CrownSensitivity.HIGH** indicates high sensitivity, with a faster scrolling response. Default value: **CrownSensitivity.MEDIUM**, with a moderate response speed. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### contentStartOffset22+

contentStartOffset(offset: number | Resource): T

Sets the offset from the start of the content area. When the component scrolls to the start position, the content area maintains a specified distance from the component's display boundary.

If the combined value of contentStartOffset and contentEndOffset exceeds the scrollable content area length, both offsets are reset to 0.

**Atomic service API**: This API can be used in atomic services since API version 22.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| offset | number \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Start offset of the content area. Default value: **0** Unit: vp Value range: [0, +∞) When an exception value such as a negative number or a non-numeric Resource is set, the default value is used. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### contentEndOffset22+

contentEndOffset(offset: number | Resource): T

Sets the offset from the end of the content area. When the component scrolls to the end position, the content area maintains a specified distance from the component's display boundary.

If the combined value of contentStartOffset and contentEndOffset exceeds the scrollable content area length, both offsets are reset to 0.

**Atomic service API**: This API can be used in atomic services since API version 22.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| offset | number \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Offset from the end of the content area. Default value: **0** Unit: vp Value range: [0, +∞) When an exception value such as a negative number or a non-numeric Resource is set, the default value is used. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### enableScrollWithMouse

enableScrollWithMouse(enabled: boolean | undefined): T

Sets whether to support scrolling by dragging with the left mouse button pressed. If this API is not called, scrolling by dragging with the left mouse button pressed is not supported by default.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enabled | boolean \| undefined | Yes | Whether to support drag scrolling when the left mouse button is pressed. **true**: supports drag scrolling when the left mouse button is pressed. **false**: does not support drag scrolling when the left mouse button is pressed. **undefined**: when set to **undefined** for the first time, the default value **false** is used. When set to **undefined** again, the previously set effect remains unchanged. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### Events

#### onReachStart11+

onReachStart(event: () => void): T

Triggered when the scrollable component reaches the start position.

This event is triggered once when the component is initialized and once when the component scrolls to the start position. If the edge effect is set to a spring effect, this event is triggered once when the swipe passes the start position, and triggered again when the swipe rebounds back to the start position.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | () => void | Yes | Callback invoked when the scrollable component reaches the start position. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onReachEnd11+

onReachEnd(event: () => void): T

Triggered when the scrollable component reaches the end position.

Triggered once when the scrollable component is initialized and is already at the end position. When the edge effect is a spring effect, this event is triggered once when the component is swiped past the end position, and once again when it bounces back to the end position.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | () => void | Yes | Callback invoked when the scrollable component reaches the end position. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onScrollStart11+

onScrollStart(event: () => void): T

Triggered when the scrollable component starts scrolling initiated by the user's finger dragging the component or its scrollbar. This event is also triggered when the animation contained in the scrolling triggered by [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) starts.

Trigger conditions:

1. The scrollable component starts scrolling, supporting various input settings including keyboard and mouse operations.
2. Scrolling is initiated through scroller controller API calls with transition animation effects.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | () => void | Yes | Callback invoked when scrolling starts. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onScrollStop11+

onScrollStop(event: () => void): T

Triggered when the scrollable component stops scrolling after the user's finger leaves the screen. This event is also triggered when the animation contained in the scrolling triggered by [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) stops.

Trigger conditions:

1. The scrollable component stops scrolling, supporting various input settings including keyboard and mouse operations.
2. The animation stops after scroller controller API calls with transition effects.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | () => void | Yes | Callback invoked when scrolling stops. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onWillScroll12+

onWillScroll(handler: Optional<OnWillScrollCallback>): T

Triggered before the scrollable component scrolls. Comparison with [onDidScroll](#ondidscroll12): **onWillScroll** is triggered before scrolling occurs and can specify the offset to be scrolled through its return value, making it suitable for scenarios where scrolling needs to be intercepted or customized; **onDidScroll** is triggered when scrolling occurs and returns the actual scroll offset and scrolling state of the current frame, making it suitable for scenarios where only the scrolling process needs to be monitored. The two can be used together.

Called to return the offset to be scrolled in the current frame, the current scroll state, and the source of the scroll operation. The offset returned in the callback is the calculated offset to be scrolled, not the final actual scroll offset. You can specify the offset to be scrolled by the scrollable component through the return value of this callback. The parameter type of the [onWillScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#onwillscroll12) API of the [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) component is [ScrollOnWillScrollCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrollonwillscrollcallback12).

- This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 14.
- When [ScrollEdge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrolledge) and [ScrollToIndex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scrolltoindex) without animation are called, **onWillScroll** is not triggered.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[OnWillScrollCallback](#onwillscrollcallback12)> | Yes | Callback triggered when the scrollable component is about to scroll. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onDidScroll12+

onDidScroll(handler: OnScrollCallback): T

Triggered when the scrollable component scrolls. The return value is the offset amount by which the list has scrolled and the current scroll state.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 14.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [OnScrollCallback](#onscrollcallback12) | Yes | Callback triggered when the scrollable component scrolls. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onScroll(deprecated)

onScroll(event: (scrollOffset: number, scrollState: ScrollState) => void): T

Triggered when the scrollable component scrolls.

This API is supported since API version 11 and deprecated since API version 12. The **onScroll** event of the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), and [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) components is triggered after layout. You are advised to use [onDidScroll](#ondidscroll12) instead. The **onScroll** event of the [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) component is triggered before layout. You are advised to use [onWillScroll](#onwillscroll12) instead.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | (scrollOffset: number, scrollState: [ScrollState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#scrollstate)) => void | Yes | Callback triggered when the scrollable component scrolls. **scrollOffset**: offset relative to the previous frame. The offset is positive when the scrollable component is scrolled up and negative when it is scrolled down. Unit: vp **scrollState**: current scroll state. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onWillStartDragging21+

onWillStartDragging(handler: VoidCallback): T

Triggered when the scrollable component starts to be dragged.

**Widget capability**: This API can be used in ArkTS widgets since API version 21.

**Atomic service API**: This API can be used in atomic services since API version 21.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | Yes | Callback invoked when the scrollable component starts to be dragged. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onWillStopDragging20+

onWillStopDragging(handler: OnWillStopDraggingCallback): T

Triggered when the scrollable component is released. It is not triggered for scrolling via mouse wheel.

**Widget capability**: This API can be used in ArkTS widgets since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [OnWillStopDraggingCallback](#onwillstopdraggingcallback20) | Yes | Callback invoked when the scrollable component is released. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onDidStopDragging21+

onDidStopDragging(handler: OnDidStopDraggingCallback): T

Called when the scrollable component stops being dragged.

**Widget capability**: This API can be used in ArkTS widgets since API version 21.

**Atomic service API**: This API can be used in atomic services since API version 21.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [OnDidStopDraggingCallback](#ondidstopdraggingcallback21) | Yes | Callback invoked when the scrollable component stops being dragged. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onWillStartFling21+

onWillStartFling(handler: VoidCallback): T

Triggered when the scrollable component is about to initiate an inertial animation.

- If the inertial animation is triggered by the [fling](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#fling12) method, **onWillStartFling** is not triggered.
- For details about the triggering scenarios of the inertial animation, see the description of [flingSpeedLimit](#flingspeedlimit11).

**Widget capability**: This API can be used in ArkTS widgets since API version 21.

**Atomic service API**: This API can be used in atomic services since API version 21.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | Yes | Callback invoked when the scrollable component is about to initiate an inertial animation. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### onDidStopFling21+

onDidStopFling(handler: VoidCallback): T

Triggered when the inertial animation of the scrollable component ends. It is not triggered if the animation is interrupted by a new swipe gesture.

**Widget capability**: This API can be used in ArkTS widgets since API version 21.

**Atomic service API**: This API can be used in atomic services since API version 21.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | [VoidCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#voidcallback12) | Yes | Callback invoked when the inertial animation of the scrollable component ends. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current scrollable component. |

#### ItemDragInfo

Provides information about the drag point.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | X-coordinate of the dragged item, in vp. |
| y | number | No | No | Y-coordinate of the dragged item, in vp. |

#### NestedScrollOptions10+

Implements an object used to configure the [nestedScroll](#nestedscroll11) attribute.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scrollForward | [NestedScrollMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#nestedscrollmode10) | No | No | Nested scrolling options when the scrollable component scrolls toward the end. **NestedScrollMode.SELF_ONLY** means the component scrolls by itself only and does not scroll with the parent component; **NestedScrollMode.SELF_FIRST** means the component scrolls first, and the parent component scrolls after the component reaches the edge; **NestedScrollMode.PARENT_FIRST** means the parent component scrolls first, and the component scrolls after the parent component reaches the edge. |
| scrollBackward | [NestedScrollMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#nestedscrollmode10) | No | No | Nested scrolling options when the scrollable component scrolls toward the start. **NestedScrollMode.SELF_ONLY** means the component scrolls by itself only and does not scroll with the parent component; **NestedScrollMode.SELF_FIRST** means the component scrolls first, and the parent component scrolls after the component reaches the edge; **NestedScrollMode.PARENT_FIRST** means the parent component scrolls first, and the component scrolls after the parent component reaches the edge. |

#### EdgeEffectOptions11+

Implements an object used to configure the [edgeEffect](#edgeeffect11) attribute.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| alwaysEnabled | boolean | No | No | Whether to enable the scroll effect when the component content is smaller than the component itself. **true** to enable, **false** otherwise. The default value is **false** for the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), and [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) components, and **true** for the [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) component. **Atomic service API**: This API can be used in atomic services since API version 12. |
| effectEdge18+ | number | No | Yes | Edge where the edge effect is applied. With **[EffectEdge](#effectedge18).START**, the edge effect is applied to the start edge only. With **[EffectEdge](#effectedge18).END**, the edge effect is applied to the end edge only. The default value is [EffectEdge](#effectedge18).START \| [EffectEdge](#effectedge18).END, which means that the edge effect is applied to both the start and end edges. If an invalid value is set, the edge effect is applied to both the start and end edges. To disable the effect on both edges, set **edgeEffect** to **EdgeEffect.None**. **Atomic service API**: This API can be used in atomic services since API version 18. |

#### FadingEdgeOptions14+

Implements an object used to configure the [fadingEdge](#fadingedge14) attribute.

**Atomic service API**: This API can be used in atomic services since API version 14.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| fadingEdgeLength | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Fading edge length. The default value is 32 vp. If the value is less than 0, **undefined**, or not set, the default value is used. If the set length exceeds half of the container height, the fading edge length is half of the container height. |

#### EditModeOptions23+

Sets attributes of the **List** or **Grid** component in edit mode.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| enableGatherSelectedItemsAnimation | boolean | No | Yes | Whether to enable the multi-selection gather animation. If this parameter is set to **true**, the gather animation is enabled. If this parameter is set to **false**, the gather animation is disabled. The multi-selection gather animation is displayed only when [bindContextMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindcontextmenu8) is set on **GridItem** or **ListItem**, **responseType** is set to [ResponseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8).LongPress, and [preview](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#contextmenuoptions10) is set to **MenuPreviewMode.IMAGE** or **CustomBuilder**. If [drag events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop) are set on **GridItem** or **ListItem**, whether to enable the gather animation is subject to the [dragPreviewOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-drag-drop#dragpreviewoptions11) setting. Default value: **false**. **Atomic service API**: This API can be used in atomic services since API version 23. |
| onGetPreviewBadge | [OnGetPreviewBadgeCallback](#ongetpreviewbadgecallback23) | No | Yes | Callback triggered to obtain the number of selected items when the animation for gathering selected items upon long press is about to start. If this parameter is omitted, the number of selected items within the display range of the **Grid** or **List** component is used as the badge for the menu preview image shown after the animation for gathering selected items upon long press. **Atomic service API**: This API can be used in atomic services since API version 23. |
| useDefaultMultiSelectStyle | boolean | No | Yes | Whether to use the default multi-selection style. The value **true** indicates that the check box is displayed after the **GridItem** or **ListItem** enters the multi-selection state. The value **false** indicates that no default style is available after the GridItem or ListItem enters the multi-selection state. Default value: **true** **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| enableTwoFingerMultiSelect | boolean | No | Yes | Whether to enable two-finger swipe multi-select. The value **true** indicates that a two-finger swipe can enter edit mode and perform multi-select. This takes effect only when **List**/**Grid** uses [enableEditMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#enableeditmode) two-way binding or sets the [onEditModeChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#oneditmodechange) event callback. The value **false** indicates that a two-finger swipe cannot perform multi-select. Default value: **true** **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. |

#### EffectEdge18+

Enumerates the edges where the edge effect is applied.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| START | 1 | Start edge. |
| END | 2 | End edge. |

#### ContentClipMode14+

Enumerates the content clipping modes for the scrollable container.

**Atomic service API**: This API can be used in atomic services since API version 14.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

The figure below illustrates the clipping areas corresponding to each enumeration value after the component has been configured with margin and padding attributes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/yXsfpTSHTRy5KIhTN2t7kQ/en-us_image_0000002800111118.png?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=5653EE1926128913EAB58E9DD6D50AAEDBB127632407BEF71BEC26D4A5E3234A)

| Name | Value | Description |
| --- | --- | --- |
| CONTENT_ONLY | 0 | Clip to the content area, corresponding to the green area in the figure. |
| BOUNDARY | 1 | Clip to the component area, corresponding to the entire blue area in the figure. |
| SAFE_AREA | 2 | Clip to the safe area configured for the component, corresponding to the entire yellow area in the figure. |

#### OnWillScrollCallback12+

type OnWillScrollCallback = (scrollOffset: number, scrollState: ScrollState, scrollSource: ScrollSource) => void | ScrollResult

Triggered when the scrollable component is about to scroll.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scrollOffset | number | Yes | Offset relative to the previous frame. The offset is positive when the scrollable component is scrolled up and negative when it is scrolled down. Unit: vp |
| scrollState | [ScrollState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#scrollstate) | Yes | Current scroll state. |
| scrollSource | [ScrollSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#scrollsource12) | Yes | Source of the current scrolling operation. |

**Return value**

| Type | Description |
| --- | --- |
| void \| [ScrollResult](#scrollresult12) | Returns a **ScrollResult** object if the scrollable component scrolls by the developer-specified offset relative to the previous frame; returns no **ScrollResult** object if the component scrolls by the offset specified by **scrollOffset** in the callback. Value range: (-∞, +∞) |

#### OnScrollCallback12+

type OnScrollCallback = (scrollOffset: number, scrollState: ScrollState) => void

Triggered when the scrollable component scrolls.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scrollOffset | number | Yes | Offset relative to the previous frame. The offset is positive when the scrollable component is scrolled up and negative when it is scrolled down. Unit: vp |
| scrollState | [ScrollState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#scrollstate) | Yes | Current scroll state. |

#### OnItemDragStartCallback23+

type OnItemDragStartCallback = (event: ItemDragInfo, itemIndex: number) => CustomBuilder

Called when a list or grid element starts to be dragged.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [ItemDragInfo](#itemdraginfo) | Yes | Information about the drag point. |
| itemIndex | number | Yes | Index of the dragged element. |

**Return value**

| Type | Description |
| --- | --- |
| [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Returns a **CustomBuilder** object for constructing the drag preview of the dragged element. If **void** is returned, the drag operation cannot be performed. |

#### OnGetPreviewBadgeCallback23+

type OnGetPreviewBadgeCallback = () => boolean | number

Called to obtain the number of selected items when the animation for gathering selected items upon long press is about to start.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| boolean \| number | Whether to display a badge showing the count of selected items on the menu preview image after the animation for gathering selected items upon long press is played, or the specific number to display. **true**: The number of selected items in a **Grid** or **List** component will be displayed as the badge. **false**: The badge is not displayed. If a number is returned, it will be displayed as the badge by default. Value range: [0, 231-1]. If the value is out of the range, it is treated as **true**. If a floating-point number is returned, it is rounded down. |

#### ScrollResult12+

Implements a return value object of the [OnWillScrollCallback](#onwillscrollcallback12) callback.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| offsetRemain | number | No | No | Amount by which the component is about to be scrolled, in vp. |

#### ChildrenMainSize12+

Provides the size information of the child components of the **List** or **ListItemGroup** component along the main axis. This object only supports one-to-one binding to the **List** or **ListItemGroup** component.

- The main axis size information must match the actual main axis size of the child components. When child components' main axis sizes change or components are added or removed, the ChildrenMainSize object methods must be invoked to notify the List or ListItemGroup component.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### constructor12+

constructor(childDefaultSize: number)

A constructor used to create a **ChildrenMainSize** object.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| childDefaultSize | number | Yes | Default size of the child component along the main axis. Unit: vp **NOTE** The value must be a finite non-negative number; otherwise, an exception will be thrown. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameters types; 3. Parameter verification failed. |

#### childDefaultSize12+

set childDefaultSize(value: number)

Sets the default size of the child component along the main axis.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Default size of the child component along the main axis. Unit: vp **NOTE** The value must be a finite non-negative number; otherwise, an exception will be thrown. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameters types; 3. Parameter verification failed. |

get childDefaultSize(): number

Obtains the default size of the child component along the main axis.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| number | Default size of the child component along the main axis. Unit: vp Value range: [0, +∞) |

#### splice12+

splice(start: number, deleteCount?: number, childrenSize?: Array<number>): void

Performs batch operations to add, delete, or modify the size information of child components along the main axis.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| start | number | Yes | Index starting from 0, which indicates the position at which to begin modifying the size information of child components along the main axis. **NOTE** 1. The value must be a finite non-negative number; otherwise, an exception will be thrown. 2. Non-integer values are truncated to the nearest integer. 3. Values exceeding the maximum index do not take effect. Value range: [0, +∞) |
| deleteCount | number | No | Number of size information entries to be deleted starting from the **start** position. **NOTE** 1. The value must be a finite non-negative number; otherwise, it will be treated as **0**. 2. Non-integer values are truncated to the nearest integer. 3. The result of (start + deleteCount - 1) can exceed the maximum index, which will delete all size information of child components starting from the **start** position. Default value: **+∞** Value range: [0, +∞) |
| childrenSize | Array<number > | No | Size information of all child components to be inserted, starting from the **start** position. Unit for each value in the array: vp **NOTE** 1. If the values in the array are finite non-negative number, they are considered specified sizes and will not change with the default size. 2. If the values in the array are not finite non-negative number, they will be treated as the default size and will change with the default size. The default value is an empty array. Value range: [0, +∞) |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameters types; 3. Parameter verification failed. |

- If only the start parameter is used, the size information of the child components starting from the index value start is deleted.
- If only the start and deleteCount parameters are used, the size information of deleteCount child components starting from the index value start is deleted. This is generally used when deleting child components.
- If all three parameters are used, the size information of deleteCount child components starting from the index value start is deleted, and then all the size information in childrenSize is inserted at the start position. This is generally used when adding child components or batch updating the size of child components in the main axis direction. If only child components are added, deleteCount should be 0, and the number of elements in childrenSize should be equal to the number of added child components. If only the size of child components in the main axis direction is batch updated, the number of elements in childrenSize should be equal to deleteCount.
- To notify that the size of a child component is the default size, the corresponding value in childrenSize should not be a finite non-negative value, but should be a value that can be processed as the default size, such as NaN or any negative value.

#### update12+

update(index: number, childSize: number): void

Updates the main axis size information of the child component corresponding to the specified index.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index starting from 0, which indicates the position at which to begin modifying the size information of child components along the main axis. **NOTE** 1. The value must be a finite non-negative number; otherwise, an exception will be thrown. 2. Non-integer values are truncated to the nearest integer. 3. Values exceeding the maximum index do not take effect. Value range: [0, +∞) |
| childSize | number | Yes | Size to be updated to. Unit: vp **NOTE** 1. If the value is a finite non-negative number, it is considered a specified size and will not change with the default size. 2. If the value is not a finite non-negative number, it will be processed as the default size and will change with the default size. Value range: [0, +∞) |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameters types; 3. Parameter verification failed. |

#### UIScrollableCommonEvent19+

Configures scroll event callbacks.

#### setOnReachStart19+

setOnReachStart(callback: Callback<void> | undefined): void

Sets the callback for the [onReachStart](#onreachstart11) event.

If the input parameter is **undefined**, the event callback is reset.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> \| undefined | Yes | Callback for the **onReachStart** event. |

#### setOnReachEnd19+

setOnReachEnd(callback: Callback<void> | undefined): void

Sets the callback for the [onReachEnd](#onreachend11) event.

If the input parameter is **undefined**, the event callback is reset.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> \| undefined | Yes | Callback for the **onReachEnd** event. |

#### setOnScrollStart19+

setOnScrollStart(callback: Callback<void> | undefined): void

Sets the callback for the [onScrollStart](#onscrollstart11) event.

If the input parameter is **undefined**, the event callback is reset.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> \| undefined | Yes | Callback for the **onScrollStart** event. |

#### setOnScrollStop19+

setOnScrollStop(callback: Callback<void> | undefined): void

Sets the callback for the [onScrollStop](#onscrollstop11) event.

If the input parameter is **undefined**, the event callback is reset.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> \| undefined | Yes | Callback for the **onScrollStop** event. |

#### setOnScrollFrameBegin19+

setOnScrollFrameBegin(callback: OnScrollFrameBeginCallback | undefined): void

Sets the callback for the [onScrollFrameBegin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#onscrollframebegin9) event.

If the input parameter is **undefined**, the event callback is reset.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [OnScrollFrameBeginCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#onscrollframebegincallback18) \| undefined | Yes | Callback for the **onScrollFrameBegin** event. |

#### OnWillStopDraggingCallback20+

type OnWillStopDraggingCallback = (velocity: number) => void

Defines the callback invoked when the scrollable component is released.

**Widget capability**: This API can be used in ArkTS widgets since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| velocity | number | Yes | Scroll velocity. Positive for scrolling upward, negative for scrolling downward. Unit: vp/s. |

#### OnDidStopDraggingCallback21+

type OnDidStopDraggingCallback = (willFling: boolean) => void

Defines the callback invoked when the scrollable component stops being dragged.

**Widget capability**: This API can be used in ArkTS widgets since API version 21.

**Atomic service API**: This API can be used in atomic services since API version 21.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| willFling | boolean | Yes | Whether an inertial animation will follow. **true**: An inertial animation will follow. **false**: No inertial animation will follow. |

#### OnVisibleIndexesChangeCallback

type OnVisibleIndexesChangeCallback = (start: number, end: number) => void

Defines the callback type invoked when the indexes of the child components displayed by the lazy loading layout containers [LazyColumnLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazycolumnlayout), [LazyVGridLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazyvgridlayout), and [LazyVWaterFlowLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazyvwaterflowlayout) change.

- When the lazy loading layout container has no child components, both start and end return -1.
- When the lazy loading layout container has no child components in the visible area, both start and end return -1.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| start | number | Yes | Index of the start position of the visible area. Value range: [0, total number of child nodes - 1]. The value **-1** is returned when there is no child node or all child nodes are outside the visible area. |
| end | number | Yes | Index of the end position of the visible area. Value range: [0, total number of child nodes - 1]. The value **-1** is returned when there is no child node or all child nodes are outside the visible area. |

#### Examples

#### Example 1: Implementing Gesture-based Scrolling

This example sets the [enableScrollInteraction](#enablescrollinteraction11) attribute to scroll a vertical list with gestures and call back the index when the currently displayed interface changes.

For details about ListDataSource and the complete code, see [Example 1: Adding a Scroll Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#example-1-adding-a-scroll-event).

```
// xxx.ets
import { ListDataSource } from './ListDataSource';

@Entry
@Component
struct ListExample {
  private arr: ListDataSource = new ListDataSource([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);

  build() {
    Column() {
      List({ space: 20, initialIndex: 0 }) {
        LazyForEach(this.arr, (item: number) => {
          ListItem() {
            Text('' + item)
              .width('100%')
              .height(100)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor(0xFFFFFF)
          }
        }, (item: number) => item.toString())
      }
      .enableScrollInteraction(true)
      .listDirection(Axis.Vertical) // Arrangement direction
      .scrollBar(BarState.Off)
      .friction(0.6)
      .divider({
        strokeWidth: 2,
        color: 0xFFFFFF,
        startMargin: 20,
        endMargin: 20
      }) // Divider between rows
      .edgeEffect(EdgeEffect.Spring) // Set the edge scrolling effect to Spring.
      .onScrollIndex((firstIndex: number, lastIndex: number, centerIndex: number) => {
        console.info('first' + firstIndex);
        console.info('last' + lastIndex);
        console.info('center' + centerIndex);
      })
      .onScrollVisibleContentChange((start: VisibleListContentInfo, end: VisibleListContentInfo) => {
        console.info(' start index: ' + start.index +
          ' start item group area: ' + start.itemGroupArea +
          ' start index in group: ' + start.itemIndexInGroup);
        console.info(' end index: ' + end.index +
          ' end item group area: ' + end.itemGroupArea +
          ' end index in group: ' + end.itemIndexInGroup);
      })
      .onDidScroll((scrollOffset: number, scrollState: ScrollState) => {
        console.info(`onDidScroll scrollState = ` + scrollState + `, scrollOffset = ` + scrollOffset);
      })
      .width('90%')
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
    .padding({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/2GZ7CNZ8SPWYMJlpB1eCjg/en-us_image_0000002828550949.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EB5D531DD2270BCB6A6D7FDDD7381AB09AA4905B67506CCF3FD5F826156F134)

#### Example 2: Setting Edge Fading

This example sets the [fadingEdge](#fadingedge14) attribute to enable the edge fading effect for the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component and set the edge fading length.

For details about ListDataSource and the complete code, see [Example 1: Adding a Scroll Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#example-1-adding-a-scroll-event).

```
// xxx.ets
import { LengthMetrics } from '@kit.ArkUI';
import { ListDataSource } from './ListDataSource';

@Entry
@Component
struct ListExample {
  private arr: ListDataSource = new ListDataSource([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]);
  scrollerForList: Scroller = new Scroller();

  build() {
    Column() {

      List({ space: 20, initialIndex: 0, scroller: this.scrollerForList }) {
        LazyForEach(this.arr, (item: number) => {
          ListItem() {
            Text('' + item)
              .width('100%')
              .height(100)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor(0xFFFFFF)
          }
        }, (item: number) => item.toString())
      }
      .fadingEdge(true, { fadingEdgeLength: LengthMetrics.vp(80) })
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
    .padding({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/3PawKHv3SyiymmcToMAtpg/en-us_image_0000002800271000.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BE31DDFFEE881815C492879B68E4174085324E3093EC31C268207FC4BDE38BD)

#### Example 3: Setting the Clipping Region

This example sets the [clipContent](#clipcontent14) attribute to change the clipping area of the component's content layer.

```
// xxx.ets
import { LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct ScrollExample {
  scroller: Scroller = new Scroller();
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
  @State clipContent: ContentClipMode | RectShape | undefined = undefined;

  build() {
    Column() {
      Scroll(this.scroller) {
        Column() {
          ForEach(this.arr, (item: number) => {
            Text(item.toString())
              .width(300)
              .height(80)
              .fontSize(20)
              .textAlign(TextAlign.Center)
              .backgroundColor(Color.Grey)
          }, (item: number) => item.toString())
        }
      }
      .backgroundColor(Color.Blue)
      .clipContent(this.clipContent)
      .scrollBar(BarState.Off)
      .friction(0.6)
      .width(300)
      .height('50%')
      .padding(10)
      .safeAreaPadding(LengthMetrics.vp(10))
      .initialOffset({ yOffset: 80 })
      .margin({ top: 20 })

      Button('clipContent SAFE_AREA')
        .onClick(() => {
          this.clipContent = ContentClipMode.SAFE_AREA;
        }).margin({ top: 30 })

      Button('clipContent BOUNDARY')
        .onClick(() => {
          this.clipContent = ContentClipMode.BOUNDARY;
        }).margin({ top: 35 })

      Button('clipContent CONTENT_ONLY')
        .onClick(() => {
          this.clipContent = ContentClipMode.CONTENT_ONLY;
        }).margin({ top: 40 })
    }.width('100%').height('100%').backgroundColor(0xDCDCDC)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/xe9fPc-9Qo2KaFO_9N13JA/en-us_image_0000002828551009.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E0D37CA6D4256B2FE58E5F897BDD6A7BF4933FDF23DAB83E7EA4D6CEE211E9A)

#### Example 4: Setting the Scrollbar Margin

This example demonstrates how to use the [scrollBarMargin](#scrollbarmargin20) attribute to adjust the scrollbar margins of a scrollable component, available since API version 20.

For details about ListDataSource and the complete code, see [Example 1: Adding a Scroll Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#example-1-adding-a-scroll-event).

```
// xxx.ets
import { ListDataSource } from './ListDataSource';
import { LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct ListExample {
  arr: ListDataSource = new ListDataSource([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);
  @State scrollBarMargin: ScrollBarMargin = { start: LengthMetrics.vp(0), end: LengthMetrics.vp(0) };

  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      Column() {
        List({ space: 20, initialIndex: 0 }) {
          LazyForEach(this.arr, (item: number) => {
            ListItem() {
              Flex({ direction: FlexDirection.Row, alignItems: ItemAlign.Center }) {
                Text('' + item)
                  .width('100%')
                  .height(80)
                  .fontSize(20)
                  .textAlign(TextAlign.Center)
                  .borderRadius(10)
                  .backgroundColor(Color.White)
                  .flexShrink(1)
              }
            }
          }, (item: number) => item.toString())
        }.width('90%')
        .friction(0.6)
        .scrollBar(BarState.On)
        .scrollBarMargin(this.scrollBarMargin)
      }.width('100%')

      Button('scrollBarMargin')
        .onClick(() => {
          this.scrollBarMargin = { start: LengthMetrics.vp(45), end: LengthMetrics.vp(70) };
        }).margin({ top: 5, left: 20 })

      Button('scrollBarMargin2')
        .onClick(() => {
          this.scrollBarMargin = { start: LengthMetrics.vp(15), end: LengthMetrics.vp(100) };
        }).margin({ top: 200, left: 20 })
    }.width('100%').height('100%').backgroundColor(0xDCDCDC).padding({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/rjTxCVM1SmaK5g66SMr33Q/en-us_image_0000002828670941.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBFEF448FD196B41E4740B214FF3E4B3C22E53A74562901F973D3ED8B23D6621)
