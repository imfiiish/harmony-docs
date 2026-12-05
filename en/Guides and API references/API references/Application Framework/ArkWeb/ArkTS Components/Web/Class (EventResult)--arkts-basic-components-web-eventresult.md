---
title: "Class (EventResult)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-eventresult
fileName: arkts-basic-components-web-eventresult
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS Components > Web"
updated: "2026-12-02 11:57:49"
---
# Class (EventResult)

EventResult is a class in ArkWeb Kit used to notify the **Web** component of the same-layer event consumption result. In same-layer embedding scenarios, the app and the **Web** component are both exposed in the event response chain. EventResult allows the app to declare to the **Web** component whether it has consumed a touch or mouse event, thereby determining whether the **Web** component continues to process the event. When the app sets the consumption result to **true**, it indicates that the app has consumed the event and the **Web** component will no longer consume it. When set to **false**, it indicates that the app does not consume the event, and the event will be consumed by the **Web** component. EventResult is used to set the consumption result of touch events ([TouchType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#touchtype)) and mouse events ([MouseAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#mouseaction8), limited to left, middle, and right buttons), with the mouse button type defined by [MouseButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#mousebutton8). It is applicable to event coordination scenarios where the app and the **Web** component interact at the same layer.

For details about the sample code of the touch event, see [onNativeEmbedGestureEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onnativeembedgestureevent11).

For details about the sample code of the mouse event, see [onNativeEmbedMouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onnativeembedmouseevent20).

- This component is supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- This class is supported since API version 12.
- The sample effect is subject to the actual device.

#### constructor12+

constructor()

Constructs a **EventResult** object.

**System capability**: SystemCapability.Web.Webview.Core

#### setGestureEventResult12+

setGestureEventResult(result: boolean): void

Sets the gesture event consumption result.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| result | boolean | Yes | Whether to consume the gesture event. The value **true** means to consume the gesture event, and **false** means the opposite. If **null** or **undefined** is passed in, the value is **true**. |

**Example**

For details about the sample code of the touch event, see [onNativeEmbedGestureEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onnativeembedgestureevent11).

#### setGestureEventResult14+

setGestureEventResult(result: boolean, stopPropagation: boolean): void

Sets the gesture event consumption result and bubbling control.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| result | boolean | Yes | Whether to consume the gesture event. The value **true** means to consume the gesture event, and **false** means the opposite. If **null** or **undefined** is passed in, the value is **true**. |
| stopPropagation | boolean | Yes | Whether to stop propagation. This parameter is valid only when **result** is set to **true**. The value **true** means to stop propagation, and **false** means the opposite. If **null** or **undefined** is passed in, the value is **true**. |

**Example**

For details about the sample code of the touch event, see [onNativeEmbedGestureEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onnativeembedgestureevent11).

#### setMouseEventResult20+

setMouseEventResult(result: boolean, stopPropagation?: boolean): void

Sets the mouse event consumption result and bubbling control.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| result | boolean | Yes | Whether to consume the mouse event. true indicates consumption of the mouse event, and false indicates no consumption of the mouse event. The value is true when null or undefined is passed in. |
| stopPropagation | boolean | No | Whether to stop bubbling. This parameter takes effect only when result is true. true indicates that bubbling is stopped, and false indicates that bubbling is not stopped. The value is true when null or undefined is passed in. Default value: true. |

**Example**

For details about the sample code of the mouse event, see [onNativeEmbedMouseEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onnativeembedmouseevent20).
