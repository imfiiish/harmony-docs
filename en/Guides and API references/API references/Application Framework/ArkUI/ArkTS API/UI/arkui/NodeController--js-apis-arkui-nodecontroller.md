---
title: "NodeController"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller
fileName: js-apis-arkui-nodecontroller
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI > arkui"
updated: "2026-12-02 12:00:03"
---
# NodeController

The **NodeController** module provides APIs for managing custom nodes, such as creating, showing, and updating custom nodes, and APIs for mounting custom nodes to a [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer). It is suitable for scenarios where custom nodes need to be dynamically created, updated, and reused on a page.

- The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.
- NodeController objects do not support JSON serialization.

#### Modules to Import

```
import { NodeController } from '@kit.ArkUI';
```

#### NodeController

Creates a controller to manage the bound [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) component. This API is typically used together with [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer). One **NodeController** can be bound to only one [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) component. For best practices, see Dynamic Component Creation: [Dynamically Adding, Updating, and Deleting Components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-component-dynamic-creation#dynamically-adding-updating-and-deleting-components).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### makeNode

abstract makeNode(uiContext : UIContext): FrameNode | null

Called when the [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) component bound to this **NodeController** is created. This callback returns a node, which will be mounted to the [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer).

Alternatively, the callback can be triggered through the **rebuild()** API of **NodeController**.

[NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) does not support cross-instance reuse. If [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) is reused across instances and [NodeController](#nodecontroller-1) passed to [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) triggers the [makeNode](#makenode) callback, the [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) object in the input parameter may be **undefined**. In this case, you need to check whether the object is **undefined** to prevent [invalid UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-wrong-uicontext-debug#identifying-uicontext-errors) when the input parameter is used.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uiContext | [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) | Yes | UI context bound to [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) when this API is called back. When [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) is reused across instances, this parameter may be undefined, and you need to determine this yourselves. |

**Return value**

| Type | Description |
| --- | --- |
| [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) \| null | **FrameNode** object. The returned node will be mounted to the placeholder node of [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer). If **null** is returned, the child nodes of the corresponding [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) will be cleared. |

#### aboutToAppear

aboutToAppear?(): void

Called when the [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) bound to this **NodeController** instance is attached to the main node tree. This callback is asynchronous, and its actual execution time is later than the attachment.

For details about the callback timing, see [onAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-show-hide#onappear).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### aboutToDisappear

aboutToDisappear?(): void

Called when the [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) bound to this **NodeController** instance is detached from the main node tree. This callback is synchronous.

For details about the callback timing, see [onDisAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-show-hide#ondisappear).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### onAttach18+

onAttach?(): void

Called when the [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) bound to this **NodeController** instance is attached to the main node tree. It is triggered at the same time as [aboutToAppear](#abouttoappear) (both when the **NodeContainer** is attached to the main node tree). The difference is that **onAttach** is a synchronous callback while **aboutToAppear** is an asynchronous callback, so **onAttach** is executed before **aboutToAppear**.

For details about the callback timing, see [onAttach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-show-hide#onattach12).

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### onDetach18+

onDetach?(): void

Called when the [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) bound to this **NodeController** instance is detached from the main node tree. It is triggered at the same time as [aboutToDisappear](#abouttodisappear) (both when the **NodeContainer** is detached from the main node tree). Both are synchronous callbacks. During the detachment process, the framework triggers **onDetach** first and then **aboutToDisappear**, so **onDetach** is executed before **aboutToDisappear**.

For details about the callback timing, see [onDetach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-show-hide#ondetach12).

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### onWillBind18+

onWillBind?(containerId: number): void

Called when **NodeController** is about to be bound to [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer). This callback is triggered before [onBind](#onbind18). Both are optional callbacks, and the corresponding logic can be executed before or after binding as needed.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| containerId | number | Yes | Identifier of [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) that is about to be bound with **NodeController** when this API is called back. |

#### onWillUnbind18+

onWillUnbind?(containerId: number): void

Called when **NodeController** is about to be unbound from [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer). This callback is triggered before [onUnbind](#onunbind18). Both are optional callbacks, and the corresponding logic can be executed before or after unbinding as needed.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| containerId | number | Yes | Identifier of [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) that is about to be unbound from **NodeController** when this API is called back. |

#### onBind18+

onBind?(containerId: number): void

Called after **NodeController** is bound to [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer). This callback is triggered after [onWillBind](#onwillbind18). Both are optional callbacks, and the corresponding logic can be executed before or after binding as needed.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| containerId | number | Yes | Identifier of [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) that has been bound to **NodeController** when this API is called back. |

#### onUnbind18+

onUnbind?(containerId: number): void

Called after **NodeController** is unbound from [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer). This callback is triggered after [onWillUnbind](#onwillunbind18). Both are optional callbacks, and the corresponding logic can be executed before or after unbinding as needed.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| containerId | number | Yes | Identifier of [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) that has been unbound from **NodeController** when this API is called back. |

#### aboutToResize

aboutToResize?(size: Size): void

Called when [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) bound to **NodeController** is laid out.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| size | [Size](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#size) | Yes | Width and height of the component layout size, in vp. |

#### onTouchEvent

onTouchEvent?(event: TouchEvent): void

Called when [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) bound to **NodeController** receives a touch event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | [TouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch#touchevent) | Yes | Touch event, which contains information such as the coordinates of the touch point and the touch action type. For details, see **TouchEvent**. |

#### rebuild

rebuild(): void

Notifies the [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) component to call the [makeNode](#makenode) API again to change the child node. For example, when the content data displayed by **NodeContainer** changes and the displayed child node needs to be updated, this API can be called to trigger a rebuild.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

Since the **rebuild** API is proactively called by the application and the operation is UI-related, you must ensure that the UI context is valid when calling this API, that is, the UI context must be consistent with that of the bound **NodeContainer**.

In cases where the [UI context is unclear](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context), for example, during event callbacks, you can use the [runScopedTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#runscopedtask) API of [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to explicitly define the UI context at the time of the call.

#### Example

#### Example 1: Implementing Lifecycle Callbacks for Node Layout, Touch, Mounting, and Unmounting Events

This example demonstrates how to implement lifecycle callbacks of the **NodeContainer** component using **aboutToResize** and **onTouchEvent** for node layout and touch event receiving.

It implements lifecycle callbacks for the **NodeContainer** node attachment to the main node tree and detachment from the main node tree through **aboutToAppear** and **aboutToDisappear**.

It also shows how to mount a BuilderNode using **NodeController**.

```
import { NodeController, BuilderNode, Size, FrameNode, UIContext } from '@kit.ArkUI';

class Params {
  text: string = 'this is a text';
}

@Builder
function buttonBuilder(params: Params) {
  Column() {
    Button(params.text)
      .fontSize(12)
      .borderRadius(8)
      .borderWidth(2)
      .backgroundColor(Color.Orange)
  }
}

class MyNodeController extends NodeController {
  private buttonNode: BuilderNode<[Params]> | null = null;
  private wrapBuilder: WrappedBuilder<[Params]> = wrapBuilder(buttonBuilder);

  makeNode(uiContext: UIContext): FrameNode {
    if (this.buttonNode == null) {
      this.buttonNode = new BuilderNode(uiContext);
      this.buttonNode.build(this.wrapBuilder, { text: 'This is a Button' });
    }
    return this.buttonNode!.getFrameNode()!;
  }

  aboutToResize(size: Size) {
    console.info(`aboutToResize width : ${size.width} height : ${size.height}`);
  }

  aboutToAppear() {
    console.info('aboutToAppear');
  }

  aboutToDisappear() {
    this.buttonNode?.dispose();
    console.info('aboutToDisappear');
  }

  onTouchEvent(event: TouchEvent) {
    console.info('onTouchEvent');
  }
}

@Entry
@Component
struct Index {
  private myNodeController: MyNodeController = new MyNodeController();

  build() {
    Column() {
      NodeContainer(this.myNodeController)
    }
    .padding({ left: 35, right: 35, top: 35 })
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/kHbwjmGnSQCr3QrjilD4nQ/en-us_image_0000002800110906.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130523Z&HW-CC-Expire=31536000000&HW-CC-Sign=A14E1CC9E8FD6019B5E947067E361E07A718A9B487EE73A8A7642701C25C8735)

#### Example 2: Implementing Lifecycle Callbacks for Node Binding/Unbinding and Tree Attachment/Detachment

This example demonstrates how to implement lifecycle of callbacks of the **NodeContainer** component using **onAttach** and **onDetach** when it is attached to or detached from the main node tree.

It implements lifecycle callbacks using **onWillBind**, **onWillUnbind**, **onBind**, and **onUnbind** when it is bound or unbound.

```
import { NodeController, BuilderNode, FrameNode, UIContext } from '@kit.ArkUI';

class Params {
  text: string = 'this is a text';
}

@Builder
function buttonBuilder(params: Params) {
  Column() {
    Button(params.text)
      .fontSize(20)
      .borderRadius(8)
      .borderWidth(2)
      .backgroundColor(Color.Grey)
  }
}

class MyNodeController extends NodeController {
  private buttonNode: BuilderNode<[Params]> | null = null;
  private wrapBuilder: WrappedBuilder<[Params]> = wrapBuilder(buttonBuilder);

  makeNode(uiContext: UIContext): FrameNode {
    if (this.buttonNode == null) {
      this.buttonNode = new BuilderNode(uiContext);
      this.buttonNode.build(this.wrapBuilder, { text: 'This is a Button' });
    }
    return this.buttonNode!.getFrameNode()!;
  }

  onAttach(): void {
    console.info('myButton on attach');
  }

  onDetach(): void {
    console.info('myButton on detach');
  }

  onWillBind(containerId: number): void {
    console.info(`myButton on WillBind${containerId}`);
  }

  onWillUnbind(containerId: number): void {
    console.info(`myButton on WillUnbind${containerId}`);
  }

  onBind(containerId: number): void {
    console.info(`myButton on bind: ${containerId}`);
  }

  onUnbind(containerId: number): void {
    console.info(`myButton on unbind: ${containerId}`);
  }

  aboutToDisappear() {
    this.buttonNode?.dispose();
  }
}

@Entry
@Component
struct Index {
  @State buttonShow: boolean = true;
  @State buttonIndex: number = 0;
  private buttonController: MyNodeController = new MyNodeController();
  private buttonNull: null = null;
  private buttonControllerArray: Array<MyNodeController | null> = [this.buttonController, this.buttonNull];

  build() {
    Column() {
      Row() {
        Button('Bind/Unbind')
          .onClick(() => {
            this.buttonIndex++;
          }).margin(5)
        Button('onAttach/onDetach')
          .onClick(() => {
            this.buttonShow = !this.buttonShow;
          }).margin(5)
      }

      if (this.buttonShow) {
        NodeContainer(this.buttonControllerArray[this.buttonIndex % this.buttonControllerArray.length])
      }
    }
    .padding({ left: 35, right: 35 })
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/Ei5I3hicQhe924pcjIaAtw/en-us_image_0000002828550797.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130523Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA07850B50C39FFE936E33FA97CA2688FEF9FD74B4FE653480944C072D520461)
