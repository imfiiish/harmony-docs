---
title: "Types"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-t
fileName: arkts-apis-uicontext-t
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 12:00:26"
---
# Types

This file describes the types related to ArkUI UIContext, including types for custom component building, UIObserver event listener callbacks, node identifier, pointer style, and context.

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### CustomBuilderWithId18+

type CustomBuilderWithId = (id: number) => void

Defines a type that can be used for component attributes and method parameters to customize the UI description and generate custom components with a specific component ID.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | number | Yes | Component ID. |

#### ClickEventListenerCallback

type ClickEventListenerCallback = (event: ClickEvent, node?: FrameNode) => void

Defines the callback type for listening for click events in **UIObserver**.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [ClickEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#clickevent) | Yes | Information about the click event that triggers the callback. |
| node | [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) | No | Component bound to the click event. If this parameter is not passed, **undefined** is used by default. |

#### PanListenerCallback19+

type PanListenerCallback = (event: GestureEvent, current: GestureRecognizer, node?: FrameNode) => void

Pan gesture event listener callback type. It can be used in scenarios where you need to listen for pan gesture interactions such as dragging and translating components.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [GestureEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gestureevent) | Yes | Information about the gesture event that triggers the callback. |
| current | [GestureRecognizer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gesturerecognizer12) | Yes | Information about the gesture recognizer that detects the event. |
| node | [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) | No | Component bound to the gesture event. If this parameter is not passed, **undefined** is used by default. |

#### GestureEventListenerCallback

type GestureEventListenerCallback = (event: GestureEvent, node?: FrameNode) => void

Defines the callback type for gesture event listeners in **UIObserver**.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [GestureEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gestureevent) | Yes | Information about the gesture event that triggers the callback. |
| node | [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) | No | Component bound to the gesture event. |

#### NodeIdentity20+

type NodeIdentity = string | number

Defines the component ID.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| string | Component ID, which is set using the universal attribute [id](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#id). |
| number | System-assigned unique node ID, obtainable via [getUniqueId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getuniqueid12). |

#### NodeRenderStateChangeCallback20+

type NodeRenderStateChangeCallback = (state: NodeRenderState, node?: FrameNode) => void

Defines the callback type for listening for the rendering state of a specific node in **UIObserver**.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| state | [NodeRenderState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-e#noderenderstate20) | Yes | Current rendering state of the node, which indicates whether the monitored node is in the renderable state. |
| node | [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) | No | Component that triggers the rendering state change listener. When you need to obtain the component node information for which the rendering state has changed, you can retrieve it via this parameter. If the component has been released, null is returned. If this parameter is not passed, **undefined** is used by default. |

#### GestureListenerCallback20+

type GestureListenerCallback = (info: GestureTriggerInfo) => void

Defines the callback type for listening for specific gesture trigger information in **UIObserver**.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| info | [GestureTriggerInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-i#gesturetriggerinfo20) | Yes | Details of the gesture triggered by the interaction. |

#### PointerStyle

type PointerStyle = pointer.PointerStyle

Defines the pointer style.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.MultimodalInput.Input.Pointer

| Type | Description |
| --- | --- |
| [pointer.PointerStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pointer#pointerstyle) | Pointer style. |

#### Context

type Context = common.Context

Defines the context of the ability (application component) where the current component is located.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Model restriction**: This API can be used only in the stage model.

| Type | Description |
| --- | --- |
| [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-common#context) | Context object associated with the current ability. |

#### OnOverlayBackPressCallback

type OnOverlayBackPressCallback = () => boolean

Defines the callback type for intercepting overlay side-swipe back events.

**Since:** 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Whether to intercept the back event. The value **true** indicates that the back event is intercepted and will not be passed to the lower-layer component. The value **false** indicates that the back event is not intercepted and will be transparently passed to the lower-layer component. |
