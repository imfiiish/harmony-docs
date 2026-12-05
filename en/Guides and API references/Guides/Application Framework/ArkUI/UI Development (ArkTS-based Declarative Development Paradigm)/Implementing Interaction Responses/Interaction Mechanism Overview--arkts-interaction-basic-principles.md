---
title: "Interaction Mechanism Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-basic-principles
fileName: arkts-interaction-basic-principles
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Implementing Interaction Responses"
updated: "2026-12-02 11:50:28"
---
# Interaction Mechanism Overview

For pointer-based interactions including [touch events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch), [mouse events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key), and [axis events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-axis), the interaction framework determines event and gesture targets through coordinate-based hit testing. This process assembles a response chain by identifying components within the interaction area. The system then dispatches events to appropriate UI components by correlating touch coordinates, event types, and layout information. Multiple events can combine to trigger gestures or features, for example, long press, click, and drag.

#### Event Interaction Pipeline

The event interaction pipeline describes the end-to-end process where ArkUI receives touch-type or mouse-type input events from upstream systems, collects event response chains based on developer-configured parameters, and dispatches them to components to trigger callbacks. This pipeline consists of three key phases:

1. Event Generation
  Hardware input devices report events to target ArkUI instances through drivers and multi-mode modules. The rendering pipeline of ArkUI performs unified event processing.
2. Event Response Chain Formation and Event Dispatch
  The event response chain forms the core of the event interaction pipeline. After receiving an event, the pipeline performs hit testing to construct an event response chain, which drives decision-making for event dispatch and gesture recognition.
  (1) Hit Testing
  After receiving an initial touch event, the pipeline performs spatial hit testing using event coordinates and component positions and constructs an event response chain. You can configure attributes to affect the formation of the event response chain.
  (2) Dispatch to the Touch Event Response Chain
  Through the constructed touch response chain, the system delivers the touch event to target components.
  (3) Dispatch to the Gesture Response Chain and Gesture Recognition
  Components with registered gestures form a gesture response chain. The system combines events to detect gestures, resolves gesture conflicts through competition logic, and triggers the callback of the winning gesture.
  (4) Event Interception
  Before the event response chain is established, you can configure hit test attributes to influence the formation of the event response chain. Once the event response chain is established, you can use the provided APIs to intercept events, thereby altering the event dispatch flow.
  During event dispatch to the touch event response chain, you can block touch event propagation using touch interceptors.
  During dispatch to the gesture response chain, you can suppress gesture recognition using gesture interceptors.
3. Callback Execution
  During response chain formation, registered callbacks are synchronously collected. Then, after response chain formation and event dispatch, callbacks are executed for qualifying events and gestures.

#### Event Response Chain

The event response chain is an ordered chain composed of all components that are collected through hit testing and can respond to the current interaction. When the user touches the screen, the system starts from the touch point position and follows a post-order traversal order prioritizing the right subtree (that is, starting from the innermost component and collecting outward layer by layer, bottom-up and right-to-left) to form the complete response chain.

In ArkUI, the event response chain is collected based on a right subtree priority, which follows a post-order traversal process according to the layout hierarchy of components. The process is as follows:

```
build() {
  StackA() {
    ComponentB() {
      ComponentC()
    }

    ComponentD() {
      ComponentE()
    }
  }
}
```

A is the outermost component, B and D are child components of A, C is a child component of B, and E is a child component of D. The following figure shows the UI effect and component tree structure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/ql4W5awzQ_mc02LgPvQARA/en-us_image_0000002800109282.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFDC9DE7564F47E197F48FDC7FB9D702873529AA2B7C916FD057354F2A7C52EC)

If a user touches component C, the event response chain is collected based on a right subtree priority, which follows a post-order traversal process according to the layout hierarchy of components. Because the touch point is not in the right tree, the event is uploaded from node C in the left tree, the **onTouch** event is a bubbling event that is passed upwards by default until it is consumed or discarded. Multiple components can trigger the event at the same time. Finally, the collected response chain is C->B->A.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/m8V02OB9SxW0a8sD17qjKg/en-us_image_0000002828549179.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA461D5BCDBBDB44E84BC7BAFA5847A8C7E0A988591DB08318697F3830E3A2B4)

If the user touches component E, the event response chain is collected based on a right subtree priority, which follows a post-order traversal process. Therefore, the event is uploaded from node D in the right tree. Although the touch point falls within the intersection of D and B, D's [hitTestBehavior](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior) attribute defaults to **HitTestMode.Default**. Once D collects the event, it blocks its sibling nodes (B). As a result, the left subtree of A is not collected. Ultimately, the collected response chain is E->D->A.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/cvlkpVLcRI2q7ED8jJXYJg/en-us_image_0000002828669105.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAE7C3FA0C2D99B6006210788F352AA8A2ACB8FE77C6966BAA03CF4D33ECAFE2)

