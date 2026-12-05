---
title: "Using the Swiper Container"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-swiper
fileName: ndk-swiper
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Using NDK APIs to Build UIs > Media Display"
updated: "2026-12-02 11:50:32"
---
# Using the Swiper Container

#### Overview

The ArkUI development framework supports using the **Swiper** container in NDK APIs, providing the capability to display child components in a sliding carousel. This document introduces the development guide for NDK APIs. For the ArkTS guide, see [Creating a Swiper (Swiper)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-looping).

For building UIs using NDK APIs and basic NDK usage, refer to [Integrating with ArkTS Pages](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-access-the-arkts-page). After the page is built and the [Swiper is created](#creating-a-swiper), you can optimize the page display by [setting common attributes](#setting-common-attributes) and [setting the navigation indicator](#setting-the-navigation-indicator). When pages switch, you can obtain page switching information by [listening for events](#listening-for-events).

#### Creating a Swiper

In this example, a UI component node of the ARKUI_NODE_SWIPER type is created by calling [createNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#createnode) for subsequent operations such as setting attributes. Multiple **Text** components are mounted under the **Swiper** component as content display through [addChild](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#addchild).

This example only shows the core function code. For the complete example, see the project [NDKSwiperSample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NDKSwiperSample).

```
ArkUI_NativeNodeAPI_1 *nodeApi = nullptr;
OH_ArkUI_GetModuleInterface(ARKUI_NATIVE_NODE, ArkUI_NativeNodeAPI_1, nodeApi);
ArkUI_NodeHandle swiper = nodeApi->createNode(ARKUI_NODE_SWIPER);
AddChild(swiper, nodeApi);
```

#### Setting Common Attributes

This example adjusts the page display effect by setting attributes in [ArkUI_NodeAttributeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#arkui_nodeattributetype). The common attributes are as follows:

| Enum item | Description |
| --- | --- |
| NODE_HEIGHT_PERCENT | Height percentage of the component. |
| NODE_WIDTH_PERCENT | Width percentage of the component. |
| NODE_SWIPER_PREV_MARGIN | Previous margin size, that is, the size of the previous item of the currently visible item displayed within the viewport. |
| NODE_SWIPER_NEXT_MARGIN | Next margin size, that is, the size of the next item of the currently visible item displayed within the viewport. |
| NODE_SWIPER_ITEM_SPACE | Display spacing between child items. |
| NODE_SWIPER_AUTO_PLAY | Whether to enable auto-play. |

This example only shows the core function code. For the complete example, see the project [NDKSwiperSample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NDKSwiperSample).

```
// Set common attributes.
ArkUI_NumberValue value[] = {0};
ArkUI_AttributeItem item = {.value = value, .size = 1};
value[0].f32 = SWIPER_HEIGHT_PERCENT;
nodeApi->setAttribute(swiper, NODE_HEIGHT_PERCENT, &item);
value[0].f32 = SWIPER_WIDTH_PERCENT;
nodeApi->setAttribute(swiper, NODE_WIDTH_PERCENT, &item);

value[0].f32 = PREV_AND_NEXT_MARGIN;
nodeApi->setAttribute(swiper, NODE_SWIPER_PREV_MARGIN, &item);
nodeApi->setAttribute(swiper, NODE_SWIPER_NEXT_MARGIN, &item);
value[0].f32 = ITEM_SPACE;
nodeApi->setAttribute(swiper, NODE_SWIPER_ITEM_SPACE, &item);
value[0].i32 = 1;
nodeApi->setAttribute(swiper, NODE_SWIPER_AUTO_PLAY, &item);
```

#### Setting the Navigation Indicator

In this example, a dot-type navigation indicator is created by [OH_ArkUI_SwiperIndicator_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-swiper-h#oh_arkui_swiperindicator_create)(ARKUI_SWIPER_INDICATOR_TYPE_DOT), and the distance of the navigation indicator from the right edge of the **Swiper** component and the color of the selected dot are set through the [OH_ArkUI_SwiperIndicator_SetEndPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-swiper-h#oh_arkui_swiperindicator_setendposition) and [OH_ArkUI_SwiperIndicator_SetSelectedColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-swiper-h#oh_arkui_swiperindicator_setselectedcolor) interfaces, respectively.

This example only shows the core function code. For the complete example, refer to the project [NDKSwiperSample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NDKSwiperSample).

```
// Set navigation indicator attributes.
ArkUI_SwiperIndicator *swiperIndicatorStyle = OH_ArkUI_SwiperIndicator_Create(ARKUI_SWIPER_INDICATOR_TYPE_DOT);
OH_ArkUI_SwiperIndicator_SetEndPosition(swiperIndicatorStyle, 0);
OH_ArkUI_SwiperIndicator_SetSelectedColor(swiperIndicatorStyle, INDICATOR_COLOR_SELECTED);

ArkUI_NumberValue value[] = {0};
ArkUI_AttributeItem item = {.value = value, .size = 1, .object = swiperIndicatorStyle};
value[0].i32 = ARKUI_SWIPER_INDICATOR_TYPE_DOT;
nodeApi->setAttribute(swiper, NODE_SWIPER_INDICATOR, &item);

OH_ArkUI_SwiperIndicator_Dispose(swiperIndicatorStyle);
```

The display effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/OwIljkc0Sh68l0oYtk2jPQ/en-us_image_0000002800109450.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=18C9259D701945542EB503E28ECE672C174C67D3C86CAAB9CBB04B499453C945)

#### Listening for Events

In this example, the supported event types [ArkUI_NodeEventType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#arkui_nodeeventtype) of the **Swiper** component are registered through [registerNodeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#registernodeevent). In the listener callback registered through [registerNodeEventReceiver](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#registernodeeventreceiver), you can determine the callback type and parse the corresponding callback content. The callbacks involved are as follows:

| Enum Item | Description |
| --- | --- |
| NODE_SWIPER_EVENT_ON_CHANGE | Page index displayed after a switch. |
| NODE_SWIPER_EVENT_ON_ANIMATION_START | Currently displayed page index when the page switching animation starts, or page index to switch to when the animation ends. |

This example only shows the core function code. For the complete example, see [NDKSwiperSample](https://gitcode.com/HarmonyOS_Samples/guide-snippets/tree/master/ArkUISample/NDKSwiperSample).

```
// Register page-switch event listener.
nodeApi->registerNodeEvent(swiper, NODE_SWIPER_EVENT_ON_CHANGE, 0, nullptr);
nodeApi->registerNodeEvent(swiper, NODE_SWIPER_EVENT_ON_ANIMATION_START, 1, nullptr);
nodeApi->registerNodeEventReceiver([](ArkUI_NodeEvent *event) {
    ArkUI_NodeEventType eventType = OH_ArkUI_NodeEvent_GetEventType(event);
    if (eventType == NODE_SWIPER_EVENT_ON_CHANGE) {
        auto componentEvent = OH_ArkUI_NodeEvent_GetNodeComponentEvent(event);
        if (componentEvent) {
            auto index = componentEvent->data[0].i32;
            OH_LOG_Print(LOG_APP, LOG_INFO, LOG_PRINT_DOMAIN, "NDKSwiper",
                         "NODE_SWIPER_EVENT_ON_CHANGE index = %{public}d", index);
        }
    }
    if (eventType == NODE_SWIPER_EVENT_ON_ANIMATION_START) {
        auto componentEvent = OH_ArkUI_NodeEvent_GetNodeComponentEvent(event);
        if (componentEvent) {
            auto currentIndex = componentEvent->data[0].i32;
            auto targetIndex = componentEvent->data[1].i32;
            OH_LOG_Print(LOG_APP, LOG_INFO, LOG_PRINT_DOMAIN, "NDKSwiper",
                         "NODE_SWIPER_EVENT_ON_ANIMATION_START currentIndex = %{public}d, targetIndex = %{public}d",
                         currentIndex, targetIndex);
        }
    }
});
```
