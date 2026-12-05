---
title: "@ohos.arkui.node (Custom Node)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-node
fileName: js-apis-arkui-node
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:57:45"
---
# @ohos.arkui.node (Custom Node)

The **Node** module provides level-2 module APIs of custom nodes to export and use. Custom nodes allow you to flexibly create, mount, and manage component tree nodes, and are used in scenarios where UI components need to be dynamically built, reused, and extended.

- The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.
- Custom nodes are not available in DevEco Studio Previewer.

#### BuilderNode

The [BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode) module provides APIs for creating a BuilderNode – a custom node that can be used to mount built-in components. It is used in scenarios where system components need to be embedded and reused in custom nodes. Avoid mounting a BuilderNode as a child node to other custom nodes.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### FrameNode

The [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) module provides APIs for a FrameNode, which represents an entity node in the component tree. It is used in scenarios where entity nodes in component trees need to be directly operated and managed. A [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller) can be mounted to [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) through the FrameNode held by a [BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode), and a [RenderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode) can be obtained through the FrameNode and mounted to another FrameNode.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### NodeController

The [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller) module provides APIs for managing custom nodes, such as creating, showing, and updating custom nodes, and APIs for mounting custom nodes to a [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer) component. It is used in scenarios where the lifecycle and display states of custom nodes need to be dynamically managed.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Graphics

The [Graphics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics) module provides APIs for defining attributes of a custom node, including the graphical appearance and rendering. It is used in scenarios where fine-grained control over node rendering effects is required.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### RenderNode

The [RenderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode) module provides APIs for creating a RenderNode in custom drawing settings. It is used in scenarios where graphical content (such as custom charts, game graphics, and hand-drawn animations) needs to be self-drawn.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### XComponentNode

The [XComponentNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-xcomponentnode) module provides APIs for a XComponentNode, which represents an **XComponent** component in a component tree. You can write EGL/OpenGL ES and media data and display it on the XComponent, whose rendering type can be dynamically modified. It is used in scenarios where graphics rendering or media data processing needs to be embedded in custom nodes.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Obtaining UI Context

1. Call [getUIContext()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getuicontext10) in **ohos.window** to obtain the **UIContext** instance.
2. Call the built-in method [getUIContext()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-api#getuicontext) of the custom component to obtain the **UIContext** instance.
3. Use the input parameter of the [makeNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller#makenode) callback of [NodeController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-nodecontroller) to obtain the **UIContext** instance.