The event response chain described above reflects the default system behavior. If you need to change the responding members, for example, passing the event to B when E is touched, you can achieve this by setting D's **hitTestBehavior** attribute to either **HitTestMode.None** or **HitTestMode.Transparent**. If it is set to **HitTestMode.Transparent**, D will undergo its own hit testing while allowing its sibling and parent components to proceed without blockage. Consequently, the final response chain collected will be E->D->B->A.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/aD03NMTHQU2VtzoNQHgsQw/en-us_image_0000002800269222.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=55547AB44896D59B18D8AA937761E07FB6591BA024801A8C8A4E0A5F22C8BFF1)

If you want only E to respond to the touch event when it is touched, while other components do not, you can use **stopPropagation()** of [TouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch#touchevent) to prevent event bubbling and stop the touch event from propagating upward. Alternatively, you can achieve this by setting E's **hitTestBehavior** attribute to **HitTestMode.Block**. This ensures that E is the sole member in the final collected response chain.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/1xRiFh-nQAC9JOXVD-SoZg/en-us_image_0000002800109284.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC220A24AE5F4B1E7F92CA6E9F3FFC9D2CFE504D76B5F434B6C8D66A741302A1)

In addition to **hitTestBehavior** and **stopPropagation**, you can refer to [Hit Test Control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior) for more factors that affect the event response chain.

The following figure illustrates the hierarchical structure of the component tree and the process of collecting the event response chain. In the figure, the parent and child nodes correspond to the parent and child components, respectively. The left and right subtrees correspond to sibling components. The components corresponding to the right subtree are displayed above those corresponding to the left subtree.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/ZOWjt-PXQqWqk2zlHPT_Sw/en-us_image_0000002828549181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=37DD8D03C07E60C2791B738BE2A37FC04F04BCA8E42FF6F84011E6CCD4D3A5AF)

You can use the [hitTestBehavior](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior#hittestbehavior) attribute to set the hit test mode of a component. In this example, the hit test mode of all components is set to [HitTestMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#hittestmode9).Default. If the user taps component 5, the response chain collection process is as follows:

1. The system detects that the hit point falls on component 5, and component 5 is collected.
2. The event bubbles up to parent component 3, and component 3 is collected.
3. Since component 3's hit test mode is **HitTestMode.Default**, the sibling component will be blocked after the event is collected. Therefore, component 2 will not be collected.
4. The event continues to bubble up to root component 1, and component 1 is collected.

Therefore, the final response chain (in order of component hierarchy) is 5, 3, and 1.

#### Hit Testing

Touch testing, also known as hit testing, is the process by which the system determines which components' events or gestures can participate in responding to a user interaction before the interaction begins.

#### Implementation Principles

For dispatching pointer events, the system does not recursively traverse all component nodes starting from the root node. Instead, during the initial event occurrence, it identifies the range of components capable of responding to the interaction—that is, detecting which component the user has clicked. Components not clicked will not respond to this interaction. This process is called hit testing, or touch testing. The system determines whether a component is clicked by checking whether its response region contains the event coordinates.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/bh3uHPYlSTSt5XIHqZ77nQ/en-us_image_0000002828669107.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=274F19C9FE3DCBEC7798621AD584741E546A70FC51F8560C99D5177CEAE5720F)

The basic process of hit testing is as follows: When the user triggers a press event, the system traverses the component tree from top to bottom and right to left, collects gestures and events bound to each component, and then bubbles up this information level by level to parent components for consolidation, constructing a complete event response chain.

Assume that the user presses at point T (Touch Down). Components A, B, and D are identified as hit, and the chain formed by these components is called the response chain for this interaction. Base events are propagated along this chain: They are first delivered to the leaf node, and then passed to parent nodes, bubbling upward. This process is known as event bubbling.

The following figure shows the hit testing process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/zrnLB51sRIuG6dlGH-c45w/en-us_image_0000002800269224.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=F400DADF089975A7941D858CDD60D4DA9859E51AD6F9CD7B1B92CDB1453A1BBC)

As shown in the figure, when the initial event is dispatched to a component, the component collects gestures and events bound to it, and then passes the collection result to the parent component until the root node is reached. If a component is transparent, has been removed from the component tree, or the event coordinates are outside the component's response region, the collection process is not triggered, and the parent component receives an empty response. Otherwise, all components will collect gestures and events and send the collection result to the parent component.

#### Hit Test Intervention

Applications can intervene in hit test results through the following methods to influence the final response scope, thereby controlling which components are included in the event response chain.

