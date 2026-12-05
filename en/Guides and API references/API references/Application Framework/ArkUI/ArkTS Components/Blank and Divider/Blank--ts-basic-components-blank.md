---
title: "Blank"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank
fileName: ts-basic-components-blank
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Blank and Divider"
updated: "2026-12-02 11:56:12"
---
# Blank

The **Blank** component is a spacer in the layout, automatically filling the remaining space along the main axis of its parent container. It works only when the parent component is [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row), [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column), or [Flex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flex).

This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

No child component can be set.

#### APIs

Blank(min?: number | string)

Creates a **Blank** component.

Since API version 10:

- When the Blank component is used within a Row, Column, or Flex container, it will automatically stretch or shrink along the main axis if it does not have a main axis size specified. If the Blank component has a main axis size specified or if the container is set to adapt to the size of its child nodes, the component will not automatically stretch or shrink.
- Relationship between size and min of the Blank component on the main axis: max(min, size).
- If the Blank component has a cross axis size specified, it will not fill up the parent container on the cross axis. If it does not have a cross axis size specified, it will fill up the parent container on the cross axis, following the ItemAlign.Stretch mode, the default setting of alignSelf.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| min | number \| string | No | Minimum size of the **Blank** component in the container along the main axis. Default value: **0** If the type is number, the default unit is vp. If the type is string, the [pixel unit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units) can be explicitly specified, for example, '**10px'**. If the unit is not specified, the default unit vp is used, in which case **'10'** is equivalent to **10vp**. Invalid values are treated as the default value. **NOTE** This parameter cannot be set in percentage. If the value is negative, the default value is used. If the minimum size is larger than the available space of the container, it is used as the component size, and the component extends beyond the container. |

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### color

color(value: ResourceColor)

Sets the fill color of the **Blank** component. This attribute can be dynamically set using [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | Yes | Color to fill the blank. Default value: **Color.Transparent** Invalid values are treated as the default value. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are supported.

#### Example

#### Example 1: Filling Remaining Space

This example shows how the **Blank** component fills the remaining space in landscape and portrait modes.

```
// xxx.ets
@Entry
@Component
struct BlankExample {
  build() {
    Column() {
      Row() {
        Text('Bluetooth').fontSize(18)
        Blank()
        Toggle({ type: ToggleType.Switch }).margin({ top: 14, bottom: 14, left: 6, right: 6 })
      }.width('100%').backgroundColor(0xFFFFFF).borderRadius(15).padding({ left: 12 })
    }.backgroundColor(0xEFEFEF).padding(20)
  }
}
```

Portrait mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/JCdR05CiQTKM9oSJ1NMR7g/en-us_image_0000002800271318.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B2130B81CD32182C96F38557E0E8394BAC14B4B5D317553A6E32B670A0B3BFC)

Landscape mode

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/b1afLxG3TC-IaFSzQtjjNQ/en-us_image_0000002800111382.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BA5E85D8C156B86157D5B0FE5DB76AE0D50F173AD7B58F1B8A667E28E045931)

#### Example 2: Filling a Fixed Width

This example shows the effect of using the **min** parameter of the **Blank** component when its parent component does not have a width set.

```
// xxx.ets
@Entry
@Component
struct BlankExample {
  build() {
    Column({ space: 20 }) {
      // If the width of the parent container is not set, the Blank component becomes invalid. In this case, you can set min to specify the minimum width.
      Row() {
        Text('Bluetooth').fontSize(18)
        Blank().color(Color.Yellow)
        Toggle({ type: ToggleType.Switch }).margin({ top: 14, bottom: 14, left: 6, right: 6 })
      }.backgroundColor(0xFFFFFF).borderRadius(15).padding({ left: 12 })

      Row() {
        Text('Bluetooth').fontSize(18)
        // Set the minimum width to 160.
        Blank('160').color(Color.Yellow)
        Toggle({ type: ToggleType.Switch }).margin({ top: 14, bottom: 14, left: 6, right: 6 })
      }.backgroundColor(0xFFFFFF).borderRadius(15).padding({ left: 12 })

    }.backgroundColor(0xEFEFEF).padding(20).width('100%')
  }
}
```

If the width of the parent container is not set, set **min** to specify the minimum width of the **Blank** component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/LhP6alcaSMa0xLm6AuJ3tA/en-us_image_0000002828551273.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=34ED5EF8B6DA4D2E4E6AAFAA4CDCC0A1A37765574F6D78ECB700627D7383F7B9)
