---
title: "ColumnSplit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-columnsplit
fileName: ts-container-columnsplit
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Grid and Split"
updated: "2026-12-02 11:56:43"
---
# ColumnSplit

The **ColumnSplit** component lays out child components vertically and inserts a horizontal divider between every two child components. It is suitable for scenarios that require a vertical multi-area layout with dynamic area resizing, such as dashboard UIs and adjustable top-bottom split layouts. Through draggable dividers, users can flexibly adjust the height of each area, enhancing UI interactivity and user experience.

This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

Supported

**ColumnSplit** limits the height of child components through dividers. During initialization, the divider positions are calculated based on the heights of the child components. After initialization, dynamically modifying the height of child components does not take effect, and the divider positions remain unchanged. After **resizeable** is set to **true**, the height of child components can be changed by dragging adjacent dividers.

After initialization, when dynamic modification of the [margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin), [border](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#border), or [padding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#padding) universal attributes causes a child component size to exceed the spacing between adjacent dividers, dragging the divider to change the child component height is not supported.

#### APIs

ColumnSplit()

Creates a vertical split layout container with dividers between child components.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

The default value of [shape clipping](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping) of the **ColumnSplit** component is **true**.

#### resizeable

resizeable(value: boolean)

Sets whether the divider can be dragged. When set to **true**, the user can drag the divider to adjust the height of adjacent child components. When set to **false**, the divider cannot be dragged and the child component height is fixed.

After initialization, when dynamic modification of the [margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin), [border](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#border), or [padding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#padding) common attributes causes a child component size to exceed the spacing between adjacent dividers, dragging the divider to change the child component height is not supported.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether the divider is draggable. The value **true** means the divider can be dragged, and **false** means the divider is not draggable. The height adjustment range of the child component is limited by its maximum and minimum heights. When the child component size is larger than the adjacent divider spacing, dragging the divider is not supported. After initialization, when dynamically modifying the common attributes **margin**, **border**, and **padding** causes the child component size to be larger than the adjacent divider spacing, dragging the divider to change the height of the child component is not supported. Default value: **false** Invalid value: handled according to the default value. |

#### divider10+

divider(value: ColumnSplitDividerStyle | null)

Sets the distance between the divider and the child components.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ColumnSplitDividerStyle](#columnsplitdividerstyle10) \| null | Yes | Margin of the divider, that is, the distance between the divider and the child component. The object attributes include **startMargin** (distance between the child component and the upper divider) and **endMargin** (distance between the child component and the lower divider). Default value: **null**. When set to **null**, the distance between the divider and the child component is **0vp**. Invalid value: handled according to the default value. |

#### ColumnSplitDividerStyle10+

Sets the distance between the child component and the upper and lower dividers.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| startMargin | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Distance between the child component and the divider above it. The spacing is adjustable (for example, to prevent content from overlapping the divider and to improve the layout). Default value: **0vp** Value range: negative values are not supported. Invalid value: handled according to the default value. In this case, the attribute value obtained by the [getInspectorByKey()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#getinspectorbykey9) API is undefined. |
| endMargin | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Distance between the child component and the divider below it. The spacing is adjustable (for example, to prevent content from overlapping the divider and to improve the layout). Default value: **0vp** Value range: negative values are not supported. Invalid value: handled according to the default value. In this case, the attribute value obtained by the [getInspectorByKey()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-component-id#getinspectorbykey9) API is **undefined**. |

Similar to [RowSplit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-rowsplit), the dividers of **ColumnSplit** adjust the height of adjacent child components. However, this adjustment is only applied to the extent that the resulting height stays within the height limits of the child components.

Universal attributes such as [clip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping#clip12) and [margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin) are supported. If **clip** is not set, the default value **true** is used.

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are supported.

#### Examples

#### Example 1: Setting the Resizable ColumnSplit Component

This example shows how to set the resizable **ColumnSplit** component and its effect.

```
// xxx.ets
@Entry
@Component
struct ColumnSplitExample {
  build() {
    Column() {
      Text('The dividing line can be dragged').fontSize(9).fontColor(0xCCCCCC).width('90%')
      ColumnSplit() {
        Text('1').width('100%').height(50).backgroundColor(0xF5DEB3).textAlign(TextAlign.Center)
        Text('2').width('100%').height(50).backgroundColor(0xD2B48C).textAlign(TextAlign.Center)
        Text('3').width('100%').height(50).backgroundColor(0xF5DEB3).textAlign(TextAlign.Center)
        Text('4').width('100%').height(50).backgroundColor(0xD2B48C).textAlign(TextAlign.Center)
        Text('5').width('100%').height(50).backgroundColor(0xF5DEB3).textAlign(TextAlign.Center)
      }
      .borderWidth(1)
      .resizeable(true) // Set the divider to be draggable.
      .width('90%').height('60%')
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/YeF-XHPFQIepd2XSc_o2IA/en-us_image_0000002828550947.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130526Z&HW-CC-Expire=31536000000&HW-CC-Sign=24268A9F61E7076F0AF10C9E168790BB4F24A5B5779BB45A850DF28EAC3CE1E3)

#### Example 2: Setting the ColumnSplit Component with Spacing

This example shows how to set the **ColumnSplit** component with spacing and its effect.

```
// xxx.ets
@Entry
@Component
struct ColumnSplitDividerExample {
  build() {
    Column() {
      Text('The dividing line can be dragged').fontSize(9).fontColor(0xCCCCCC).width('90%')
      ColumnSplit() {
        Text('1').width('100%').height(50).backgroundColor(0xF5DEB3).textAlign(TextAlign.Center)
        Text('2').width('100%').height(50).backgroundColor(0xD2B48C).textAlign(TextAlign.Center)
        Text('3').width('100%').height(50).backgroundColor(0xF5DEB3).textAlign(TextAlign.Center)
        Text('4').width('100%').height(50).backgroundColor(0xD2B48C).textAlign(TextAlign.Center)
        Text('5').width('100%').height(50).backgroundColor(0xF5DEB3).textAlign(TextAlign.Center)
      }
      .borderWidth(1)
      .divider({ startMargin: 5, endMargin: 5 }) // Set the distance between the divider and the child component.
      .width('90%')
      .height('60%')
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/x-OlwsdCQ7mo-vmG2qzsQw/en-us_image_0000002828670879.png?HW-CC-KV=V1&HW-CC-Date=20261205T130526Z&HW-CC-Expire=31536000000&HW-CC-Sign=58E1C6E2F370F8B0B09B990281F50F1696160B37D3AE11689A005A62470BEB71)