| Intervention Mode | Description | API | Remarks |
| --- | --- | --- | --- |
| Response region setting | Sets the region where a component can respond to user interactions. | [responseRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-touch-target#responseregion) | 1. The response region is used to determine whether the user's touch falls within its range; only touches within the range will be collected. 2. The response region also affects gesture recognition, such as clicks, which are triggered only when the touch is released within the response region range. |
| Response region setting | Sets the region where a component can respond to mouse interactions. | [mouseResponseRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-touch-target#mouseresponseregion10) | Sets one or more mouse response regions. The function is similar to that of **responseRegion**, but it takes effect only for mouse events. |
| Response region setting | Sets the touch response list for the component. | [responseRegionList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-touch-target#responseregionlist22) | Sets the list of touch response regions for the component. You can specify the input tool type (such as mouse or touch) applicable to each region. When this API is called, the **responseRegion** and **mouseResponseRegion** APIs do not take effect. This function is supported since API version 22. |
| Hit test control | Intervenes in the collection results of the component itself and other components. | [hitTestBehavior](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior#hittestbehavior) | **hitTestBehavior** works similarly to **onTouchIntercept**, but it is statically configured. |
| Custom event interception | Intervenes in the collection results of the component itself and other components. | [onTouchIntercept](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-on-touch-intercept#ontouchintercept) | This callback is triggered when the user triggers a press event and the system begins collecting all components that need to participate in event processing at the current position. Applications can return a **HitTestMode** value through this callback to influence the system's behavior in collecting child or sibling nodes. This enables dynamic control over interaction responses, such as allowing certain components to participate in interactions only under specific service conditions. **onTouchIntercept** works similarly to **hitTestBehavior**, but it is a dynamic callback. |

1. Response Region Setting
  By default, a component's response region matches its own position and size, ensuring maximum consistency between user actions and visual feedback. In rare cases, an application may need to adjust the size of the response region to limit or expand the scope of operations that a component can respond to.
  ArkUI provides the following APIs to set the touch response region of a component:
  - **responseRegion**: sets one or more response regions, applicable to all input device types (such as touch and mouse). This API is supported since API version 8.
  - **mouseResponseRegion**: Sets one or more mouse response regions, which take effect only for mouse events. This API is supported since API version 10.
  - **responseRegionList**: Sets the list of touch response regions for the component. You can specify the input tool type applicable to each region. When this API is called, the **responseRegion** and **mouseResponseRegion** APIs do not take effect. This function is supported since API version 22.
  The response region affects the dispatch of pointer events and can be specified relative to the component's own area. One or more areas can be defined to partition the component's response region into multiple sections.
  **x** and **y** can be set to a positive or negative percentage value. Setting **x** to **'100%'** shifts the response region rightward by the component's width, while setting **x** to **'-100%'** shifts the response region leftward by the component's width. Setting **y** to **'100%'** shifts the response region downward by the component's height, while setting **y** to **'-100%'** shifts the response region upward by the component's height.
  **width** and **height** can only be set to positive percentage values. When **width** is set to **'100%'**, the width of the response region is equal to that of the component. For example, if the width of a component is 100 vp, **'100%'** indicates that the width of the response region is also 100 vp. When **height** is set to **'100%'**, the height of the response region is equal to that of the component.
  Percentage values are calculated relative to the component's own width and height.
  The following is an example of binding multiple response regions:
  ```
  @Entry
  @Component
  struct FocusOnclickExample {
    @State text: string = '';
    @State number: number = 0;
  
    build() {
      Column() {
        Text(this.text)
          .margin({ bottom: 20 })
        // Replace $r('app.string.button') with the actual resource file. In this example, the value in the resource file is "Button."
        Button($r('app.string.button'))
          .responseRegion([
            {
              x: 0,
              y: 0,
              width: '30%',
              height: '100%'
            }, // First response region: left 1/3 of the button
            {
              x: '70%',
              y: 0,
              width: '30%',
              height: '100%'
            },// Second response region: right 1/3 of the button
          ])
          .onClick(() => {
            this.number++;
            this.text = 'button' + this.number + 'clicked';
          })
          .width(200)
      }.width('100%').justifyContent(FlexAlign.Center)
    }
  }
  ```
  The above code divides the button into three parts, with the middle 40% area non-responsive to clicks, while the remaining areas on both sides remain responsive.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/ikmshOd3Tdy6qy6ZgW0lMQ/en-us_image_0000002800109286.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5FFC653B1A1916BBD7502FD244041BF08960175F4DF59C87BA30C7DB5DB9112)
2. Hit Test Control
  When [hit test control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior) is bound to a component, it may affect the hit testing of sibling nodes and parent and child nodes. The impact of a child component on its parent component's hit testing depends on the status of the last child component that is not blocked in hit testing.
  You can configure hit test control to block the hit test of the component itself or other components.
  - **HitTestMode.Default**: When the **hitTestBehavior** attribute is not configured, if the component itself is hit, it blocks sibling components but does not block child components.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/yFszDK_aTHyaMkHhTlVd-A/en-us_image_0000002828549183.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=F250230CDB3F10C99D813E360FAEE0D4B998E7CFE2E6B66AB2ACD963DD6AA44A)
  - **HitTestMode.None**: In this mode, the component neither receives events nor interferes with the hit testing of its sibling components or child components.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/v4Wqmh7pTFa7Qf16uKeGNA/en-us_image_0000002828669109.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F913580A42202EF972D1FE56CFF9F9C3AA1A38EE151DD29FD3C783F7F12EDE7)
  - **HitTestMode.Block**: This mode blocks the hit testing of child components. If the component itself is hit during a hit test, it will also block the hit testing of sibling and parent components.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/gS8aNAEVTwmf28a7-d8zQQ/en-us_image_0000002800269226.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EE7C321811A33ED26343524E4A677D2DA7E6388304E0F8D25D77ACE0FCF98A0)
  - **HitTestMode.Transparent**: This mode allows the component to participate in hit testing itself, without blocking the hit testing of sibling or parent components.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/XRpXsuhnT4-2QTJybxs4tA/en-us_image_0000002800109288.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9DDEB7B18684657117E15DF4457E3B505837C220D545B67AAD71D1B209FD5F5)
  - **HitTestMode.BLOCK_HIERARCHY** (available since API version 20): In this mode, the node itself and its child nodes respond to the hit test, while all parent nodes and sibling nodes with lower priority are blocked from participating in the hit test.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/N_uzQBHEQhKnlnVqhySLAQ/en-us_image_0000002828549185.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=0484D7AE1D6574D3BF8A8E72774CB4B12D15F4A6D465BA79545D27437C6D7814)
  - **HitTestMode.BLOCK_DESCENDANTS** (available since API version 20): In this mode, the node itself does not respond to the hit test, and all its descendants (children, grandchildren, and more) also do not respond to the hit test. It does not affect the hit test of ancestor nodes.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/rO5BSa5lR-ub_Uc5RsVZ7w/en-us_image_0000002828669111.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7066B5208D53C5A902050004218A93FA360229F49CA1C1DAC22EB7C54198ED5)
