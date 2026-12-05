---
title: "Custom Declarative Node (BuilderNode)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-arktsnode-buildernode
fileName: arkts-user-defined-arktsnode-buildernode
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Customization Capabilities > Custom Nodes"
updated: "2026-12-02 11:51:56"
---
# Custom Declarative Node (BuilderNode)

#### Overview

[BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode) is a custom declarative node designed to seamlessly mount built-in components. With BuilderNode, you can build a custom component tree within stateless UI environments through the [global custom builder function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder#global-custom-builder-function), which is decorated by @Builder. Once your custom component tree is established, you can obtain its root [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) by calling [getFrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#getframenode). The root node can be directly returned by [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller) and mounted under a [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer). **BuilderNode** facilitates embedding of embedding declarative components within **FrameNode** and [RenderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode) trees for mixed display. **BuilderNode** also offers a feature for exporting textures, which can be used for rendering within the same layer of the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

The ArkTS component tree constructed by **BuilderNode** can be used together with custom nodes, such as FrameNodes and RenderNodes, to achieve the mixed display effect. **BuilderNode** offers a suite of APIs designed to integrate built-in components within third-party frameworks. This is particularly beneficial for scenarios where these frameworks require interaction with custom nodes

**BuilderNode** offers the capability to pre-create components, allowing you to dictate when built-in components are instantiated. This feature is useful for dynamically mounting and displaying components, especially for those that have a longer initialization period, such as [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web) and [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/rQy1ThBnRlO6xJr_8zNJiw/en-us_image_0000002800109382.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8272981FE4B5F6A115975E21E7C7D2A1DC2CA2485091A0C386293D2C275293F)

#### Basic Concepts

- [Built-in component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-development-overview): component provided directly by ArkUI. Components are essential elements of the UI, working together to shape the UI.
- Entity node: native node created by the backend.

A BuilderNode can be used only as a leaf node. If an update is required, you are advised to use the [update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#update) API provided by the BuilderNode, rather than making modifications directly to the RenderNode obtained from it.

- The BuilderNode only supports a single [global custom build function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder#global-custom-builder-function) decorated by @Builder and wrapped by [wrapBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-wrapbuilder).
- A newly created BuilderNode can only obtain a **FrameNode** object pointing to the root node through [getFrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#getframenode) after [build](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#build); otherwise, it returns **null**.
- If the root node of the passed Builder is a syntactic node (such as **if/else** and **ForEach**), an additional FrameNode must be generated, which will be displayed as "BuilderProxyNode" in the node tree.
- If BuilderNode mounts a node onto another FrameNode through **getFrameNode**, or mounts it as a child node onto a **NodeContainer**, the node uses the layout constraints of the parent component for layout.
- If a BuilderNode's FrameNode mounts its node onto a RenderNode through [getRenderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getrendernode), its size defaults to **0** since its FrameNode is not yet part of the tree. To display it properly, you must explicitly specify the layout constraint size through [selfIdealSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#renderoptions) in the constructor.
- Pre-creation with the BuilderNode does not reduce the creation time of components. For the **Web** component, resources must be loaded in the kernel during creation, and pre-creation cannot reduce this time. However, it enables the kernel to preload resources, which can reduce the loading time when the component is used.

#### Creating a BuilderNode Object

When creating a **BuilderNode** object, which is a template class, you must specify a type that matches the type of the [WrappedBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-wrapbuilder) used in the **build** method later on. Mismatches can cause compilation warnings and failures.

#### Creating a Component Tree

Use the **build** API of **BuilderNode** to create a component tree. The tree is constructed based on the **WrappedBuilder** object passed in, and the root node of the component tree is retained.

Stateless UI methods using the global @Builder can have at most one root node.

The @Builder within the **build** method accepts only one input parameter.

In scenarios where @Builder is nested within another @Builder in the **build** method, ensure that the parameters of the nested @Builder match the input parameters provided to the **build** method.

For scenarios where @Builder is nested within another @Builder, if the parameter types do not match, you must include the [BuildOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#buildoptions12) field as a parameter for the [build](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#build12) method.

To operate objects in a BuilderNode, ensure that the reference to the BuilderNode is not garbage collected. Once a BuilderNode object is collected by the virtual machine, its FrameNode and RenderNode objects will also be dereferenced from the backend nodes. This means that any FrameNode objects obtained from a BuilderNode will no longer correspond to any actual node if the BuilderNode is garbage collected.

Create offline nodes and component trees, and use them in conjunction with FrameNodes.

The root node of the BuilderNode is directly used as the return value of [makeNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller#makenode) of [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller).

```
import { BuilderNode, FrameNode, NodeController, UIContext } from '@kit.ArkUI';

class Params {
  public text: string = '';

  constructor(text: string) {
    this.text = text;
  }
}

@Builder
function buildText(params: Params) {
  Column() {
    Text(params.text)
      .fontSize(50)
      .fontWeight(FontWeight.Bold)
      .margin({ bottom: 36 })
  }
}

class TextNodeController extends NodeController {
  private textNode: BuilderNode<[Params]> | null = null;
  private message: string = 'DEFAULT';

  constructor(message: string) {
    super();
    this.message = message;
  }

  makeNode(context: UIContext): FrameNode | null {
    this.textNode = new BuilderNode(context);
    this.textNode.build(wrapBuilder<[Params]>(buildText), new Params(this.message));
    return this.textNode.getFrameNode();
  }
}

@Entry
@Component
struct FrameNodePage {
  @State message: string = 'hello';

  build() {
    Row() {
      Column() {
        NodeContainer(new TextNodeController(this.message))
          .width('100%')
          .height(100)
          .backgroundColor('#FFF0F0F0')
      }
      .width('100%')
      .height('100%')
    }
    .height('100%')
  }
}
```

When combining a BuilderNode with a RenderNode, note the following:

If you mount the RenderNode from the BuilderNode under another RenderNode, you must explicitly specify the **selfIdealSize** attribute of [RenderOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#renderoptions) as the layout constraint for the BuilderNode. This approach to mounting nodes is not recommended.

```
import { NodeController, BuilderNode, FrameNode, UIContext, RenderNode } from '@kit.ArkUI';

class Params {
  public text: string = '';

  constructor(text: string) {
    this.text = text;
  }
}

@Builder
function buildText(params: Params) {
  Column() {
    Text(params.text)
      .fontSize(50)
      .fontWeight(FontWeight.Bold)
      .margin({ bottom: 36 })
  }
}

class TextNodeController extends NodeController {
  private rootNode: FrameNode | null = null;
  private textNode: BuilderNode<[Params]> | null = null;
  private message: string = 'DEFAULT';

  constructor(message: string) {
    super();
    this.message = message;
  }

  makeNode(context: UIContext): FrameNode | null {
    this.rootNode = new FrameNode(context);
    let renderNode = new RenderNode();
    renderNode.clipToFrame = false;
    this.textNode = new BuilderNode(context, { selfIdealSize: { width: 150, height: 150 } });
    this.textNode.build(wrapBuilder<[Params]>(buildText), new Params(this.message));
    const textRenderNode = this.textNode?.getFrameNode()?.getRenderNode();

    const rootRenderNode = this.rootNode.getRenderNode();
    if (rootRenderNode !== null) {
      rootRenderNode.appendChild(renderNode);
      renderNode.appendChild(textRenderNode);
    }

    return this.rootNode;
  }
}

@Entry
@Component
struct RenderNodePage {
  @State message: string = 'hello world';

  build() {
    Row() {
      Column() {
        NodeContainer(new TextNodeController(this.message))
          .width('100%')
          .height(100)
          .backgroundColor('#FFF0F0F0')
      }
      .width('100%')
      .height('100%')
    }
    .height('100%')
  }
}
```

#### Updating a Component Tree

Custom component updates follow the update mechanisms of [state management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview). For custom components used directly in a **WrappedBuilder** object, their parent component is the **BuilderNode** object. Therefore, to update child components defined in the **WrappedBuilder** objects, you need to define the relevant state variables with the [@Prop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-prop) or [@ObjectLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink) decorator, in accordance with the specifications of state management and the needs of your application development.

To update nodes within a BuilderNode:

Use the **update** API to update individual nodes within the BuilderNode.

Use the [updateConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#updateconfiguration12) API to trigger a full update of all nodes within the BuilderNode.

```
import { NodeController, BuilderNode, FrameNode, UIContext } from '@kit.ArkUI';

class Params {
  public text: string = '';
  constructor(text: string) {
    this.text = text;
  }
}

// Custom component
@Component
struct TextBuilder {
  // The @Prop decorated attribute is the attribute to be updated in the custom component. It is a basic attribute.
  @Prop message: string = 'TextBuilder';

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(40)
          .fontWeight(FontWeight.Bold)
          .margin({ bottom: 10 })
          .backgroundColor(Color.Gray)
      }
    }
  }
}

@Builder
function buildText(params: Params) {
  Column() {
    Text(params.text)
      .fontSize(40)
      .fontWeight(FontWeight.Bold)
      .margin({ bottom: 10 })
    TextBuilder({ message: params.text }) // Custom component
  }
  .width('100%')
  .alignItems(HorizontalAlign.Center)
  .justifyContent(FlexAlign.Center)

}

class TextNodeController extends NodeController {
  private textNode: BuilderNode<[Params]> | null = null;
  private message: string = '';

  constructor(message: string) {
    super();
    this.message = message;
  }

  makeNode(context: UIContext): FrameNode | null {
    this.textNode = new BuilderNode(context);
    this.textNode.build(wrapBuilder<[Params]>(buildText), new Params(this.message));
    return this.textNode.getFrameNode();
  }

  update(message: string) {
    if (this.textNode !== null) {
      // Call update to perform an update.
      this.textNode.update(new Params(message));
    }
  }
}

@Entry
@Component
struct WrappedBuilderPage {
  @State message: string = 'hello';
  private textNodeController: TextNodeController = new TextNodeController(this.message);
  private count = 0;

  build() {
    Row() {
      Column({ space: 25}) {
        NodeContainer(this.textNodeController)
          .width('100%')
          .height(110)
          .backgroundColor('#FFF0F0F0')
        Button('Update')
          .onClick(() => {
            this.count += 1;
            const message = 'Update' + this.count.toString();
            this.textNodeController.update(message);
          })
          .fontSize(20)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
      .height('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/NCesntLWRLeA7cOCPIaJtQ/en-us_image_0000002828549279.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=9EEAF83C62D30C0FC6F10D89338896CB5656863DBC71AE339D24A2F9855560D1)

#### Canceling the Reference to the Entity Node

A **BuilderNode** object is mapped to a backend entity node, and its memory release is usually contingent on the disposal of the frontend object. To directly release the backend node object, you can call the [dispose](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#dispose12) API to break the reference to the entity node. Once this is done, the frontend **BuilderNode** object will no longer affect the lifecycle of the entity node.

Calling **dispose** on a **BuilderNode** object breaks its reference to the backend entity node, and also simultaneously severs the references of its contained FrameNode and RenderNode to their respective entity nodes.

If the frontend object **BuilderNode** cannot be released, memory leaks may occur. To avoid this, be sure to call **dispose** on the BuilderNode when you no longer need it. This reduces the complexity of reference relationships and lowers the risk of memory leaks.

#### Injecting a Touch Event

Use the [postTouchEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#posttouchevent) API in **BuilderNode** to inject a [touch event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch) into the bound component for event simulation and forwarding.

The following example forwards a touch event from one **Column** component to another in the BuilderNode, so that when the lower **Column** component is touched, the upper **Column** component also receives the same touch event. The API returns **true** if the button's event is successfully recognized.

```
import { NodeController, BuilderNode, FrameNode, UIContext } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

class Params {
  public text: string = 'this is a text';
}

@Builder
function buttonBuilder(params: Params) {
  Column() {
    Button(`button ` + params.text)
      .borderWidth(2)
      .backgroundColor(Color.Orange)
      .width('100%')
      .height('100%')
      .gesture(
        TapGesture()
          .onAction((event: GestureEvent) => {
            hilog.info(0xF811, 'testTag', '%{public}s', 'TapGesture');
          })
      )
  }
  .width(500)
  .height(300)
  .backgroundColor(Color.Gray)
}

// Create and initialize BuilderNode.
class MyNodeController extends NodeController {
  private rootNode: BuilderNode<[Params]> | null = null;
  private wrapBuilder: WrappedBuilder<[Params]> = wrapBuilder(buttonBuilder);

  makeNode(uiContext: UIContext): FrameNode | null {
    this.rootNode = new BuilderNode(uiContext);
    this.rootNode.build(this.wrapBuilder, { text: 'this is a string' });
    return this.rootNode.getFrameNode();
  }

  // Forward touch events to BuilderNode.
  postTouchEvent(touchEvent: TouchEvent): void {
    if (this.rootNode == null) {
      return;
    }
    let result = this.rootNode.postTouchEvent(touchEvent);
    hilog.info(0xF811, 'testTag', '%{public}s', 'result' + result);
  }
}

@Entry
@Component
struct postTouchEventPage {
  private nodeController: MyNodeController = new MyNodeController();
  @State bgColor: Color = Color.Pink;

  build() {
    Column() {
      NodeContainer(this.nodeController)
        .height(300)
        .width(500)
      Column()
        .id('onTouch')
        .width(500)
        .height(300)
        .backgroundColor(this.bgColor)
        .onTouch((event) => {
          // When the event is not undefined, forward the touch event to the node controller.
          if (event != undefined) {
            this.nodeController.postTouchEvent(event);
            this.bgColor = Color.Blue;
          }
        })
    }
  }
}
```

#### BuilderProxyNode in BuilderNode Causes Tree Structure Changes

If the root node of the input builder is a syntax node (**if**/**else**/**foreach**/...) or a custom component, an additional FrameNode is generated and displayed as BuilderProxyNode in the node tree. This structural change affects the propagation of certain events.

In the following example, touch events are bound to both the **Column** and **Row** components, with the **Column** component's [hitTestBehavior](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior#hittestbehavior) attribute set to [HitTestMode.Transparent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#hittestmode9). However, because **BuilderProxyNode** is generated and cannot have attributes set on it, touching the **Column** fails to propagate the hit test to the **Row**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/uPEOgatZR26hDefYJ5RpIQ/en-us_image_0000002828669205.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AEFFD065DAFEE28C06A1EBFD7553435D849E2151368C1E3548EAAA725269970)

```
import { BuilderNode, typeNode, NodeController, UIContext } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Component
struct BlueRowComponent {
  build() {
    Row() {
      Row() {
      }
      .width('100%')
      .height('200vp')
      .backgroundColor(0xFF2787D9)
      .onTouch((event: TouchEvent) => {
        // Touching the green Column does not trigger the blue Row's touch event.
        hilog.info(0xF811, 'testTag', '%{public}s', 'blue touched: ' + event.type);
      })
    }
  }
}

@Component
struct GreenColumnComponent {
  build() {
    Column() {
    }
    .id('BuilderProxyNode01')
    .width('100%')
    .height('100vp')
    .backgroundColor(0xFF17A98D)
    .hitTestBehavior(HitTestMode.Transparent)
    .onTouch((event: TouchEvent) => {
      hilog.info(0xF811, 'testTag', '%{public}s', 'green touched: ' + event.type);
    })
  }
}

@Builder
function buildBlueRow() {
  // The custom component is mounted to Builder, generating BuilderProxyNode.
  BlueRowComponent()
}

@Builder
function buildGreenColumn() {
  // The custom component is mounted to Builder, generating BuilderProxyNode.
  GreenColumnComponent()
}

class MyNodeController extends NodeController {
  makeNode(uiContext: UIContext): FrameNode | null {
    const relativeContainer = typeNode.createNode(uiContext, 'RelativeContainer');

    const blueRowNode = new BuilderNode(uiContext);
    blueRowNode.build(wrapBuilder(buildBlueRow));

    const greenColumnNode = new BuilderNode(uiContext);
    greenColumnNode.build(wrapBuilder(buildGreenColumn));

    // Overlay greenColumnNode on top of blueRowNode.
    relativeContainer.appendChild(blueRowNode.getFrameNode());
    relativeContainer.appendChild(greenColumnNode.getFrameNode());

    return relativeContainer;
  }
}

@Entry
@Component
struct BuilderProxyNode01 {
  build() {
    Column() {
      NodeContainer(new MyNodeController())
    }
  }
}
```

In the preceding scenario, to enable touch event propagation, wrap the syntax node or custom component in a container component to avoid generating BuilderProxyNode. Set the container component's **hitTestBehavior** to **HitTestMode.Transparent** to allow hit tests to propagate to sibling nodes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/73jee1TuTX-qdtVBL0gZOw/en-us_image_0000002800269322.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0F2A057ABE0BA380204020402488C51CAC42C72F49B714A44B9DDAD1DBE3BE9)

```
import { BuilderNode, typeNode, NodeController, UIContext } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Component
struct BlueRowComponent {
  build() {
    Row() {
      Row() {
      }
      .width('100%')
      .height('200vp')
      .backgroundColor(0xFF2787D9)
      .onTouch((event: TouchEvent) => {
        // Touching the green Column triggers the blue Row's touch event.
        hilog.info(0xF811, 'testTag', '%{public}s', 'blue touched: ' + event.type);
      })
    }
  }
}

@Component
struct GreenColumnComponent {
  build() {
    Column() {
    }
    .width('100%')
    .height('100vp')
    .backgroundColor(0xFF17A98D)
    .hitTestBehavior(HitTestMode.Transparent)
    .onTouch((event: TouchEvent) => {
      hilog.info(0xF811, 'testTag', '%{public}s', 'green touched: ' + event.type);
    })
  }
}

@Builder
function buildBlueRow() {
  // The custom component is mounted to Builder, generating BuilderProxyNode.
  BlueRowComponent()
}

@Builder
function buildGreenColumn() {
  // The Builder's root node is a container component (no BuilderProxyNode generated), allowing attribute settings.
  Stack() {
    GreenColumnComponent()
  }
  .hitTestBehavior(HitTestMode.Transparent)
}

class MyNodeController extends NodeController {
  makeNode(uiContext: UIContext): FrameNode | null {
    const relativeContainer = typeNode.createNode(uiContext, 'RelativeContainer');

    const blueRowNode = new BuilderNode(uiContext);
    blueRowNode.build(wrapBuilder(buildBlueRow));

    const greenColumnNode = new BuilderNode(uiContext);
    greenColumnNode.build(wrapBuilder(buildGreenColumn));

    // Overlay greenColumnNode on top of blueRowNode.
    relativeContainer.appendChild(blueRowNode.getFrameNode());
    relativeContainer.appendChild(greenColumnNode.getFrameNode());

    return relativeContainer;
  }
}

@Entry
@Component
struct Index {
  build() {
    Column() {
      NodeContainer(new MyNodeController())
        .id('BuilderProxyNode02')
    }
  }
}
```

Alternatively, for custom components, you can directly set attributes. In this case, a __Common__ node is generated, and the custom component's attributes are mounted to the __Common__ node, achieving the same effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/fKC-bUGDTCiBPL3Glm_Vqg/en-us_image_0000002800109384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=23A4B6A69EB9F98C3254456937F9C906FC35E19CCD72C0D7E2188FA8567397E4)

```
import { BuilderNode, typeNode, NodeController, UIContext } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Component
struct BlueRowComponent {
  build() {
    Row() {
      Row() {
      }
      .width('100%')
      .height('200vp')
      .backgroundColor(0xFF2787D9)
      .onTouch((event: TouchEvent) => {
        // Touching the green Column triggers the blue Row's touch event.
        hilog.info(0xF811, 'testTag', '%{public}s', 'blue touched: ' + event.type);
      })
    }
  }
}

@Component
struct GreenColumnComponent {
  build() {
    Column() {
    }
    .width('100%')
    .height('100vp')
    .backgroundColor(0xFF17A98D)
    .hitTestBehavior(HitTestMode.Transparent)
    .onTouch((event: TouchEvent) => {
      hilog.info(0xF811, 'testTag', '%{public}s', 'green touched: ' + event.type);
    })
  }
}

@Builder
function buildBlueRow() {
  // The custom component is mounted to Builder, generating BuilderProxyNode.
  BlueRowComponent()
}

@Builder
function buildGreenColumn() {
  // Setting attributes directly on the custom component generates a \_\_Common\_\_ node (no BuilderProxyNode).
  GreenColumnComponent()
    .hitTestBehavior(HitTestMode.Transparent)
}

class MyNodeController extends NodeController {
  makeNode(uiContext: UIContext): FrameNode | null {
    const relativeContainer = typeNode.createNode(uiContext, 'RelativeContainer');

    const blueRowNode = new BuilderNode(uiContext);
    blueRowNode.build(wrapBuilder(buildBlueRow));

    const greenColumnNode = new BuilderNode(uiContext);
    greenColumnNode.build(wrapBuilder(buildGreenColumn));

    // Overlay greenColumnNode on top of blueRowNode.
    relativeContainer.appendChild(blueRowNode.getFrameNode());
    relativeContainer.appendChild(greenColumnNode.getFrameNode());

    return relativeContainer;
  }
}

@Entry
@Component
struct Index {
  build() {
    Column() {
      NodeContainer(new MyNodeController())
    }
  }
}
```

#### Implementing Node Reuse with the BuilderNode reuse and recycle APIs

To implement component reuse within a BuilderNode, you need to call the [reuse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#reuse12) and [recycle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#recycle12) APIs. These APIs pass reuse and recycle events to custom components inside the BuilderNode.

In the following example, the custom component **ReusableChildComponent** can pass reuse and recycle events to its nested custom component **ChildComponent3**. However, these events cannot automatically reach another custom component, **ChildComponent2**, as it is separated by a BuilderNode. To enable reuse for **ChildComponent2**, you must explicitly call the **reuse** and **recycle** APIs on the BuilderNode to forward these events to the component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/1O8wYoVYToCc8w5ztjq_xQ/en-us_image_0000002828549281.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AAFDEC65A52B2D8C8632E55B5C4814DC639099EC793678F8031065F1DEF60D8)

```
import { FrameNode, NodeController, BuilderNode, UIContext } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

const TEST_TAG: string = 'Reuse+Recycle';

class MyDataSource {
  private dataArray: string[] = [];
  private listener: DataChangeListener | null = null;

  public totalCount(): number {
    return this.dataArray.length;
  }

  public getData(index: number) {
    return this.dataArray[index];
  }

  public pushData(data: string) {
    this.dataArray.push(data);
  }

  public reloadListener(): void {
    this.listener?.onDataReloaded();
  }

  public registerDataChangeListener(listener: DataChangeListener): void {
    this.listener = listener;
  }

  public unregisterDataChangeListener(): void {
    this.listener = null;
  }
}

class Params {
  public item: string = '';

  constructor(item: string) {
    this.item = item;
  }
}

@Builder
function buildNode(param: Params = new Params('hello')) {
  Row() {
    Text(`C${param.item} -- `)
    ChildComponent2({ item: param.item }) // This custom component cannot be correctly reused in the BuilderNode.
  }
}

class MyNodeController extends NodeController {
  public builderNode: BuilderNode<[Params]> | null = null;
  public item: string = '';

  makeNode(uiContext: UIContext): FrameNode | null {
    if (this.builderNode == null) {
      this.builderNode = new BuilderNode(uiContext, { selfIdealSize: { width: 300, height: 200 } });
      this.builderNode.build(wrapBuilder<[Params]>(buildNode), new Params(this.item));
    }
    return this.builderNode.getFrameNode();
  }
}

// The custom component that is reused and recycled will have its state variables updated, and the state variables of the nested ChildComponent3 will also be updated. However, the BuilderNode will block this propagation process.
@Reusable
@Component
struct ReusableChildComponent {
  @Prop item: string = '';
  @Prop switch: string = '';
  private controller: MyNodeController = new MyNodeController();

  aboutToAppear() {
    this.controller.item = this.item;
  }

  aboutToRecycle(): void {
    hilog.info(0xF811, 'testTag', '%{public}s', `${TEST_TAG} ReusableChildComponent aboutToRecycle ${this.item}`);

    // When the switch is open, pass the reuse event to the nested custom component, such as ChildComponent2, through the BuilderNode's reuse API to complete reuse.
    if (this.switch === 'open') {
      this.controller?.builderNode?.recycle();
    }
  }

  aboutToReuse(params: object): void {
    hilog.info(0xF811, 'testTag', '%{public}s',
      `${TEST_TAG} ReusableChildComponent aboutToReuse ${JSON.stringify(params)}`);

    // When the switch is open, pass the reuse event to the nested custom component, such as ChildComponent2, through the BuilderNode's reuse API to complete reuse.
    if (this.switch === 'open') {
      this.controller?.builderNode?.reuse(params);
    }
  }

  build() {
    Row() {
      Text(`A${this.item}--`)
      ChildComponent3({ item: this.item })
      NodeContainer(this.controller);
    }
  }
}

@Component
struct ChildComponent2 {
  @Prop item: string = 'false';

  aboutToReuse(params: Record<string, object>) {
    hilog.info(0xF811, 'testTag', '%{public}s', `${TEST_TAG} ChildComponent2 aboutToReuse ${JSON.stringify(params)}`);
  }

  aboutToRecycle(): void {
    hilog.info(0xF811, 'testTag', '%{public}s', `${TEST_TAG} ChildComponent2 aboutToRecycle ${this.item}`);
  }

  build() {
    Row() {
      Text(`D${this.item}`)
        .fontSize(20)
        .backgroundColor(Color.Yellow)
        .margin({ left: 10 })
    }.margin({ left: 10, right: 10 })
  }
}

@Component
struct ChildComponent3 {
  @Prop item: string = 'false';

  aboutToReuse(params: Record<string, object>) {
    hilog.info(0xF811, 'testTag', '%{public}s', `${TEST_TAG} ChildComponent3 aboutToReuse ${JSON.stringify(params)}`);
  }

  aboutToRecycle(): void {
    hilog.info(0xF811, 'testTag', '%{public}s', `${TEST_TAG} ChildComponent3 aboutToRecycle ${this.item}`);
  }

  build() {
    Row() {
      Text(`B${this.item}`)
        .fontSize(20)
        .backgroundColor(Color.Yellow)
        .margin({ left: 10 })
    }.margin({ left: 10, right: 10 })
  }
}

@Entry
@Component
struct Index {
  @State data: MyDataSource = new MyDataSource();

  aboutToAppear() {
    for (let i = 0; i < 100; i++) {
      this.data.pushData(i.toString());
    }
  }

  build() {
    Column() {
      List({ space: 3 }) {
        LazyForEach(this.data, (item: string) => {
          ListItem() {
            ReusableChildComponent({
              item: item,
              switch: 'open' // Changing open to close can be used to observe the behavior of custom components inside the BuilderNode when reuse and recycle events are not passed through the BuilderNode's reuse and recycle APIs.
            })
          }
        }, (item: string) => item)
      }
      .id('List')
      .width('100%')
      .height('100%')
    }
  }
}
```

#### Using the @Reusable Decorator with BuilderNode Child Components

The reuse mechanism of **BuilderNode** is fundamentally incompatible with the component reuse behavior enabled by the [@Reusable](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-reusable) decorator. Therefore, when a BuilderNode contains a custom component as its child nodes, that component cannot be decorated with @Reusable. Attempting to do so will trigger a JS crash. To use the @Reusable decorator, first wrap the target custom component with a regular custom component.

In the following example, when **ReusableChildComponent** serves as a direct child of the BuilderNode, it cannot be decorated with @Reusable. By wrapping it with **ChildComponent2**, **ReusableChildComponent** can then safely use the @Reusable decorator.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/zbP1tTcATfyLT-ejMNOOXw/en-us_image_0000002828669207.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=E961153181D7FC31F1BA0E160A6F00C22441B2AF37E8362F8EDED64725057187)

```
import { FrameNode, NodeController, BuilderNode, UIContext } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

const TEST_TAG: string = 'Reusable';

class Params {
  public item: string = '';

  constructor(item: string) {
    this.item = item;
  }
}

@Builder
function buildNode(param: Params = new Params('Hello')) {
  ChildComponent2({ item: param.item })
}

class MyNodeController extends NodeController {
  public builderNode: BuilderNode<[Params]> | null = null;
  public item: string = '';

  constructor(item: string) {
    super();
    this.item = item;
  }

  makeNode(uiContext: UIContext): FrameNode | null {
    if (this.builderNode == null) {
      this.builderNode = new BuilderNode(uiContext, { selfIdealSize: { width: 300, height: 200 } });
      this.builderNode.build(wrapBuilder<[Params]>(buildNode), new Params(this.item));
    }
    return this.builderNode.getFrameNode();
  }
}

// This custom component is decorated with @Reusable and therefore cannot be directly mounted as a child node of the BuilderNode.
@Reusable
@Component
struct ReusableChildComponent {
  @Prop item: string = '';

  aboutToReuse(params: object): void {
    hilog.info(0xF811, 'testTag', '%{public}s',
      `${TEST_TAG} ReusableChildComponent aboutToReuse ${JSON.stringify(params)}`);
  }

  aboutToRecycle(): void {
    hilog.info(0xF811, 'testTag', '%{public}s', `${TEST_TAG} ReusableChildComponent aboutToRecycle ${this.item}`);
  }

  build() {
    Text(`A--${this.item}`)
      .id('ReusablePage02')
  }
}

// Custom component not decorated with @Reusable
@Component
struct ChildComponent2 {
  @Prop item: string = '';

  aboutToReuse(params: Record<string, object>) {
    hilog.info(0xF811, 'testTag', '%{public}s', `${TEST_TAG} ChildComponent2 aboutToReuse ${JSON.stringify(params)}`);
  }

  aboutToRecycle(): void {
    hilog.info(0xF811, 'testTag', '%{public}s', `${TEST_TAG} ChildComponent2 aboutToRecycle ${this.item}`);
  }

  build() {
    ReusableChildComponent({ item: this.item })
  }
}

@Entry
@Component
struct Index {
  @State controller: MyNodeController = new MyNodeController('Child');

  build() {
    Column() {
      NodeContainer(this.controller)
    }
    .width('100%')
    .height('100%')
  }
}
```

#### Updating Nodes Based on System Environment Changes

Use the [updateConfiguration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#updateconfiguration12) API to listen for system environment changes. This will trigger a full update of all nodes. For details about system environment changes, see [@ohos.app.ability.Configuration (Environment Variables)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-configuration).

The **updateConfiguration** API is designed to inform objects of the need to update, with the updates reflecting changes in the application's current system environment.

```
import { NodeController, BuilderNode, FrameNode, UIContext } from '@kit.ArkUI';
import { AbilityConstant, Configuration, EnvironmentCallback } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

class Params {
  public text: string = '';

  constructor(text: string) {
    this.text = text;
  }
}

// Custom component
@Component
struct TextBuilder {
  // The @Prop decorated attribute is the attribute to be updated in the custom component. It is a basic attribute.
  @Prop message: string = 'TextBuilder';

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .margin({ bottom: 36 })
          .fontColor($r(`app.color.text_color`)) // You can define custom colors in the color.json file in the resource directory.
          .backgroundColor($r(`app.color.start_window_background`))
      }
    }
  }
}

@Builder
function buildText(params: Params) {
  Column() {
    Text(params.text)
      .fontSize(50)
      .fontWeight(FontWeight.Bold)
      .margin({ bottom: 36 })
      .fontColor($r(`app.color.text_color`))
    TextBuilder({ message: params.text }) // Custom component
  }.backgroundColor($r(`app.color.start_window_background`))
}

class TextNodeController extends NodeController {
  private textNode: BuilderNode<[Params]> | null = null;
  private message: string = '';

  constructor(message: string) {
    super();
    this.message = message;
  }

  makeNode(context: UIContext): FrameNode | null {
    return this.textNode?.getFrameNode() ?? null;
  }

  createNode(context: UIContext) {
    this.textNode = new BuilderNode(context);
    this.textNode.build(wrapBuilder<[Params]>(buildText), new Params(this.message));
    builderNodeMap.push(this.textNode);
  }

  deleteNode() {
    let node = builderNodeMap.pop();
    node?.dispose();
  }

  update(message: string) {
    if (this.textNode !== null) {
      // Call update to perform an update.
      this.textNode.update(new Params(message));
    }
  }
}

// Record the created custom node object.
const builderNodeMap: BuilderNode<[Params]>[] = [];

function updateColorMode() {
  builderNodeMap.forEach((value, index) => {
    // Notify BuilderNode of the environment changes.
    value.updateConfiguration();
  });
}

@Entry
@Component
struct Index {
  @State message: string = 'hello';
  private textNodeController: TextNodeController = new TextNodeController(this.message);
  private count = 0;

  aboutToAppear(): void {
    let environmentCallback: EnvironmentCallback = {
      onMemoryLevel: (level: AbilityConstant.MemoryLevel): void => {
        hilog.info(0xF811, 'testTag', '%{public}s', 'onMemoryLevel');
      },
      onConfigurationUpdated: (config: Configuration): void => {
        hilog.info(0xF811, 'testTag', '%{public}s', 'onConfigurationUpdated ' + JSON.stringify(config));
        updateColorMode();
      }
    };
    // Register a callback.
    this.getUIContext().getHostContext()?.getApplicationContext().on('environment', environmentCallback);
    // Create a custom node and add it to the map.
    this.textNodeController.createNode(this.getUIContext());
  }

  aboutToDisappear(): void {
    // Remove the reference to the custom node from the map and release the node.
    this.textNodeController.deleteNode();
  }

  build() {
    Row() {
      Column() {
        NodeContainer(this.textNodeController)
          .width('100%')
          .height(200)
          .backgroundColor('#FFF0F0F0')
        Button('Update')
          .onClick(() => {
            this.count += 1;
            const message = 'Update ' + this.count.toString();
            this.textNodeController.update(message);
          })
      }
      .width('100%')
      .height('100%')
    }
    .height('100%')
  }
}
```

#### Cross-Page Reuse Considerations

With use of [Class (Router)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) APIs such as [router.replaceUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replaceurl), [router.back](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#back), [router.clear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#clear), and [router.replaceNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replacenamedroute) to navigate between pages, issues may arise when you reuse a cached BuilderNode from a page that is about to be destroyed. Specifically, the reused BuilderNode might not update its data correctly, or newly created nodes might not display as expected. For example, when you use [router.replaceNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replacenamedroute), consider the following scenario: When the **router replace** button is clicked, the page switches to PageTwo, and the flag **isShowText** is set to **false**.

```
// ets/pages/RouterPage3.ets
import { NodeController, BuilderNode, FrameNode, UIContext } from '@kit.ArkUI';
import 'ets/pages/RouterPage2';

@Builder
function buildText() {
  // Use syntax nodes to generate a BuilderProxyNode within @Builder.
  if (true) {
    MyComponent()
  }
}

@Component
struct MyComponent {
  @StorageLink('isShowText') isShowText: boolean = true;

  build() {
    if (this.isShowText) {
      Column() {
        Text('BuilderNode Reuse')
          .fontSize(36)
          .fontWeight(FontWeight.Bold)
          .padding(16)
      }
    }
  }
}

class TextNodeController extends NodeController {
  private rootNode: FrameNode | null = null;
  private textNode: BuilderNode<[]> | null = null;

  makeNode(context: UIContext): FrameNode | null {
    this.rootNode = new FrameNode(context);

    if (AppStorage.has('textNode')) {
      // Reuse the BuilderNode from AppStorage.
      this.textNode = AppStorage.get<BuilderNode<[]>>('textNode') as BuilderNode<[]>;
      const parent = this.textNode.getFrameNode()?.getParent();
      if (parent) {
        parent.removeChild(this.textNode.getFrameNode());
      }
    } else {
      this.textNode = new BuilderNode(context);
      this.textNode.build(wrapBuilder<[]>(buildText));
      // Save the created BuilderNode to AppStorage.
      AppStorage.setOrCreate<BuilderNode<[]>>('textNode', this.textNode);
    }
    this.rootNode.appendChild(this.textNode.getFrameNode());

    return this.rootNode;
  }
}

@Entry({ routeName: 'myIndex' })
@Component
struct Index {
  aboutToAppear(): void {
    AppStorage.setOrCreate<boolean>('isShowText', true);
  }

  build() {
    Row() {
      Column() {
        NodeContainer(new TextNodeController())
          .width('100%')
          .backgroundColor('#FFF0F0F0')
        Button('Router pageTwo')
          .onClick(() => {
            // Change the state variable in AppStorage to trigger re-creation of the Text node.
            AppStorage.setOrCreate<boolean>('isShowText', false);
            // Remove the BuilderNode from AppStorage.
            AppStorage.delete('textNode');

            this.getUIContext().getRouter().replaceNamedRoute({ name: 'pageTwo' });
          })
          .margin({ top: 16 })
      }
      .width('100%')
      .height('100%')
      .padding(16)
    }
    .height('100%')
  }
}
```

The implementation of **PageTwo** is as follows:

```
// ets/pages/RouterPage2.ets
// This page contains a button to navigate back to the home page, where the original text disappears.
import 'ets/pages/RouterPage1';

@Entry({ routeName: 'pageTwo' })
@Component
struct PageTwo {
  build() {
    Column() {
      Button('Router replace to index')
        .onClick(() => {
          this.getUIContext().getRouter().replaceNamedRoute({ name: 'myIndex' });
        })
    }
    .height('100%')
    .width('100%')
    .alignItems(HorizontalAlign.Center)
    .padding(16)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/CUyMvJZ9S-uNkSB6H5WPow/en-us_image_0000002800269324.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=E66FE710D1BED02888489D9552D0CBE80BC1D4825CACB7DCD95FEBC887604B72)

In versions earlier than API version 16, you need to manually remove the BuilderNode from the cache, [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage) in this example, when the page is destroyed.

Since API version 16, the **BuilderNode** automatically refreshes its content when reused in a new page. This means you no longer need to remove the **BuilderNode** from the cache when the page is destroyed.

```
// ets/pages/RouterPage1.ets
import { NodeController, BuilderNode, FrameNode, UIContext } from '@kit.ArkUI';
import 'ets/pages/RouterPage2';

@Builder
function buildText() {
  // Use syntax nodes to generate a BuilderProxyNode within @Builder.
  if (true) {
    MyComponent()
  }
}

@Component
struct MyComponent {
  @StorageLink('isShowText') isShowText: boolean = true;

  build() {
    if (this.isShowText) {
      Column() {
        Text('BuilderNode Reuse')
          .fontSize(36)
          .fontWeight(FontWeight.Bold)
          .padding(16)
      }
    }
  }
}

class TextNodeController extends NodeController {
  private rootNode: FrameNode | null = null;
  private textNode: BuilderNode<[]> | null = null;

  makeNode(context: UIContext): FrameNode | null {
    this.rootNode = new FrameNode(context);

    if (AppStorage.has('textNode')) {
      // Reuse the BuilderNode from AppStorage.
      this.textNode = AppStorage.get<BuilderNode<[]>>('textNode') as BuilderNode<[]>;
      const parent = this.textNode.getFrameNode()?.getParent();
      if (parent) {
        parent.removeChild(this.textNode.getFrameNode());
      }
    } else {
      this.textNode = new BuilderNode(context);
      this.textNode.build(wrapBuilder<[]>(buildText));
      // Save the created BuilderNode to AppStorage.
      AppStorage.setOrCreate<BuilderNode<[]>>('textNode', this.textNode);
    }
    this.rootNode.appendChild(this.textNode.getFrameNode());

    return this.rootNode;
  }
}

@Entry({ routeName: 'myIndex' })
@Component
struct Index {
  aboutToAppear(): void {
    AppStorage.setOrCreate<boolean>('isShowText', true);
  }

  build() {
    Row() {
      Column() {
        NodeContainer(new TextNodeController())
          .width('100%')
          .backgroundColor('#FFF0F0F0')
        Button('Router pageTwo')
          .onClick(() => {
            // Change the state variable in AppStorage to trigger re-creation of the Text node.
            AppStorage.setOrCreate<boolean>('isShowText', false);

            this.getUIContext().getRouter().replaceNamedRoute({ name: 'pageTwo' });
          })
          .margin({ top: 16 })
      }
      .width('100%')
      .height('100%')
      .padding(16)
    }
    .height('100%')
  }
}
```

#### Using the LocalStorage in the BuilderNode

Since API version 12, custom components can receive [LocalStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage) instances. You can use LocalStorage related decorators such as [@LocalStorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstorageprop) and [@LocalStorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstoragelink) by [passing LocalStorage instances](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#providing-a-custom-component-with-access-to-a-localstorage-instance).

```
import { BuilderNode, NodeController, UIContext } from '@kit.ArkUI';

let localStorage1: LocalStorage = new LocalStorage();
localStorage1.setOrCreate('propA', 'propA');

let localStorage2: LocalStorage = new LocalStorage();
localStorage2.setOrCreate('propB', 'propB');

@Entry(localStorage1)
@Component
struct Index {
  @LocalStorageLink('propA') propA: string = 'Hello World';
  @State count: number = 0;
  private controller: NodeController = new MyNodeController(this.count, localStorage2);

  build() {
    Row() {
      Column() {
        Text(this.propA)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
        // Use the LocalStorage instance localStorage2.
        Child({ count: this.count }, localStorage2)
        NodeContainer(this.controller)
      }
      .id('LocalStoragePage')
      .width('100%')
    }
    .height('100%')
  }
}

interface Params {
  count: number;
  localStorage: LocalStorage;
}

@Builder
function createChild(params: Params) {
  // Pass localStorage during construction.
  Child({ count: params.count }, params.localStorage)
}

class MyNodeController extends NodeController {
  private count?: number;
  private localStorage ?: LocalStorage;

  constructor(count: number, localStorage: LocalStorage) {
    super();
    this.count = count;
    this.localStorage = localStorage;
  }

  makeNode(uiContext: UIContext): FrameNode | null {
    let builderNode = new BuilderNode<[Params]>(uiContext);
    // Pass localStorage during construction.
    builderNode.build(wrapBuilder(createChild), { count: this.count, localStorage: this.localStorage });
    return builderNode.getFrameNode();
  }
}

@Component
struct Child {
  @Prop count: number;
  @LocalStorageLink('propB') propB: string = 'Hello World';

  build() {
    Text(this.propB)
      .fontSize(50)
      .fontWeight(FontWeight.Bold)
  }
}
```

#### Checking BuilderNode Reference Status

All frontend nodes are bound to corresponding backend entity nodes. After **dispose()** is called, subsequent calls may cause crashes or return default values.

Since API version 20, you can use the [isDisposed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#isdisposed20) API to check whether a **BuilderNode** object has released its reference to backend entity nodes. This enables validation before node operations to prevent potential risks.

```
import { NodeController, FrameNode, BuilderNode } from '@kit.ArkUI';

@Builder
function buildText() {
  Text('Test')
    .fontSize(20)
    .fontWeight(FontWeight.Bold)
}

class MyNodeController extends NodeController {
  private rootNode: FrameNode | null = null;
  private builderNode: BuilderNode<[]> | null = null;

  makeNode(uiContext: UIContext): FrameNode | null {
    this.rootNode = new FrameNode(uiContext);
    this.rootNode.commonAttribute.width(100)
      .height(100)
      .backgroundColor(Color.Pink);
    this.builderNode = new BuilderNode<[]>(uiContext);
    this.builderNode.build(wrapBuilder<[]>(buildText));

    // Mount the BuilderNode.
    this.rootNode.appendChild(this.builderNode.getFrameNode());
    return this.rootNode;
  }

  disposeBuilderNode() {
    // Remove the reference relationship between the BuilderNode and backend entity nodes.
    this.builderNode?.dispose();
  }

  isDisposed(): string {
    if (this.builderNode !== null) {
      // Check BuilderNode reference status.
      if (this.builderNode.isDisposed()) {
        return 'builderNode isDisposed is true';
      } else {
        return 'builderNode isDisposed is false';
      }
    }
    return 'builderNode is null';
  }
}

@Entry
@Component
struct Index {
  @State text: string = '';
  private myNodeController: MyNodeController = new MyNodeController();

  build() {
    Column({ space: 4 }) {
      NodeContainer(this.myNodeController)
      Button('BuilderNode dispose')
        .onClick(() => {
          this.myNodeController.disposeBuilderNode();
          this.text = '';
        })
        .width(200)
        .height(50)
      Button('BuilderNode isDisposed')
        .onClick(() => {
          this.text = this.myNodeController.isDisposed();
        })
        .width(200)
        .height(50)
      Text(this.text)
        .fontSize(25)
    }
    .width('100%')
    .height('100%')
  }
}
```

#### Configuring BuilderNode Freeze Inheritance

ArkUI supports [custom component freezing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-custom-components-freeze), which suspends refresh capabilities for inactive components. When frozen, components will not trigger UI re-rendering even if bound state variables change, reducing refresh load in complex UI scenarios.

Since API version 20, a BuilderNode can inherit freeze policies from its parent custom component (the first custom component found when traversing up from the BuilderNode) using the [inheritFreezeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#inheritfreezeoptions20) API. When freeze inheritance is enabled: If the parent component has freezing enabled ([freezeWhenInactive](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-parameter#componentoptions) set to **true**), the BuilderNode will freeze when inactive and thaw when active, and update using cached data upon reactivation.

The BuilderNode has its freeze policy updated only during the tree operations listed below.

| Class | API |
| --- | --- |
| [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) | [appendChild](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#appendchild12), [insertChildAfter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#insertchildafter12), [removeChild](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#removechild12), [clearChildren](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#clearchildren12), [addComponentContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#addcomponentcontent12) |
| [NodeContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontent) | [addFrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontent#addframenode), [removeFrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontent#removeframenode) |
| [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller) | [makeNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller#makenode) |
| [RenderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode) | [appendChild](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode#appendchild), [insertChildAfter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode#insertchildafter), [removeChild](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode#removechild), [clearChildren](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode#clearchildren) |
| [NodeAdapter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#nodeadapter12) | Lazy loading operations using [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-rendering-control-lazyforeach) |

When freeze inheritance is enabled, the BuilderNode's freeze policy stays synchronized with its nearest parent (custom component or BuilderNode).

Frozen BuilderNodes ignore [update](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#update) calls. Requested node updates occur only after thawing.

#### Common BuilderNode Freezing Scenarios (State Management V1)

Starting from API version 20, in state management V1, if a BuilderNode is configured to inherit the freeze policy of its parent custom component (by setting **inheritFreezeOptions** to **true**), and the parent component has freezing enabled (**freezeWhenInactive** set to **true**), the BuilderNode freezes when inactive. Upon becoming active again, it thaws and updates with cached data. The following is an example:

```
import { BuilderNode, FrameNode, NodeController } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { common } from '@kit.AbilityKit';

const PAGE_ONE_INDEX = 1;
const PAGE_TWO_INDEX = 2;

class Params {
  public count: number = 0;

  constructor(count: number) {
    this.count = count;
  }
}

@Builder
function buildText(params: Params) {

  Column() {
    TextBuilder({ message: params.count })
  }
}

class TextNodeController extends NodeController {
  private rootNode: FrameNode | null = null;
  private textNode: BuilderNode<[Params]> | null = null;
  private count: number = 0;

  makeNode(context: UIContext): FrameNode | null {
    this.rootNode = new FrameNode(context);
    this.textNode = new BuilderNode(context, { selfIdealSize: { width: 150, height: 150 } });
    this.textNode.build(wrapBuilder<[Params]>(buildText), new Params(this.count));
    this.textNode.inheritFreezeOptions(true); // Configure the BuilderNode to inherit the freeze policy from its parent component.
    if (this.rootNode !== null) {
      this.rootNode.appendChild(this.textNode.getFrameNode()); // Mount the BuilderNode to the component tree.
    }
    return this.rootNode;
  }

  update(): void {
    if (this.textNode !== null) {
      this.count += 1;
      this.textNode.update(new Params(this.count)); // Update the BuilderNode data, which triggers logs.
    }

  }
}

const textNodeController: TextNodeController = new TextNodeController();

@Entry
@Component
struct MyNavigationTestStack {
  @Provide('pageInfo') pageInfo: NavPathStack = new NavPathStack();
  @State message: number = 0;
  @State logNumber: number = 0;

  @Builder
  PageMap(name: string) {
    if (name === 'pageOne') {
      pageOneStack({ message: this.message, logNumber: this.logNumber })
    } else if (name === 'pageTwo') {
      pageTwoStack({ message: this.message, logNumber: this.logNumber })
    }
  }

  build() {
    Column() {
      Button('update builderNode') // Clicking the button updates BuilderNode.
        .onClick(() => {
          textNodeController.update();
        })
      Navigation(this.pageInfo) {
        Column() {
          Button('Next Page', { stateEffect: true, type: ButtonType.Capsule })
            .width('80%')
            .height(40)
            .margin(20)
            .onClick(() => {
              this.pageInfo.pushPath({ name: 'pageOne' }); // Push the navigation destination page specified by name to the navigation stack.
            })
        }
      }.title('NavIndex')
      .navDestination(this.PageMap)
      .mode(NavigationMode.Stack)
    }
  }
}

@Component
struct pageOneStack {
  @Consume('pageInfo') pageInfo: NavPathStack;
  @State index: number = PAGE_ONE_INDEX;
  @Link message: number;
  @Link logNumber: number;

  build() {
    NavDestination() {
      Column() {
        NavigationContentMsgStack({ message: this.message, index: this.index, logNumber: this.logNumber })
        Button('Next Page', { stateEffect: true, type: ButtonType.Capsule })
          .width('80%')
          .height(40)
          .margin(20)
          .onClick(() => {
            this.pageInfo.pushPathByName('pageTwo', null);
          })
        Button('Back Page', { stateEffect: true, type: ButtonType.Capsule })
          .width('80%')
          .height(40)
          .margin(20)
          .onClick(() => {
            this.pageInfo.pop();
          })
      }.width('100%').height('100%')
    }.title('pageOne')
    .onBackPressed(() => {
      this.pageInfo.pop();
      return true;
    })
  }
}

@Component
struct pageTwoStack {
  @Consume('pageInfo') pageInfo: NavPathStack;
  @State index: number = PAGE_TWO_INDEX;
  @Link message: number;
  @Link logNumber: number;

  build() {
    NavDestination() {
      Column() {
        NavigationContentMsgStack({ message: this.message, index: this.index, logNumber: this.logNumber })
        // Replace $r('app.string.text1') with the actual resource file. In this example, the value in the resource file is "BuilderNode is frozen."
        Text($r('app.string.text1'))
          .fontWeight(FontWeight.Bold)
          .margin({ top: 48, bottom: 48 })
        Button('Back Page', { stateEffect: true, type: ButtonType.Capsule })
          .width('80%')
          .height(40)
          .margin(20)
          .onClick(() => {
            this.pageInfo.pop();
          })
      }.width('100%').height('100%')
    }.title('pageTwo')
    .onBackPressed(() => {
      this.pageInfo.pop();
      return true;
    })
  }
}

@Component({ freezeWhenInactive: true })
  // Enable component freezing when inactive
struct NavigationContentMsgStack {
  @Link message: number;
  @Link index: number;
  @Link logNumber: number;

  build() {
    Column() {
      if (this.index === 1) {
        NodeContainer(textNodeController)
      }
    }
  }
}

@Component({ freezeWhenInactive: true })
  // Enable component freezing when inactive
struct TextBuilder {
  @Prop @Watch('info') message: number = 0;
  private context = this.getUIContext().getHostContext() as common.UIAbilityContext;

  info(): void {
    hilog.info(0xF811, 'testTag', '%{public}s',
      `freeze-test TextBuilder message callback ${this.message}`); // Print logs based on the message content change to determine whether the freeze occurs.
  }

  build() {
    Row() {
      Column() {
        // Configure a resource whose name is 'text2' and value is a non-empty string in the resources\base\element\string.json file.
        Text(this.context.resourceManager.getStringByNameSync('text2') + `${this.message}`)
          .fontWeight(FontWeight.Bold)
          .margin({ top: 48, bottom: 48 })
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/vduFVznTTOC1KggnMqfiLg/en-us_image_0000002800109386.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=66FF36EF4A4AAA4981E7362EF115C2B19DFEA2D9009EBD5006B61AC2159CDD72)

#### Common BuilderNode Freezing Scenarios (State Management V2)

Starting from API version 22, in state management V2, the method to enable BuilderNode freezing is identical to state management V1. When BuilderNode freezing is enabled (by setting [inheritFreezeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#inheritfreezeoptions20) to **true**) and the node inherits an enabled freeze policy from its parent custom component (**freezeWhenInactive** set to **true**), the BuilderNode freezes when inactive. Upon becoming active again, it thaws and updates with cached data. The following example illustrates common BuilderNode freezing scenarios in state management V2.

**Page Routing**

When BuilderNode freezing is enabled ([inheritFreezeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#inheritfreezeoptions20) set to **true**) and the node inherits an enabled freeze policy from its parent custom component (**freezeWhenInactive** set to **true**): If page 1 invokes the **router.pushUrl** API to switch to page 2, page 1 becomes hidden and inactive. In this state, updates to state variables on page 1 do not trigger UI re-renders for page 1. For details, see the following.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/G347nCOtTXaBvLjJs_7XRg/en-us_image_0000002828548617.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=40B0140739339AE5BE0944692760D2ECCC2B9B278C221BDD6549459ABA457D8A)

Sample code for page 1:

```
import { BuilderNode, FrameNode, NodeController } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

const BOOK_INITIAL_NAME = '100';

@ObservedV2
export class Book {
  @Trace public name: string = BOOK_INITIAL_NAME;
  constructor(name: string) {
    this.name = name;
  }
}

@Builder
function buildText(book: Book) {
  Column() {
    BuildNodeChild()
  }
}

class TextNodeController extends NodeController {
  public rootNode: FrameNode | null = null;
  public textNode: BuilderNode<[Book]> | null = null;
  public index: number = 0;
  public name: string = BOOK_INITIAL_NAME;

  makeNode(context: UIContext): FrameNode | null {
    this.rootNode = new FrameNode(context);
    this.textNode = new BuilderNode(context, { selfIdealSize: { width: 150, height: 150 } });
    this.textNode.build(wrapBuilder<[Book]>(buildText), new Book(this.name));
    this.textNode.inheritFreezeOptions(true); // Configure the BuilderNode to inherit the freeze policy from its parent component.
    if (this.rootNode !== null) {
      this.rootNode.appendChild(this.textNode.getFrameNode()); // Mount the BuilderNode to the component tree.
    }
    return this.rootNode;
  }
}

const textNodeController: TextNodeController = new TextNodeController();

@Entry
@ComponentV2({ freezeWhenInactive: true })
export struct Index3 {
  build() {
    Column() {
      NodeContainer(textNodeController)
    }
  }
}

@ComponentV2({ freezeWhenInactive: true })
struct BuildNodeChild {
  @Local bookTest: Book = new Book(`A Midsummer Night's Dream`);

  @Monitor('bookTest.name')
  onMessageChange(monitor: IMonitor) {
    hilog.info(0xF811, 'testTag', '%{public}s',`The book name change from ${monitor.value()?.before} to ${monitor.value()?.now}`);
  }

  build() {
    Column() {
      Text(`Book name is  ${this.bookTest.name}`).fontSize(30)
      Button('change').width('60%').height(40).fontSize(30)
        .onClick(() => {
          this.bookTest.name = 'The Old Man and the Sea';
        })
        .margin(5)
      Button('next').width('60%').height(40).fontSize(30)
        .onClick(() => {
          this.getUIContext().getRouter().pushUrl({ url: 'pages/inheritFreezeRouterPage2' });
          setTimeout(() => {
            this.bookTest = new Book(`Jane Austen's Pride and Prejudice`);
          }, 1000);
        })
    }
  }
}
```

Sample code for page 2 (**Routing2**, the next page of page 1):

```
@Entry
@ComponentV2
struct Page2 {
  build() {
    Column() {
      Text(`This is the page2`).fontSize(25)
      Button('Back')
        .onClick(() => {
          this.getUIContext().getRouter().back();
        })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/S6TsOhRkSNapyPXceqRvGA/en-us_image_0000002828549283.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=71A63EC48A6DB63F85DD633E7DFD74B2FD053A049A5617318C10B77BD17555F6)

In the preceding example:

Click the **change** button on page 1: The **name** property of the **bookTest** variable changes, triggering the **onMessageChange** method registered via @Monitor.

Click the **next** button on page 1 to navigate to page 2, then update the state variable **bookTest** after 1 second. When **bookTest** is updated, page 1 is already in the inactive state, where the @Local decorated state variable **bookTest** does not respond to updates. Therefore, the @Monitor is not called, and no UI re-rendering occurs for nodes bound to this state variable.

**TabContent**

When BuilderNode freezing is enabled ([inheritFreezeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#inheritfreezeoptions20) set to **true**) and the node inherits an enabled freeze policy from its parent custom component (**freezeWhenInactive** set to **true**): Child components of the BuilderNode freeze when inactive and thaw when active.

During initial rendering, only the **TabContent** component that is being displayed is created in the **Tabs** container. The remaining **TabContent** components are created only when the corresponding tab is switched to.

For details, see the following.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/oHsXbyiITAa_CdtpnqZNvQ/en-us_image_0000002828668543.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=58A112FA89053EB3C3B297989A4FB5CD8DA50CF626E5F68939A810CDE50912AE)

```
import { BuilderNode, FrameNode, NodeController } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

class Params {
  message: number = 0;

  constructor( message: number) {
    this.message = message;
  }
}

@Builder
function buildText(params: Params) {
  Column() {
    buildNodeChild({ message: params.message});
  }
}

class TextNodeController extends NodeController {
  private rootNode: FrameNode | null = null;
  private textNode: BuilderNode<[Params]> | null = null;
  private message: number = 0;

  makeNode(context: UIContext): FrameNode | null {
    this.rootNode = new FrameNode(context);
    this.textNode = new BuilderNode(context, { selfIdealSize: { width: 150, height: 150 } });
    this.textNode.build(wrapBuilder<[Params]>(buildText), new Params(this.message));
    this.textNode.inheritFreezeOptions(true); // Configure the BuilderNode to inherit the freeze policy from its parent component.
    if (this.rootNode !== null) {
      this.rootNode.appendChild(this.textNode.getFrameNode()); // Mount the BuilderNode to the component tree.
    }
    return this.rootNode;
  }

  update(): void {
    if (this.textNode !== null) {
      this.message += 1;
      this.textNode.update(new Params(this.message)); // Update the BuilderNode data, which triggers logs.
    }
  }
}

const textNodeController: TextNodeController = new TextNodeController();

@Entry
@ComponentV2
struct TabContentTest {
  @Local message: number = 0;
  @Local index:number = 0;

  build() {
    Row() {
      Column() {
        Button('change message').onClick(() => {
          textNodeController.update();
        })
          .fontSize(25)
          .height(40)

        Tabs() {
          TabContent() {
            Column() {
              FreezeBuildNode({ message: this.message })
              // Replace $r('app.string.text3') with the actual resource file. In this example, the value of this resource file is "BuilderNode is frozen after Tabs traversal:".
              Text($r('app.string.text3'))
                .fontWeight(FontWeight.Bold)
                .margin({ top: 48, bottom: 48 })
                .fontSize(30)
            }
          }.tabBar(`tab`+`${this.index}`)
          TabContent() {
            Column() {
              FreezeBuildNode({ message: this.message })
            }
          }.tabBar(`tab`+`${this.index+1}`)
        }
      }
      .width('100%')
    }
    .height('100%')
  }
}

@ComponentV2({ freezeWhenInactive: true })
struct FreezeBuildNode {
  @Param message: number = 0;
  @Param index: number = 0;
  @Monitor('message') onMessageUpdated(mon: IMonitor) {
    console.info(`FreezeBuildNode message callback func ${this.message}`);
  }
  build() {
    if (this.index === 0) {
      NodeContainer(textNodeController);
    }
  }
}

@ComponentV2 ({ freezeWhenInactive: true }) // Enable freezing for child components under BuilderNode.
struct buildNodeChild {
  @Param message: number = 0;
  @Param index: number = 0;

  @Monitor('message') onMessageUpdated(mon: IMonitor) {
    console.info(`FreezeBuildNode buildNodeChild message callback func ${this.message}`);
  }

  build() {
    Text('message' + `${this.message}`)
      .fontSize(40)
      .fontWeight(FontWeight.Bold)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/kgfNga4MRCifnzFQ0-aRlg/en-us_image_0000002828669209.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AA06F4E8481917C6E9FBB0E391731EC1B2083FAF1E3A8ECC7D9A59DA3EE1412)

In the preceding example:

1. When **change message** is clicked, the **message** property of the **buildNodeChild** child component (under the currently visible BuilderNode) is updated, triggering the **onMessageUpdated** callback registered via @Monitor in the **buildNodeChild** component.
2. When **tab1** in **TabBar** is clicked to navigate to another **TabContent** component, the component switches from inactive to active, triggering the corresponding **onMessageUpdated** callback registered via @Monitor.
3. When **tab0** is clicked to switch back to the first **TabContent**, then to another **TabContent**, and then **change message** is clicked again to modify the value of **message**: **tab0** enters a frozen state, and the **onMessageUpdated** callback registered via @Monitor for **tab0** is not triggered.

**Navigation**

The BuilderNode freezing capability for the **Navigation** component (enabled by setting [inheritFreezeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#inheritfreezeoptions20) to **true**) extends the component freezing mechanism to navigation scenarios. Its core purpose is to optimize the performance of **Navigation** components containing BuilderNodes during page switching or state updates, avoiding redundant calculations and rendering for components in an inactive state. When the **Navigation** page hosting the BuilderNode enters an inactive state (for example, the page is switched to the background, hidden behind a tab page, or obscured by a sidebar), the system marks the page as frozen. In the frozen state, child components of the BuilderNode suspend state updates, event responses, and rendering refreshes. For example, state changes (such as @State and @Prop updates) do not trigger re-rendering, and lifecycle callbacks are temporarily invalidated. By setting [inheritFreezeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#inheritfreezeoptions20) to **true**, the BuilderNode inherits the frozen state of its parent component (such as **Navigation**). This ensures the entire child component tree under the BuilderNode enters a frozen state synchronously, preventing performance overhead caused by partial unfreezing of components.

```
import { BuilderNode, FrameNode, NodeController } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { common } from '@kit.AbilityKit';

const PAGE_ONE_INDEX = 1;
const PAGE_TWO_INDEX = 2;

class Params {
  public count: number = 0;

  constructor(count: number) {
    this.count = count;
  }
}

@Builder
function buildText(params: Params) {

  Column() {
    TextBuilder({ message: params.count });
  }
}

class TextNodeController extends NodeController {
  private rootNode: FrameNode | null = null;
  private textNode: BuilderNode<[Params]> | null = null;
  private count: number = 0;

  makeNode(context: UIContext): FrameNode | null {
    this.rootNode = new FrameNode(context);
    this.textNode = new BuilderNode(context, { selfIdealSize: { width: 150, height: 150 } });
    this.textNode.build(wrapBuilder<[Params]>(buildText), new Params(this.count));
    this.textNode.inheritFreezeOptions(true); // Configure the BuilderNode to inherit the freeze policy from its parent component.
    if (this.rootNode !== null) {
      this.rootNode.appendChild(this.textNode.getFrameNode()); // Mount the BuilderNode to the component tree.
    }
    return this.rootNode;
  }

  update(): void {
    if (this.textNode !== null) {
      this.count += 1;
      this.textNode.update(new Params(this.count)); // Update the BuilderNode data, which triggers logs.
    }
  }
}

const textNodeController: TextNodeController = new TextNodeController();

@Entry
@ComponentV2
struct MyNavigationTestStack {
  @Provider('pageInfo') pageInfo: NavPathStack = new NavPathStack();
  @Local message: number = 0;
  @Local logNumber: number = 0;

  @Builder
  PageMap(name: string) {
    if (name === 'pageOne') {
      PageOneStack({ message: this.message, logNumber: this.logNumber })
    } else if (name === 'pageTwo') {
      PageTwoStack({ message: this.message, logNumber: this.logNumber })
    }
  }

  build() {
    Column() {
      Button('update builderNode') // Clicking the button updates BuilderNode.
        .onClick(() => {
          textNodeController.update();
        })
      Navigation(this.pageInfo) {
        Column() {
          Button('Next Page', { stateEffect: true, type: ButtonType.Capsule })
            .width('80%')
            .height(40)
            .margin(20)
            .onClick(() => {
              this.pageInfo.pushPath({ name: 'pageOne' }); // Push the navigation destination page specified by name to the navigation stack.
            })
        }
      }.title('NavIndex')
      .navDestination(this.PageMap)
      .mode(NavigationMode.Stack)
    }
  }
}

@ComponentV2
struct PageOneStack {
  @Consumer('pageInfo') pageInfo: NavPathStack=new NavPathStack();
  @Local index: number = PAGE_ONE_INDEX;
  @Param @Require  message: number;
  @Param @Require logNumber: number;

  build() {
    NavDestination() {
      Column() {
        NavigationContentMsgStack({ message: this.message, index: this.index, logNumber: this.logNumber })
        Button('Next Page', { stateEffect: true, type: ButtonType.Capsule })
          .width('80%')
          .height(40)
          .margin(20)
          .onClick(() => {
            this.pageInfo.pushPathByName('pageTwo', null);
          })
        Button('Back Page', { stateEffect: true, type: ButtonType.Capsule })
          .width('80%')
          .height(40)
          .margin(20)
          .onClick(() => {
            this.pageInfo.pop();
          })
      }.width('100%').height('100%')
    }.title('pageOne')
    .onBackPressed(() => {
      this.pageInfo.pop();
      return true;
    })
  }
}

@ComponentV2
struct PageTwoStack {
  @Consumer('pageInfo') pageInfo: NavPathStack=new NavPathStack();
  @Local index: number = PAGE_TWO_INDEX;
  @Param @Require message: number;
  @Param @Require logNumber: number;
  private context = this.getUIContext().getHostContext() as common.UIAbilityContext;

  build() {
    NavDestination() {
      Column() {
        NavigationContentMsgStack({ message: this.message, index: this.index, logNumber: this.logNumber })
        // Replace $r('app.string.text1') with the actual resource file. In this example, the value of this resource file is "BuilderNode is frozen".
        Text($r('app.string.text1'))
          .fontWeight(FontWeight.Bold)
          .margin({ top: 48, bottom: 48 })
        Button('Back Page', { stateEffect: true, type: ButtonType.Capsule })
          .width('80%')
          .height(40)
          .margin(20)
          .onClick(() => {
            this.pageInfo.pop();
          })
      }.width('100%').height('100%')
    }.title('pageTwo')
    .onBackPressed(() => {
      this.pageInfo.pop();
      return true;
    })
  }
}

@ComponentV2({ freezeWhenInactive: true }) // Set the freeze policy to freeze when inactive.
struct NavigationContentMsgStack {
  @Param @Require message: number;
  @Param @Require index: number;
  @Param @Require logNumber: number;

  build() {
    Column() {
      if (this.index === 1) {
        NodeContainer(textNodeController);
      }
    }
  }
}

@ComponentV2({ freezeWhenInactive: true }) // Set the freeze policy to freeze when inactive.
struct TextBuilder {
  private context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  @Param message: number = 0;

  @Monitor('message')
  info() {
    console.info(` freeze-test TextBuilder message callback ${this.message}`); // Print logs based on the message content change to determine whether the freeze occurs.
  }
  build() {
    Row() {
      Column() {
        // Configure a resource with the name 'text2' in the resources\base\element\string.json file. In this example, the value of this resource is "Text update count: ".
        Text(this.context.resourceManager.getStringByNameSync('text2') + `${this.message}`)
          .fontWeight(FontWeight.Bold)
          .margin({ top: 48, bottom: 48 })
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/HFjv8ezpR3KoCtdDkKntgA/en-us_image_0000002800269326.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F404FF02F3C7E463B9A7C6C147B1138126EBB5F4EFD1602314D32229D0D3DC8)

In the preceding example:

1. On the **Pageone** page, clicking **update builderNode** changes the value of **message**, triggering the **info** method registered via @Monitor in the **TextBuilder** child component under the currently visible BuilderNode.
2. Clicking **Next Page** navigates to **PageTwo**. When the **update builderNode** button is clicked, because the page is in a frozen state, the **info** method registered via @Monitor is not triggered.
3. Clicking **Back Page** reactivates **PageOne**. Because the **message** value was updated while PageTwo was visible, the **info** method registered via @Monitor is triggered.

**Repeat**

The BuilderNode freezing capability for the **Repeat** component (enabled by setting [inheritFreezeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#inheritfreezeoptions20) of BuilderNode to **true**) is a scenario-specific implementation of the component freezing mechanism for cyclic list use cases. Its core goal is to optimize performance for repeatedly generated child components in an inactive state within a list, reducing unnecessary resource overhead. When a child component generated by the BuilderNode enters an inactive state (for example, a list item is scrolled off-screen, the parent component is frozen, or the entire list is invisible), the system marks the BuilderNode and its child component tree as frozen. In the frozen state, the list item associated with the BuilderNode suspends the following to avoid invalid background computations: state updates (for example, @Local or @Param state changes do not trigger re-rendering), event responses (for example, click and swipe events are invalidated), and lifecycle callbacks. By setting [inheritFreezeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#inheritfreezeoptions20) to **true**, the BuilderNode inherits the frozen state of its parent **Repeat** component. This ensures all cyclically generated child components adhere to the freezing rules consistently, preventing performance overhead caused by partial unfreezing of components.

```
import { BuilderNode, FrameNode, NodeController, UIContext } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

// Define a Parameter class for passing data.
@ObservedV2
class Params {
  // Singleton pattern to ensure that there is only one Params instance.
  static singleton_: Params;

  // Method for obtaining the Params instance.
  static instance() {
    if (!Params.singleton_) {
      Params.singleton_ = new Params('');
    }
    return Params.singleton_;
  }

  // Decorate the message and bgColor properties with @Trace so that their changes are observable.
  @Trace message: string = '';
  @Trace bgColor: Color = Color.Pink;
  index: number = 0;

  constructor( message: string) {
    this.message = message;
  }
}

@Builder
function buildText(params: Params) {
  Column() {
    BuildNodeChild({ message: params.message });
  }
}

class TextNodeController extends NodeController {
  private textNode: BuilderNode<[Params]> | null = null;
  private message: string = '';
  // The constructor receives a message parameter.
  constructor(message: string){
    super();
    this.message = message;
  }
  // Create and return a FrameNode.
  makeNode(context: UIContext): FrameNode | null {
    this.textNode = new BuilderNode(context);
    this.textNode.build(wrapBuilder<[Params]>(buildText), new Params(this.message));
    this.textNode.inheritFreezeOptions(true); // BuilderNode freezing is enabled.
    return this.textNode.getFrameNode();
  }
}

@Entry
@ComponentV2
export struct RepeatVirtualScrollFreeze {
  @Local simpleList: Array<string> = [];
  storage: Params = Params.instance();

  aboutToAppear(): void {
    for (let i = 0; i < 7; i++) {
      this.simpleList.push(`item${i}`);
    }
  }

  build() {
    Column() {
      Button('Reduce length to 5').width('60%').height(40).fontSize(25)
        .onClick(() => {
          this.simpleList = this.simpleList.slice(0, 5);
        })
        .margin(5)
      Button('Change bgColor').width('60%').height(40).fontSize(25)
        .onClick(() => {
          this.storage.bgColor = this.storage.bgColor == Color.Pink ? Color.Yellow : Color.Pink;
        })

      List() {
        Repeat(this.simpleList)
          .each((obj: RepeatItem<string>) => {
          })
          .virtualScroll({ totalCount: this.simpleList.length })
          .templateId(() => 'a')
          .template('a', (ri) => {
            FreezeBuildNode({
              message: ri.item,
              bgColor: this.storage.bgColor
            })
          }, { cachedCount: 2 })
      }
      .cachedCount(0)
      .margin({top: 12, left: 180 })
    }
    .height('80%')
    .justifyContent(FlexAlign.Center)
    .margin({ top: 5 })
  }
}

// Enable component freezing.
@ComponentV2({ freezeWhenInactive: true })
struct FreezeBuildNode {
  storage: Params = Params.instance();
  @Param @Require message: string;
  @Param @Require bgColor: Color;
  @Monitor('storage.bgColor')
  onBgColorChange(monitor: IMonitor) {
    // When the value of bgColor changes, the components in the cache pool are not re-rendered, so no log is printed.
    console.info(`repeat---bgColor change from ${monitor.value()?.before} to ${monitor.value()?.now}`);
  }
  build() {
    NodeContainer(new TextNodeController(this.message))
  }
}

@ComponentV2({ freezeWhenInactive: true })
struct BuildNodeChild {
  // Use the Params instance as the storage property.
  storage: Params = Params.instance();
  @Param message: string = '';

  // Listen for the change of storage.bgColor using the @Monitor decorator.
  @Monitor('storage.bgColor')
  onBgColorChange(monitor: IMonitor) {
    hilog.info(0xF811, 'testTag', '%{public}s',`FreezeBuildNode buildNodeChild bgColor change from ${monitor.value()?.before} to ${monitor.value()?.now}`);
  }

  build() {
    Text(`[a]: ${this.message}`)
      .fontSize(25)
      .backgroundColor(this.storage.bgColor)
      .margin(2)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/w1XbrTLSRRONZ3mZOfFmhQ/en-us_image_0000002800109388.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=6451E09C138976A7A70B9DC619161DC1416F92C4ACDA9774505CD65FAF40DE84)

In the preceding example:

After **Reduce length to 5** is clicked, the two removed components enter the cache pool of **Repeat**. Then, clicking **Change bgColor** changes the value of **bgColor**, triggering component re-rendering.

When component freezing (**freezeWhenInactive: true**) and BuilderNode freezing ([inheritFreezeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#inheritfreezeoptions20): true) are enabled: Only the **onMessageChange** method decorated with @Monitor in the remaining active nodes is triggered. For example, the five nodes visible on the screen are updated (five log entries from the BuilderNode's @Monitor decorated child component are printed), while nodes in the cache pool are not updated.

**Mixed Use of Repeat and TabContent**

When freezing is enabled for a BuilderNode (by setting [inheritFreezeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#inheritfreezeoptions20) to **true**), the BuilderNode can be used in combination with components like **Repeat** and **TabContent**. See the example below:

```
import { BuilderNode, FrameNode, NodeController, UIContext } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

// Define a Parameter class for passing data.
@ObservedV2
class Params {
  // Singleton pattern to ensure that there is only one Params instance.
  static singleton_: Params;

  // Method for obtaining the Params instance.
  static instance() {
    if (!Params.singleton_) {
      Params.singleton_ = new Params(0);
    }
    return Params.singleton_;
  }

  // Decorate the message property with @Trace so that its changes are observable.
  @Trace message: string = "Hello";
  index: number = 0;

  constructor(index: number) {
    this.index = index;
  }
}

// Define a buildNodeChild component.
@ComponentV2 ({ freezeWhenInactive: true }) // Enable freezing for child components under BuilderNode.
struct buildNodeChild {
  // Use the Params instance as the storage property.
  storage: Params = Params.instance();
  @Param index: number = 0;

  // Listen for the change of storage.message using the @Monitor decorator.
  @Monitor("storage.message")
  onMessageChange(monitor: IMonitor) {
    console.info(`FreezeBuildNode buildNodeChild message callback func ${this.storage.message}, index:${this.index}`);
  }

  build() {
    Text(`buildNode Child message: ` +`\n` + `${this.storage.message}`).fontSize(30)
  }
}

// Define a buildText function.
@Builder
function buildText(params: Params) {
  Column() {
    buildNodeChild({ index: params.index })
  }
}

class TextNodeController extends NodeController {
  private textNode: BuilderNode<[Params]> | null = null;
  private index: number = 0;

  // The constructor receives an index parameter.
  constructor(index: number) {
    super();
    this.index = index;
  }

  // Create and return a FrameNode.
  makeNode(context: UIContext): FrameNode | null {
    this.textNode = new BuilderNode(context);
    this.textNode.build(wrapBuilder<[Params]>(buildText), new Params(this.index));
    this.textNode.inheritFreezeOptions(true); // BuilderNode freezing is enabled.
    return this.textNode.getFrameNode();
  }
}

// Define an Index component.
@Entry
@ComponentV2
export struct RepeatTab {
  // Use the Params instance as the storage property.
  storage: Params = Params.instance();
  private data: number[] = [0, 1];

  build() {
    Row() {
      Column() {
        Button("change").width('80%').height(40).fontSize(30)
          .onClick(() => {
            this.storage.message += 'a';
          })

        Tabs() {
          // Use Repeat to repeatedly render the TabContent component.
          Repeat<number>(this.data)
            .each((obj: RepeatItem<number>) => {
              TabContent() {
                FreezeBuildNode({ index: obj.item })
                  .margin({ top:20,bottom:5,left:5,right:5 })
              }.tabBar(`tab${obj.item}`)
            })
            .key((item: number) => item.toString())
        }
      }
    }
    .width('100%')
    .height('100%')
  }
}

// Define a FreezeBuildNode component.
@ComponentV2({ freezeWhenInactive: true })
struct FreezeBuildNode {
  // Use the Params instance as the storage property.
  storage: Params = Params.instance();
  @Param index: number = 0;

  // Listen for the change of storage.message using the @Monitor decorator.
  @Monitor("storage.message")
  onMessageChange(monitor: IMonitor) {
    console.info(`FreezeBuildNode message callback func ${this.storage.message}, index: ${this.index}`);
  }

  build() {
    NodeContainer(new TextNodeController(this.index))
      .width('100%')
      .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/-Sr5dYAaRY6_6xMZZIHsqQ/en-us_image_0000002828549285.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=9328795B8E627DEC070BA1B4D7AB0010962D5DAF0EA8F9A28D1979D835EC5D53)

In the preceding example:

1. When **change** is clicked, the value of the **message** property changes, triggering the **onMessageChange** callback registered via @Monitor in the **buildNodeChild** component under the currently visible BuilderNode.
2. When **tab1** is clicked to navigate to another **TabContent** component, the component switches from inactive to active, triggering the corresponding **onMessageChange** callback registered via @Monitor in the **buildNodeChild** component under the currently visible BuilderNode.
3. When **change** is clicked again, the value of **message** changes, triggering only the **onMessageChange** callback registered via @Monitor in the **TabContent** component being displayed. Other inactive **TabContent** components do not trigger @Monitor decorated callbacks.

#### Configuring the BuilderNode for Cross-Boundary @Provide-@Consume Communication (State Management V1)

Since API version 20, the BuilderNode supports cross-boundary state sharing between [@Consume](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-provide-and-consume) and [@Provide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-provide-and-consume) through the **BuildOptions** configuration. This feature enables seamless data flow from the host pages into BuilderNode's internal custom components.

For details, see [Example 5: Configuring the BuilderNode for Cross-Boundary @Provide-@Consume Communication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#example-5-configuring-the-buildernode-for-cross-boundary-provide-consume-communication).

#### Configuring the BuilderNode for Cross-Boundary @Provider-@Consumer Communication (State Management V2)

Since API version 23, the **BuilderNode** supports cross-boundary state sharing between [@Consumer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer) and [@Provider](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer) through the **BuildOptions** configuration. This feature enables seamless data flow from the host pages into BuilderNode's internal custom components.

For details, see [Example 6: Configuring the BuilderNode for Cross-Boundary @Provider-@Consumer Communication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#example-6-configuring-the-buildernode-for-cross-boundary-provider-consumer-communication).

#### Implementing Page Pre-Rendering with BuilderNode and Web Components

Pre-rendering is particularly suitable for scenarios such as web page initialization and navigation transitions. By integrating with BuilderNode, **Web** components can be pre-rendered offline in advance. These components are not mounted to the page immediately, but rather dynamically attached and displayed through **NodeController** when needed. This approach significantly enhances page transition smoothness and improves user experience.

The **ohos.permission.INTERNET** permission is required for accessing online web pages. For details about how to apply for a permission, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

1. Create a host ability and a **Web** component.
  ```
  import { AbilityConstant, ConfigurationConstant, UIAbility, Want } from '@kit.AbilityKit';
  import { createNWeb } from '../Common/CommonIndex';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { window } from '@kit.ArkUI';
  
  const DOMAIN = 0x0000;
  
  export default class EntryAbility extends UIAbility {
    // ···
  
    onWindowStageCreate(windowStage: window.WindowStage): void {
      // Main window is created, set main page for this ability
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
  
      windowStage.loadContent('pages/Index', (err) => {
        createNWeb('https://www.example.com', windowStage.getMainWindowSync().getUIContext());
        if (err.code) {
          hilog.error(DOMAIN, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err));
          return;
        }
        hilog.info(DOMAIN, 'testTag', 'Succeeded in loading the content.');
      });
    }
  
    // ···
  }
  ```
2. Create a NodeContainer and the corresponding NodeController for background rendering.
  ```
  import { UIContext, NodeController, BuilderNode, Size, FrameNode } from '@kit.ArkUI';
  import { webview } from '@kit.ArkWeb';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  // @Builder content for dynamic component content
  // Data class for input parameters
  class Data {
    public url: string = 'https://www.example.com';
    public controller: WebviewController = new webview.WebviewController();
  }
  
  // Use the Boolean variable shouldInactive to stop rendering after the web page is pre-rendered in the background.
  let shouldInactive: boolean = true;
  
  @Builder
  function webBuilder(data: Data) {
    Column() {
      Web({ src: data.url, controller: data.controller })
        .onPageBegin(() => {
          // Call onActive to enable rendering.
          data.controller.onActive();
        })
        .onFirstMeaningfulPaint(() => {
          if (!shouldInactive) {
            return;
          }
          // Triggered when the pre-rendering is complete to stop rendering.
          data.controller.onInactive();
          shouldInactive = false;
        })
        .width('100%')
        .height('100%')
    }
  }
  
  let wrap = wrapBuilder<Data[]>(webBuilder);
  
  // The NodeController instance must be used with a NodeContainer for controlling and feeding back the behavior of the nodes in the NodeContainer.
  export class MyNodeController2 extends NodeController {
    private rootnode: BuilderNode<Data[]> | null = null;
  
    // This function must be overridden, which is used to construct the number of nodes, return the nodes, and attach them to NodeContainer.
    // Called when the corresponding NodeContainer is created or called by the rebuild method.
    makeNode(uiContext: UIContext): FrameNode | null {
      hilog.info(0xF811, 'testTag', '%{public}s', ' uicontext is undefined :' + (uiContext === undefined));
      if (this.rootnode != null) {
        // Return the FrameNode object.
        return this.rootnode.getFrameNode();
      }
      // Return null to detach the dynamic component from the bound node.
      return null;
    }
  
    // Called when the layout size changes.
    aboutToResize(size: Size) {
      hilog.info(0xF811, 'testTag', '%{public}s', 'aboutToResize width : ' + size.width + ' height : ' + size.height);
    }
  
    // Called when the NodeContainer bound to the controller is about to appear.
    aboutToAppear() {
      hilog.info(0xF811, 'testTag', '%{public}s', 'aboutToAppear');
      // Keep rendering active when the page is brought to the foreground.
      shouldInactive = false;
    }
  
    // Called when the NodeContainer bound to the controller is about to disappear.
    aboutToDisappear() {
      hilog.info(0xF811, 'testTag', '%{public}s', 'aboutToDisappear');
    }
  
    // This function is a custom function and can be used for initialization.
    // Initialize the BuilderNode through UIContext, and then initialize the content in @Builder through the build API in BuilderNode.
    initWeb(url: string, uiContext: UIContext, control: WebviewController) {
      if (this.rootnode != null) {
        return;
      }
      // Create a node, during which the UIContext should be passed.
      this.rootnode = new BuilderNode(uiContext);
      // Create a dynamic Web component.
      this.rootnode.build(wrap, { url: url, controller: control });
    }
  }
  
  // Create a Map to store the required NodeController instance.
  let nodeMap: Map<string, MyNodeController2 | undefined> = new Map();
  // Create a Map to store the required WebViewController instance.
  let controllerMap: Map<string, WebviewController | undefined> = new Map();
  
  // UIContext is required for initialization and needs to be obtained from the ability.
  export const createNWeb = (url: string, uiContext: UIContext) => {
    // Create a NodeController instance.
    let baseNode = new MyNodeController2();
    let controller = new webview.WebviewController();
    // Initialize the custom Web component.
    baseNode.initWeb(url, uiContext, controller);
    controllerMap.set(url, controller);
    nodeMap.set(url, baseNode);
  };
  
  // Customize the API for obtaining the NodeController instance.
  export const getNWeb = (url: string): MyNodeController2 | undefined => {
    return nodeMap.get(url);
  };
  ```
3. Display the pre-rendered page through **NodeContainer**.
  ```
  // Page component using NodeController
  // pages/ArkWebPage.ets
  import { createNWeb, getNWeb } from '../Common/CommonIndex';
  
  @Entry
  @Component
  struct Index {
    build() {
      Row() {
        Column() {
          // NodeContainer is used to bind to the NodeController. A rebuild call triggers makeNode.
          // The Page page is bound to the NodeController through the NodeContainer API to display the dynamic component.
          NodeContainer(getNWeb('https://www.example.com'))
            .height('90%')
            .width('100%')
            .id('ArkWebPage')
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
