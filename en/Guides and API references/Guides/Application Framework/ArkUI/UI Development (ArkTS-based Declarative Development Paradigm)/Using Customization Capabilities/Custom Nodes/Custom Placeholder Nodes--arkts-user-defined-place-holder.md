---
title: "Custom Placeholder Nodes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-place-holder
fileName: arkts-user-defined-place-holder
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Customization Capabilities > Custom Nodes"
updated: "2026-12-02 11:51:35"
---
# Custom Placeholder Nodes

ArkUI provides two types of custom placeholder nodes: the built-in component [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) and [ContentSlot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-contentslot). They are used to display custom nodes and custom node trees.

Unlike [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer), which acts as a container node with universal attributes, [ContentSlot](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-contentslot) is merely a semantic node and does not have universal attributes. It does not engage in layout and rendering processes. For hybrid development scenarios, the **ContentSlot** component is recommended when the container is an ArkTS component and the child component is created on the native side. For details, see [ContentSlot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-contentslot).

[NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer), a built-in component serving as a placeholder, comes with universal attributes, and its node layout follows the default top-left aligned [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component.

[NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller) provides a series of lifecycle callbacks, and returns the root node of a [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) node tree through the [makeNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller#makenode) callback. The [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) node tree is then mounted to the corresponding [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer). It also provides four callback methods — [aboutToAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear), [aboutToDisappear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttodisappear), [aboutToResize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller#abouttoresize), and [onTouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller#ontouchevent) — for listening to the state of the corresponding [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer), as well as the [rebuild](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller#rebuild) method for actively triggering the [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) to re-invoke [makeNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller#makenode) to update child nodes.

For details about the callbacks, see [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller).

- Only custom FrameNodes and root nodes of component trees created by **BuilderNode** are supported under the **NodeContainer**.
- Since API version 12, you can obtain a system component's proxy node through the query API of the FrameNode. This proxy node can be returned as the result of the **makeNode** callback, but it cannot be successfully mounted on the component tree, resulting in a failed display of the proxy node.
- A node must be used as the child of only one parent node to avoid display or functional issues, particularly in page routing and animation scenarios. For example, if a single node is mounted on multiple **NodeContainer**s through **NodeController**, only one of the **NodeContainer**s will display the node. In addition, any updates to attributes such as visibility and opacity in any of these **NodeContainer**s, which can affect the child component state, will all influence the mounted child node.

#### Basic Concepts

- Custom node: a node created imperatively using APIs provided by ArkUI. This includes custom component nodes ([FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode)), custom rendering nodes ([RenderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode)), custom declarative nodes ([BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode)), [ComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentcontent), and others.
- Custom node tree: tree structure where the root node is a custom node.
- Declarative node tree: tree structure where the root node is a declarative node.
- Node tree: data structure that represents the hierarchical relationships between nodes.
- Placeholder node: special node used in a declarative node tree to reserve a spot for a custom node tree. Placeholder nodes include **NodeContainer** and **ContentSlot**. As the main tree of a page is declarative, placeholder nodes are necessary to attach custom nodes built imperatively to the main tree.

#### Using NodeContainer to Mount Custom Nodes

You can mount custom nodes under a **NodeContainer** using **NodeController**.

```
// common.ets
import { BuilderNode, UIContext } from '@kit.ArkUI';

class Params {
  public text: string = 'this is a text';
}

let buttonNode: BuilderNode<[Params]> | null = null;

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

export function createNode(uiContext: UIContext) {
  buttonNode = new BuilderNode<[Params]>(uiContext);
  buttonNode.build(wrapBuilder(buttonBuilder), { text: 'This is a Button' });
  return buttonNode;
}

export function getOrCreateNode(uiContext: UIContext): BuilderNode<[Params]> | null {
  if (buttonNode?.getFrameNode() && buttonNode?.getFrameNode()?.getUniqueId() != -1) {
    return buttonNode;
  } else {
    return createNode(uiContext);
  }
}
```

```
// Index.ets
import { FrameNode, NodeController, Size, UIContext } from '@kit.ArkUI';
import { getOrCreateNode } from './Common';
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN = 0xF811
const TAG = '[Sample_ArkTSUserPlaceHolder]';

class MyNodeController extends NodeController {
  private isShow: boolean = false;

  constructor(isShow: boolean) {
    super();
    this.isShow = isShow;
  }

  makeNode(uiContext: UIContext): FrameNode | null {
    if (!this.isShow) {
      return null;
    }
    let frameNode = getOrCreateNode(uiContext)?.getFrameNode();
    return frameNode ? frameNode : null;
  }

  aboutToResize(size: Size) {
    hilog.info(DOMAIN, TAG,' aboutToResize width : ' + size.width + ' height : ' + size.height);
  }

  aboutToAppear() {
    hilog.info(DOMAIN, TAG,' aboutToAppear');
  }

  aboutToDisappear() {
    hilog.info(DOMAIN, TAG,' aboutToDisappear');
  }

  onTouchEvent(event: TouchEvent) {
    hilog.info(DOMAIN, TAG,' onTouchEvent');
  }

  toShow() {
    this.isShow = true;
    this.rebuild();
  }

  toHide() {
    this.isShow = false;
    this.rebuild();
  }
}

@Entry
@Component
struct Index {
  private myNodeController1: MyNodeController = new MyNodeController(true);
  private myNodeController2: MyNodeController = new MyNodeController(false);

  build() {
    Column() {
      NodeContainer(this.myNodeController1)
        .width('100%')
        .height('40%')
        .backgroundColor(Color.Brown)
      NodeContainer(this.myNodeController2)
        .width('100%')
        .height('40%')
        .backgroundColor(Color.Gray)
      Button('Change the place of button')
        .onClick(() => {
          // First, remove the node from the original placeholder node.
          // Then, add the node to the new placeholder node.
          // This ensures that the custom node exists only as the child of one node.
          this.myNodeController1.toHide();
          this.myNodeController2.toShow();
        })
    }
    .padding({ left: 35, right: 35, top: 35 })
    .width('100%')
    .height('100%')
  }
}
```

#### Layout Differences Between Child Nodes Added Using NodeContainer and ContentSlot

[NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) acts as a standard container that manages the layout of its child nodes. The child nodes added using **NodeContainer** follows the layout rules of the top-left aligned [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) component, instead of those of the parent container. On the other hand, [ContentSlot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-contentslot) is a semantic node and does not engage in the layout process. Any child nodes added will be arranged according to the layout rules of the parent container.

```
import { FrameNode, NodeContent, NodeController, typeNode, UIContext } from '@kit.ArkUI';

class NodeContentCtrl {
  public content: NodeContent
  public textNode: Array<typeNode.Text> = [];
  public uiContext: UIContext
  public width: number

  constructor(uiContext: UIContext) {
    this.content = new NodeContent();
    this.uiContext = uiContext;
    this.width = Infinity;
  }

  AddNode() {
    let node = typeNode.createNode(this.uiContext, 'Text');
    node.initialize('ContentText:' + this.textNode.length).fontSize(20);
    this.textNode.push(node);
    this.content.addFrameNode(node);
  }

  RemoveNode() {
    let node = this.textNode.pop();
    this.content.removeFrameNode(node);
  }

  RemoveFront() {
    let node = this.textNode.shift();
    this.content.removeFrameNode(node);
  }

  GetContent(): NodeContent {
    return this.content;
  }
}

class MyNodeController extends NodeController {
  public rootNode: FrameNode | null = null;
  public textNode: Array<typeNode.Text> = [];

  makeNode(uiContext: UIContext): FrameNode {
    this.rootNode = new FrameNode(uiContext);
    return this.rootNode;
  }

  AddNode(frameNode: FrameNode | null, uiContext: UIContext) {
    let node = typeNode.createNode(uiContext, 'Text');
    node.initialize('ControllerText:' + this.textNode.length).fontSize(20);
    this.textNode.push(node);
    frameNode?.appendChild(node);
  }

  RemoveNode(frameNode: FrameNode | null) {
    let node = this.textNode.pop();
    frameNode?.removeChild(node);
  }

  RemoveFront(frameNode: FrameNode | null) {
    let node = this.textNode.shift();
    frameNode?.removeChild(node);
  }
}

@Entry
@Component
struct Index {
  controller = new NodeContentCtrl(this.getUIContext());
  myNodeController = new MyNodeController();

  build() {
    Row() {
      Column() {
        ContentSlot(this.controller.GetContent())
        Button('AddToSlot')
          .onClick(() => {
            this.controller.AddNode();
          })
          .margin(10)
        Button('RemoveBack')
          .onClick(() => {
            this.controller.RemoveNode();
          })
          .margin(10)
        Button('RemoveFront')
          .onClick(() => {
            this.controller.RemoveFront();
          })
          .margin(10)
      }
      .width('50%')

      Column() {
        NodeContainer(this.myNodeController)
        Button('AddToNodeContainer')
          .onClick(() => {
            this.myNodeController.AddNode(this.myNodeController.rootNode, this.getUIContext());
          })
          .margin(10)
        Button('RemoveBack')
          .onClick(() => {
            this.myNodeController.RemoveNode(this.myNodeController.rootNode);
          })
          .margin(10)
        Button('RemoveFront')
          .onClick(() => {
            this.myNodeController.RemoveFront(this.myNodeController.rootNode);
          })
          .margin(10)
      }
      .width('50%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/jRJ5VDRUQbeLAneh0I2Dqg/en-us_image_0000002828549271.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB2F6F1FAEBFE704C659D7DB02F0A799640C51306BBF27B34AAAFAB55F8C8833)
