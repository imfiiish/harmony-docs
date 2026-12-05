---
title: "Custom Node Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-node
fileName: arkts-user-defined-node
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Customization Capabilities > Custom Nodes"
updated: "2026-12-02 11:51:25"
---
# Custom Node Overview

Custom nodes in the ArkUI framework are node objects that provide basic capabilities of underlying entity nodes through APIs, and can be mixed and displayed with built-in components. The attachment and display of custom nodes depend on [custom placeholder nodes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-place-holder). There are three types of custom nodes: [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode), [RenderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-rendernode), and [BuilderNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-buildernode). The FrameNode represents a single custom component node, the RenderNode represents a streamlined render node, and the BuilderNode provides the capability to create and update built-in components and component trees.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/NHXAmV-XTGKlFbdHKgJFiA/en-us_image_0000002800109374.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=819FF6FD2653620A91679D5EF2E451ADE3B5DCBC84667836AC1333D92315E660)

#### Basic Concepts

- System component: A component is an essential element of the UI that defines the style on the interface. Components directly provided by ArkUI are called [system components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-development-overview).
- Entity node: underlying node in the component tree managed by the system. They handle attribute settings, lifecycle management, and other component logic. Custom nodes you obtain or create in TypeScript are essentially frontend objects that hold references to the corresponding entity nodes.
- Custom node: A node created imperatively using the APIs provided by ArkUI. This includes custom component nodes (FrameNode), custom render nodes (RenderNode), and custom declarative nodes (BuilderNode).

#### Constraints

- **Unique parent node**: When using custom node capabilities, you must ensure that a node has exactly one parent at any given time. If the same node exists as a child of different nodes, issues such as abnormal event response, abnormal content display, abnormal position display, and stability problems may occur.
- **Avoid mesh or circular structures**: When using custom node capabilities, do not mount the node tree into a mesh or circular structure. For example, mutual references between parent and child nodes will cause the node tree to become circular, and a child node with multiple parent nodes will cause the node tree to become a mesh.

#### Custom Placeholder Nodes

Custom placeholder nodes, acting as built-in components, provide anchors for custom nodes in the built-in component tree, thereby allowing for a mixed display of custom nodes and built-in components.

#### Custom Component Node (FrameNode)

FrameNode represents the entity node of a component, with two main capabilities:

- Fully custom node: Provides complete customization capabilities, including custom measurement, layout, and drawing, and supports dynamic addition and removal of nodes, setting of universal attributes, and setting of event callbacks. This is suitable for scenarios where no built-in rendering engine is used and the system's layout, event, animation, and rendering capabilities are required. Nodes created through the FrameNode [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#constructor) or through the node creation methods of [typeNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#typenode12) (for example, [createNode('Text')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#createnodetext12), [createNode('Column')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#createnodecolumn12), [createNode('Row')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#createnoderow12)) are fully custom nodes.
- Built-in component proxy node: provides proxy capabilities for built-in components, enabling traversal of the node tree. By using FrameNodes within the component tree, you can navigate the entire tree and access component information or register additional event listeners. This is useful for combining seamless listening APIs to implement services such as tracking, advertising SDKs, and mid-end DFX. FrameNode objects returned through FrameNode query APIs (such as [getChild](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getchild12), [getParent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getparent12), [getNextSibling](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getnextsibling12), and [getAttachedFrameNodeById](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getattachedframenodebyid12)) are classified as built-in component proxy nodes if they are not fully custom nodes.

#### Custom Render Node (RenderNode)

The RenderNode, as a lightweight rendering node, only provides capabilities for setting rendering-related properties, custom drawing content, and node operations. It is suitable for custom scenarios that rely solely on the system's rendering and animation capabilities.

#### Custom Declarative Node (BuilderNode)

The BuilderNode uses a stateless UI method, the [global custom builder function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder#global-custom-builder-function), which is decorated by @Builder, to generate a component tree where the nodes are built-in components. It is suitable for scenarios where a specific built-in component tree needs to be created based on the system capabilities for a mixed display with other custom nodes. Compared to built-in components, the BuilderNode offers the advantage of pre-creation and enables the control over the initiation of the creation process. Because it holds the actual node objects, the BuilderNode facilitates the synchronous reuse of nodes, and by combining with placeholder nodes, it can leverage FrameNodes and RenderNodes for display positioning.

#### Setting Custom Node Cross-Language Attributes

ArkUI supports creating imperative nodes using the ArkTS language on the frontend, that is, FrameNodes. It also allows for creating imperative nodes using the C language on the native side, and both types of nodes can be used together to build pages. For this scenario, ArkUI provides cross-language attribute setting for imperative nodes, meaning nodes created with ArkTS can have their attributes set on the native side, and nodes created in C can have their attributes set in ArkTS.

#### Dynamic Component Creation

In the ArkUI declarative development paradigm, common components need to be statically declared and built within the **build** method. The build logic is executed uniformly during page rendering, which cannot meet the requirements of flexible development scenarios such as on-demand generation at runtime, dynamic addition and deletion of components, pre-creation and reuse of components, and layout delivered from the server. To address this, ArkUI provides the dynamic component creation capability. Leveraging the underlying node and container capabilities such as **FrameNode**, **BuilderNode**, **NodeController**, and **NodeContainer**, components can be created, configured, laid out, bound to events, added, deleted, replaced, and partially updated in imperative mode at runtime.
