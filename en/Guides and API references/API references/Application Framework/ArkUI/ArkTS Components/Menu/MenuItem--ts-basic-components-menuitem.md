---
title: "MenuItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem
fileName: ts-basic-components-menuitem
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Menu"
updated: "2026-12-02 11:56:29"
---
# MenuItem

The **MenuItem** component represents an item in a menu.

This component is supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Child Components

Not supported

#### APIs

MenuItem(value?: MenuItemOptions | CustomBuilder)

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [MenuItemOptions](#menuitemoptions) \| [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Information about the menu item. |

#### MenuItemOptions

Provides information about the menu item.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| startIcon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Start icon of the menu item. Symbol icons are not supported. If a symbol icon is used, **symbolStartIcon** must be used. **Atomic service API**: This API can be used in atomic services since API version 11. |
| content | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Content of the menu item. **Atomic service API**: This API can be used in atomic services since API version 11. |
| endIcon | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | End icon of the menu item. Symbol icons are not supported. If the symbol icon is used, **symbolEndIcon** must be used. **Atomic service API**: This API can be used in atomic services since API version 11. |
| labelInfo | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Label information at the end of the menu item, such as shortcut keys like Ctrl+C. **Atomic service API**: This API can be used in atomic services since API version 11. |
| builder | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Builder for a level-2 menu. **Atomic service API**: This API can be used in atomic services since API version 11. |
| symbolStartIcon12+ | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier) | No | Yes | Symbol icon at the start of a menu item. When this parameter is set, the icon set through **startIcon** is not displayed. **Atomic service API**: This API can be used in atomic services since API version 12. |
| symbolEndIcon12+ | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier) | No | Yes | Symbol icon at the end of a menu item. When this parameter is set, the icon set through **endIcon** is not displayed. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### selected

selected(value: boolean)

Sets whether the menu item is selected.

Since API version 10, this parameter supports two-way binding through [$$](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-two-way-sync).

Since API version 18, this parameter supports two-way binding through [!!](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-binding#two-way-binding-between-built-in-component-parameters).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether the menu item is selected. **true**: The menu item is selected. **false**: The menu item is not selected. Default value: **false**. |

#### selectIcon

selectIcon(value: boolean | ResourceStr | SymbolGlyphModifier)

Sets whether to display the selected icon when the menu item is selected.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean \| [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr)10+\| [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-symbolglyphmodifier)12+ | Yes | Whether to display the selected icon when the menu item is selected. **true**: Display the default check mark icon. **false**: Hide the selected state icon. **ResourceStr**: Display the specified custom icon resource. **SymbolGlyphModifier**: Display the specified HMSymbol icon. Default value: **false**. |

#### contentFont10+

contentFont(value: Font)

Sets the font style of the menu item content.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#font) | Yes | Font style of the menu item content. |

#### contentFontColor10+

contentFontColor(value: ResourceColor)

Sets the font color of the menu item content.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | Yes | Font color of the menu item content. Default value: **'#E5000000'** |

#### labelFont10+

labelFont(value: Font)

Sets the font style of the menu item label.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#font) | Yes | Font style of the menu item label. |

#### labelFontColor10+

labelFontColor(value: ResourceColor)

Sets the font color of the menu item label.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | Yes | Font color of the menu item label. Default value: **'#99000000'** |

#### Events

#### onChange

onChange(callback: (selected: boolean) => void)

Triggered when the selection status of the menu item is changed manually.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| selected | boolean | Yes | Invoked when the selected status changes. **true**: selected; **false**: unselected. |

#### Example

See the example of [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu#example).
