---
title: "ToolBarItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toolbaritem
fileName: ts-basic-components-toolbaritem
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Navigation and Switching"
updated: "2026-12-02 11:57:42"
---
# ToolBarItem

You can use the **ToolBarItem** component to add toolbar items to the title bar using the [toolbar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-toolbar#toolbar) universal attribute.

This component is supported since API version 20. Updates will be marked with a superscript to indicate their earliest API version.

This component is typically used with the [toolbar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-toolbar#toolbar) universal attribute.

#### Child Components

This component can contain a single child component.

#### APIs

#### ToolBarItem

ToolBarItem(options?: ToolBarItemOptions)

Creates a toolbar item at the beginning of the corresponding column in the title bar by default. The column position is determined by the component's [toolbar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-toolbar#toolbar) attribute configuration.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ToolBarItemOptions](#toolbaritemoptions) | No | Optional parameters for **ToolBarItem**, including the **placement** parameter of the [ToolBarItemPlacement](#toolbaritemplacement) type. Default value: **placement: ToolBarItemPlacement.TOP_BAR_LEADING** |

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are not supported.

#### ToolBarItemOptions

Provides optional parameters for **ToolBarItem** configuration.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| placement | [ToolBarItemPlacement](#toolbaritemplacement) | No | Yes | Placement position of the toolbar item. Default value: **ToolBarItemPlacement.TOP_BAR_LEADING**. **ToolBarItemPlacement.TOP_BAR_LEADING**: places the item at the start of the top bar. **ToolBarItemPlacement.TOP_BAR_TRAILING**: places the item at the end of the top bar. |

#### ToolBarItemPlacement

Enumerates the placement options for toolbar items in the title bar.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| TOP_BAR_LEADING | 0 | Places the item at the start of the top bar. |
| TOP_BAR_TRAILING | 1 | Places the item at the end of the top bar. |

#### Example

See [toolbar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-toolbar#example).
