---
title: "Interfaces (Others)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-i
fileName: arkts-apis-uicontext-i
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > @ohos.arkui.UIContext (UIContext)"
updated: "2026-12-02 12:00:26"
---
# Interfaces (Others)

Summarizes other ArkUI UIContext-related interfaces, which are used to describe component target nodes, page information, **OverlayManager** initialization parameters, gesture trigger information, **Swiper** content area information, and more.

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### TargetInfo18+

Specifies the target node for component binding.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | string \| number | No | No | Target node to which the popup or menu is bound. **NOTE** 1. When **id** is of the number type, it corresponds to **UniqueID** of the component instance, and the uniqueness of this ID is guaranteed by the system. 2. When **id** is of the string type, it corresponds to the component specified by the [universal attribute id](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#id), and you must ensure the uniqueness of this ID. However, there may be multiple components with the same ID in practice. |
| componentId | number | No | Yes | Unique ID of the custom component where the target node is located. When the above **id** is specified as the string type and the target node needs to be found within a specified custom component scope, this property can be used to define the scope, making it easier for you to ensure the uniqueness of **id: string** within a certain range. By default, no custom component scope is specified. |

#### PageInfo12+

Represents the page information of the router or navigation destination. If there is no related page information, **undefined** is returned.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| routerPageInfo | observer.[RouterPageInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-observer#routerpageinfo) | No | Yes | Router information. |
| navDestinationInfo | observer.[NavDestinationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-observer#navdestinationinfo) | No | Yes | Navigation destination information. |

#### OverlayManagerOptions15+

Provides the parameters used for initializing [OverlayManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-overlaymanager).

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| renderRootOverlay | boolean | No | Yes | Whether to render the overlay root node. The value **true** indicates to render the overlay root node, and **false** indicates the opposite. The default value is **true**. By setting this parameter to **false**, you can resolve the issue where [PhotoPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent) cannot select photos when [OverlayManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-overlaymanager) is displayed on top of it. **Atomic service API:** This API can be used in atomic services since API version 15. |
| enableBackPressedEvent19+ | boolean | No | Yes | Whether to support closing the **ComponentContent** under **OverlayManager** through a side-swipe gesture. The value **true** indicates to support, and **false** indicates the opposite. The default value is **false**. **Atomic service API:** This API can be used in atomic services since API version 19. |
| onBackPress | [OnOverlayBackPressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-t#onoverlaybackpresscallback) | No | Yes | Callback for intercepting the overlay side-swipe back event. **NOTE** 1. When this callback is registered and **enableBackPressedEvent** is set to **true**, the side-swipe back event does not automatically close the overlay. Instead, this callback is invoked to determine whether the event is passed to lower-level components. 2. The value **true** indicates that the event is intercepted (consumed and not passed to lower-level components), and **false** indicates that the event is not intercepted and will be passed through to lower-level components. **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. |

#### GestureTriggerInfo20+

Defines the information provided when a specific gesture callback is triggered.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| event | [GestureEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gestureevent) | No | No | Gesture event object. |
| current | [GestureRecognizer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-common#gesturerecognizer12) | No | No | Gesture recognizer object. Detailed gesture information can be obtained from this object. However, avoid retaining this object locally as it may become invalid after the node is released. |
| currentPhase | [GestureActionPhase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-e#gestureactionphase20) | No | No | Phase of the gesture action callback. |
| node | [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) | No | Yes | Node that triggers the gesture. The default value is **null**, indicating that no specific node triggers the gesture. |

#### GestureObserverConfigs20+

Specifies the gesture callback phases to listen for (passing an empty array means no gesture callback phase is listened for). Notifications are sent only when the gesture triggers the specified phases.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| actionPhases | Array<[GestureActionPhase](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-e#gestureactionphase20)> | No | No | Gesture callback phases to listen for. An empty array is invalid. Notifications are sent only when the gesture triggers the specified phases. |

#### SwiperContentInfo22+

Provides content area information of the **Swiper** component.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | string | No | No | ID of the **Swiper** component. |
| uniqueId | number | No | No | Unique ID of the **Swiper** component. |
| swiperItemInfos | Array<[SwiperItemInfo](#swiperiteminfo22)> | No | No | Information about the currently visible child components within the **Swiper** container. |

#### SwiperItemInfo22+

Provides information about **Swiper** child components.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uniqueId | number | No | No | Unique ID of the **Swiper** child component. |
| index | number | No | No | Index of the child component in the **Swiper** container. |