3. Custom Event Interception
  When a user performs a press action, the callback for [custom event interception](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-on-touch-intercept) bound to the component is triggered. You can dynamically adjust the **hitTestBehavior** attribute of the component based on the application status to affect the hit test process.

#### Enable/Disable Control

[Disabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-enable) components, including their children, do not initiate the hit test process; instead, they pass the events back to the parent to continue the hit test.

#### Security Components

ArkUI provides security components, including [PasteButton](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pastebutton) and [SaveButton](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/savebutton).

If a component has a higher [z-order](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-z-order) than a security component and covers it, the security component's touch events are sent directly to the parent node for further hit testing.

#### Event Bubbling

Basic events propagate through the response chain following a bubbling mechanism, where the innermost component processes the event first, and then the event propagates up to parent components layer by layer. Any component can terminate the further transmission of the event, that is, stop the bubbling. However, it should be noted that stopping the bubbling does not affect gesture recognition in parent components.

**stopPropagation** can terminate event bubbling. As shown in the figure below, when a touch event reaches component C and **stopPropagation()** is called, components B and root will no longer receive this event. However, gesture objects attached to component B can still receive and process the touch event.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/3xF3WU2LSaSKCJ4bfFaduA/en-us_image_0000002800269228.png?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=B26099AFFD7079F0E5D52CD09CB5BB3D154E6438AF7DBCF78702ECC756BAE30C)

When using **stopPropagation** to intervene in event bubbling, maintain consistent handling rules for all event types (including **Down**, **Move**, and **Up**) to avoid situations where upper-level nodes only receive partial types of events, resulting in incomplete event cycles. For example, if node B only receives the **Down** event but not the **Up** event, it will affect the integrity of events on node B. For press-type interactions, always ensure the integrity of events.

#### Cancel Event

When handling basic events, you will encounter various types of cancel events, such as [TouchType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#touchtype)**.Cancel** and [MouseAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#mouseaction8)**.CANCEL**. These cancel events are generated by the system in specific scenarios. For example, during a drag operation, when the user drags a draggable object (configured with **onDragStart**) with a finger or mouse device, the application typically receives touch or mouse events first. Once the displacement threshold is reached, the [onDragStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragstart) callback is triggered. Once the drag action starts, the system dispatches a cancel event to inform the application that the normal basic events have ended.

The meaning of **Cancel** is the same as that of Up, both indicating the end of event processing. If you are handling scenarios involving **Up** and **Release** events, you should also handle cancel events simultaneously.
