---
title: "Outline Styling"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-outline
fileName: ts-universal-attributes-outline
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Visual Effects and Blur"
updated: "2026-12-02 12:00:08"
---
# Outline Styling

You can set outline attributes for components. Drawn outside the component, the outline does not affect the component's layout or increase its size.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/0eIsnnTkSkK3y0gQelfIFA/en-us_image_0000002828550863.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=728E9E92B110D760BD7E1CF7A282C21DDABAFAA30AF95F84A7066A7012AD189D)

The initial APIs of this module are supported since API version 11. Updates will be marked with a superscript to indicate their earliest API version.

#### outline

outline(value: OutlineOptions): T

Sets the outline attributes in one declaration.

**Widget capability**: This API can be used in ArkTS widgets since API version 11.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [OutlineOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#outlineoptions11) | Yes | Outline attributes. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### outline18+

outline(options: Optional<OutlineOptions>): T

Sets the outline attributes in one declaration. Compared with [outline](#outline), this API supports the **undefined** type for the **options** parameter.

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[OutlineOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#outlineoptions11)> | Yes | Outline attributes. If **options** is **undefined**, the component reverts to its original style with no outline. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### OutlineStyle

Enumerates outline styles.

**Widget capability**: This API can be used in ArkTS widgets since API version 11.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| SOLID | 0 | Solid border. |
| DASHED | 1 | Dashed border. |
| DOTTED | 2 | Dotted border. The radius of a dot is half of **outlineWidth**. |

#### outlineStyle

outlineStyle(value: OutlineStyle | EdgeOutlineStyles): T

Sets the outline style. If this API is not used, a solid line is displayed by default.

**Widget capability**: This API can be used in ArkTS widgets since API version 11.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [OutlineStyle](#outlinestyle) \| [EdgeOutlineStyles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgeoutlinestyles11) | Yes | Outline style. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### outlineStyle18+

outlineStyle(style: Optional<OutlineStyle | EdgeOutlineStyles>): T

Sets the outline style. If this API is not used, a solid line is displayed by default. Compared with [outlineStyle](#outlinestyle), this API supports the **undefined** type for the **style** parameter.

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| style | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[OutlineStyle](#outlinestyle) \| [EdgeOutlineStyles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgeoutlinestyles11)> | Yes | Outline style. If **style** is **undefined**, the component reverts to its original style with no outline. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### outlineWidth

outlineWidth(value: Dimension | EdgeOutlineWidths): T

Sets the thickness of the outline. If this API is not used, there will be no change by default.

**Widget capability**: This API can be used in ArkTS widgets since API version 11.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [EdgeOutlineWidths](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgeoutlinewidths11) | Yes | Outline thickness. Percentage values are not supported. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### outlineWidth18+

outlineWidth(width: Optional<Dimension | EdgeOutlineWidths>): T

Sets the thickness of the outline. If this API is not used, there will be no change by default. Compared with [outlineWidth](#outlinewidth), this API supports the **undefined** type for the **width** parameter.

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| width | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [EdgeOutlineWidths](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgeoutlinewidths11)> | Yes | Outline thickness. Percentage values are not supported. If **width** is **undefined**, the component reverts to its original style with no outline width. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### outlineColor

outlineColor(value: ResourceColor | EdgeColors | LocalizedEdgeColors): T

Sets the outline color. If this API is not used, the default color black will be applied.

**Widget capability**: This API can be used in ArkTS widgets since API version 11.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) \| [EdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgecolors9) \| [LocalizedEdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededgecolors12)12+ | Yes | Outline color. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### outlineColor18+

outlineColor(color: Optional<ResourceColor | EdgeColors | LocalizedEdgeColors>): T

Sets the outline color. If this API is not used, the default color black will be applied. Compared with [outlineColor](#outlinecolor), this API supports the **undefined** type for the **color** parameter.

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| color | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) \| [EdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgecolors9) \| [LocalizedEdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededgecolors12)> | Yes | Outline color. If **color** is **undefined**, the component reverts to its original style with the outline color of **Color.Black**. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### outlineRadius

outlineRadius(value: Dimension | OutlineRadiuses): T

Sets the radius of the outline corners. If this API is not used, there will be no change by default.

**Widget capability**: This API can be used in ArkTS widgets since API version 11.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [OutlineRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#outlineradiuses11) | Yes | Radius of the outline corners. Percentage values are not supported. Maximum effective value: Component width/2 + outlineWidth or component height/2 + outlineWidth |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### outlineRadius18+

outlineRadius(radius: Optional<Dimension | OutlineRadiuses>): T

Sets the radius of the outline corners. If this API is not used, there will be no change by default. Compared with [outlineRadius](#outlineradius), this API supports the **undefined** type for the **radius** parameter.

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| radius | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [OutlineRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#outlineradiuses11)> | Yes | Radius of the outline corners. Percentage values are not supported. Maximum effective value: Component width/2 + outlineWidth or component height/2 + outlineWidth If **radius** is **undefined**, the component reverts to its original style with the outline corner radius of 0. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Example

#### Example 1: Creating Outlines

This example demonstrates how to create component outlines using [outline](#outline).

```
// xxx.ets
@Entry
@Component
struct OutlineExample {
  build() {
    Column() {
      Flex({ justifyContent: FlexAlign.SpaceAround, alignItems: ItemAlign.Center }) {
        // Dashed line
        Text('DASHED')
          .backgroundColor(Color.Pink)
          .outlineStyle(OutlineStyle.DASHED).outlineWidth(5).outlineColor(0xAFEEEE).outlineRadius(10)
          .width(120).height(120).textAlign(TextAlign.Center).fontSize(16)
        // Dotted line
        Text('DOTTED')
          .backgroundColor(Color.Pink)
          .outline({ width: 5, color: 0x317AF7, radius: 10, style: OutlineStyle.DOTTED })
          .width(120).height(120).textAlign(TextAlign.Center).fontSize(16)
      }.width('100%').height(150)

      Text('.outline')
        .backgroundColor(Color.Pink)
        .fontSize(50)
        .width(300)
        .height(300)
        .outline({
          width: { left: 3, right: 6, top: 10, bottom: 15 },
          color: { left: '#e3bbbb', right: Color.Blue, top: Color.Red, bottom: Color.Green },
          radius: { topLeft: 10, topRight: 20, bottomLeft: 40, bottomRight: 80 },
          style: {
            left: OutlineStyle.DOTTED,
            right: OutlineStyle.DOTTED,
            top: OutlineStyle.SOLID,
            bottom: OutlineStyle.DASHED
          }
        }).textAlign(TextAlign.Center)
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/4wer_OM_T0mSJ0RPcX7ZrA/en-us_image_0000002828670795.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A0EFF9820F2D1BBBC30E8F4CB4EBC9D24D0DE40B2F336ECC2E2BFDA6E6A9498)

#### Example 2: Using the LocalizedEdgeColors Type

This example demonstrates how to set the **color** attribute of the [outline](#outline) attribute to the [LocalizedEdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededgecolors12) type.

```
// xxx.ets

@Entry
@Component
struct OutlineExample {
  build() {
    Column() {
      Flex({ justifyContent: FlexAlign.SpaceAround, alignItems: ItemAlign.Center }) {
        // Dashed line
        Text('DASHED')
          .backgroundColor(Color.Pink)
          .outlineStyle(OutlineStyle.DASHED).outlineWidth(5).outlineColor(0xAFEEEE).outlineRadius(10)
          .width(120).height(120).textAlign(TextAlign.Center).fontSize(16)
        // Dotted line
        Text('DOTTED')
          .backgroundColor(Color.Pink)
          .outline({ width: 5, color: 0x317AF7, radius: 10, style: OutlineStyle.DOTTED })
          .width(120).height(120).textAlign(TextAlign.Center).fontSize(16)
      }.width('100%').height(150)

      Text('.outline')
        .backgroundColor(Color.Pink)
        .fontSize(50)
        .width(300)
        .height(300)
        .outline({
          width: { left: 3, right: 6, top: 10, bottom: 15 },
          color: { start: '#e3bbbb', end: Color.Blue, top: Color.Red, bottom: Color.Green },
          radius: { topLeft: 10, topRight: 20, bottomLeft: 40, bottomRight: 80 },
          style: {
            left: OutlineStyle.DOTTED,
            right: OutlineStyle.DOTTED,
            top: OutlineStyle.SOLID,
            bottom: OutlineStyle.DASHED
          }
        }).textAlign(TextAlign.Center)
    }
  }
}
```

The following shows how the example is represented with left-to-right scripts.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/bZo2Bp0vQcO5YjPD_1CFSg/en-us_image_0000002800270912.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC154AA206C5CA25ADF5DA732D224B7E3191CBE8F82C3084394A918B471D67CF)

The following shows how the example is represented with right-to-left scripts.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/-HreWZ_OSsOFykNKgMhW9Q/en-us_image_0000002800110974.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E8D119879DC3DFDF010A5987A25D37006C35AEDE2FD92B974E7A17D1B7656CA)
