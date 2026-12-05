---
title: "MenuItemGroup"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitemgroup
fileName: ts-basic-components-menuitemgroup
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Menu"
updated: "2026-12-02 11:56:49"
---
# MenuItemGroup

The **MenuItemGroup** component represents a group of menu items.

This component is supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Child Components

This component contains the [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem) child component.

#### APIs

MenuItemGroup(value?: MenuItemGroupOptions)

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [MenuItemGroupOptions](#menuitemgroupoptions) | No | Header and footer of the menu item group. |

#### MenuItemGroupOptions

Describes the header and footer of the menu item group.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| header | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) \| [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Header of the menu item group. |
| footer | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) \| [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Footer of the menu item group. |

#### Sample

For details, see [Example in Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu#example).
