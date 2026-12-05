---
title: "XComponentNode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-xcomponentnode
fileName: js-apis-arkui-xcomponentnode
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > Deprecated APIs"
updated: "2026-12-02 11:57:41"
---
# XComponentNode

The **XComponentNode** module provides APIs for the XComponentNode, which represents an [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) in the component tree. You can write [EGL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/egl)/[OpenGL ES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/opengles) and media data and display it on the **XComponent**, whose rendering type can be dynamically modified.

- The APIs of this module are deprecated since API version 12. You are advised to use the APIs of the **typeNode** module in the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#xcomponent12) type instead.
- The APIs of this module can be used only in the stage model.
- The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- **XComponentNode** is not available in DevEco Studio Previewer.

#### Modules to Import

```
import { XComponentNode } from "@kit.ArkUI";
```

#### XComponentNode(deprecated)

#### constructor(deprecated)

constructor(uiContext: UIContext, options: RenderOptions, id: string, type: XComponentType, libraryName?: string)

Constructor used to create an XComponentNode.

This API is supported since API version 11 and deprecated since API version 12. You are advised to use [createNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#createnodexcomponent12) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uiContext | [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) | Yes | UI context. For details about how to obtain it, see [Obtaining UI Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-node#obtaining-ui-context). |
| options | [RenderOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#renderoptions) | Yes | Parameters for creating an XComponentNode. |
| id | string | Yes | Unique ID of the **XComponent**. The value can contain a maximum of 128 characters. For details, see [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent). |
| type | [XComponentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#xcomponenttype10) | Yes | Type of the **XComponent**. For details, see [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent). |
| libraryName | string | No | Name of the dynamic library generated during compilation at the native layer. For details, see [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent). |

You need to explicitly specify **selfIdealSize** in [RenderOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#renderoptions). Otherwise, the XComponentNode's content size is empty, resulting in no content being displayed.

#### onCreate(deprecated)

onCreate(event?: Object): void

Called when the XComponentNode loading is complete.

This API is supported since API version 11 and deprecated since API version 12. You are advised to use [onLoad](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#onload) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | Object | No | Context of the **XComponent** object. The APIs contained in the context are defined at the C++ layer by developers. |

#### onDestroy(deprecated)

onDestroy(): void

Called when the XComponentNode is destroyed.

This API is supported since API version 11 and deprecated since API version 12. You are advised to use [onDestroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#ondestroy) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### changeRenderType(deprecated)

changeRenderType(type: NodeRenderType): boolean

Changes the rendering type of the XComponentNode.

This API is supported since API version 11 and deprecated since API version 12. You are advised to use [appendChild](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#appendchild12) instead.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [NodeRenderType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode#noderendertype) | Yes | Target rendering type. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether the rendering type is changed successfully. **true**: The rendering type is changed successfully. **false**: The rendering type fails to be changed. |

#### Example

```
import { NodeController, FrameNode, XComponentNode, NodeRenderType, UIContext} from '@kit.ArkUI'

class XComponentNodeController extends NodeController {
  private xComponentNode: MyXComponentNode | null = null;
  private soName: string = "tetrahedron_napi" // This .so file is written and generated by you using the Node-API.

  constructor() {
    super();
  }

  makeNode(context: UIContext): FrameNode | null {
    this.xComponentNode = new MyXComponentNode(context, {
      selfIdealSize: { width: 200, height: 200 }
    }, "xComponentId", XComponentType.SURFACE, this.soName);
    return this.xComponentNode;
  }

  changeRenderType(renderType: NodeRenderType): void {
    if (this.xComponentNode) {
      this.xComponentNode.changeRenderType(renderType);
    }
  }
}

class MyXComponentNode extends XComponentNode {
  onCreate(event: Object) {
    // do something when XComponentNode has created
  }

  onDestroy() {
    // do something when XComponentNode is destroying
  }
}

@Entry
@Component
struct Index {
  build() {
    Row() {
      Column() {
        NodeContainer(new XComponentNodeController())
      }
      .width('100%')
      .height('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/8u5S_AO3S9eiK1XfJq1UvQ/en-us_image_0000002828670737.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAB0414E01E5E8635D560A11EB9224D55FDB654B4074D24455D46B15C6E61660)
