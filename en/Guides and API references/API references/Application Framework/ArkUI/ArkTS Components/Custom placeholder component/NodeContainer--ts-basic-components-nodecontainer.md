---
title: "NodeContainer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer
fileName: ts-basic-components-nodecontainer
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Custom placeholder component"
updated: "2026-12-02 11:56:15"
---
# NodeContainer

**NodeContainer** is a basic component for mounting custom nodes (such as [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) or [BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode)) and dynamically managing node attachment and detachment through [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller). This component does not support adding trailing child components and requires a [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller) instance for operation. It must be used in combination with **NodeController**.

This component is supported since API version 11. Updates will be marked with a superscript to indicate their earliest API version.

Only custom [FrameNodes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) or the root FrameNode obtained from a [BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode) can be attached to this component.

[Proxy nodes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#ismodifiable12) of built-in system components obtained through querying cannot be attached to this component.

This component does not work with the [attribute modifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier).

A [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance is used to construct the node tree for this component. During instance switching, the input parameter of the [makeNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller#makenode) callback method of the bound [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller) may be **undefined** due to instance mismatch. Therefore, this component does not support cross-instance node reuse.

When this component is not destroyed, the unmounting of its mounted child nodes will not be triggered.

#### Child Components

Not supported

#### APIs

#### NodeContainer

NodeContainer(controller: NodeController)

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| controller | [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller) | Yes | **NodeController** instance used to control the upper and lower tree nodes in the **NodeContainer**. It represents the lifecycle of the **NodeContainer**. |

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are supported.

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are supported.

#### Example

This example demonstrates how to mount a BuilderNode through **NodeController**.

```
import { NodeController, BuilderNode, FrameNode, UIContext } from '@kit.ArkUI';

declare class Params {
  text: string
}

@Builder
function buttonBuilder(params: Params) {
  Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.SpaceEvenly }) {
    Text(params.text)
      .fontSize(12)
    Button(`This is a Button`, { type: ButtonType.Normal, stateEffect: true })
      .fontSize(12)
      .borderRadius(8)
      .backgroundColor(0x317aff)
  }
  .height(100)
  .width(200)
}

class MyNodeController extends NodeController {
  private rootNode: BuilderNode<[Params]> | null = null;
  private wrapBuilder: WrappedBuilder<[Params]> = wrapBuilder(buttonBuilder);

  makeNode(uiContext: UIContext): FrameNode | null {
    if (this.rootNode === null) {
      this.rootNode = new BuilderNode(uiContext);
      this.rootNode.build(this.wrapBuilder, { text: "This is a Text" })
    }
    return this.rootNode.getFrameNode();
  }
}

@Entry
@Component
struct Index {
  private baseNode: MyNodeController = new MyNodeController()

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Start, justifyContent: FlexAlign.SpaceEvenly }) {
      Text("This is a NodeContainer contains a text and a button ")
        .fontSize(9)
        .fontColor(0xCCCCCC)
      NodeContainer(this.baseNode)
        .borderWidth(1)
        .onClick(() => {
          console.info("click event");
        })
    }
    .padding({ left: 35, right: 35, top: 35 })
    .height(200)
    .width(300)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/5VBKJ7KFRrK2FmXCnWlsWA/en-us_image_0000002800271480.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130531Z&HW-CC-Expire=31536000000&HW-CC-Sign=E344C784B4E15F995FB71CD5E5108168E6B155FA26B864BB6734705B70C86F57)
