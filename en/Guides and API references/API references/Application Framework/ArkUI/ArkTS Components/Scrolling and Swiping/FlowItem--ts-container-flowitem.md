---
title: "FlowItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flowitem
fileName: ts-container-flowitem
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Scrolling and Swiping"
updated: "2026-12-02 11:58:14"
---
# FlowItem

**FlowItem** is a child component of the [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) container and is used to display specific items in the container layout.

- This component is supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- This component can be used only as a child of WaterFlow.
- In the swiping scenario, the FlowItem component and its child components are frequently created and destroyed. You are advised to encapsulate components in the FlowItem component into custom components and decorating them with the @Reusable decorator, making the components reusable and reducing the overhead of repeatedly creating and destroying nodes in the ArkUI framework. For best practices, see Reusing Components.

#### Child Components

This component supports only one child component.

#### APIs

FlowItem()

Creates a child component in the **WaterFlow** layout.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Attributes

None

#### Example

See [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#examples).
