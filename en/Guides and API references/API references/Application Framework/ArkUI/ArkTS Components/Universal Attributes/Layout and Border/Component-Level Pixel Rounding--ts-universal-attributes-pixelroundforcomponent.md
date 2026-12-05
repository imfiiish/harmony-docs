---
title: "Component-Level Pixel Rounding"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-pixelroundforcomponent
fileName: ts-universal-attributes-pixelroundforcomponent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Layout and Border"
updated: "2026-12-02 11:59:58"
---
# Component-Level Pixel Rounding

Component-level pixel rounding allows you to enable or disable system pixel rounding for individual components by simply setting the **pixelRound** attribute.

The initial APIs of this module are supported since API version 11. Updates will be marked with a superscript to indicate their earliest API version.

#### pixelRound

pixelRound(value: PixelRoundPolicy): T

Sets the pixel rounding policy for the current component in the specified direction. If a direction is not set, the pixels are rounded to the nearest whole number in that direction.

- In API version 11, this API uses half-pixel alignment (that is, 0-0.25 rounds to 0, 0.25-0.75 rounds to 0.5, 0.75-1.0 rounds to 1). Since API version 12, this API rounds pixels to the nearest integers and allows you to disable pixel rounding for individual components.
- This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 12.

In normal calculations, the vertical direction (top and bottom) correspond to the component height, and the horizontal direction (the starting direction of mirroring is considered "left") correspond to the component width. For ease of description, these two sets of directions are referred to as top-left and bottom-right.

- Calculate the top-left coordinates of the current component: offset of the top-left corner relative to the parent container.
- Calculate the bottom-right coordinates of the current component: offset of the top-left corner relative to the parent container plus the size of the component itself.
- Recalculate the size of the current component: bottom-right corner rounded value minus the top-left corner rounded value.

**Widget capability**: This API can be used in ArkTS widgets since API version 11.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [PixelRoundPolicy](#pixelroundpolicy) | Yes | Rounding policy for the bounds of the component. **NOTE** This attribute is applicable in scenarios where artifacts occur due to floating-point drawing. The rounding result is related not only to the component's width and height but also to its position. Even if the component's width and height are set to be the same, due to different floating-point positions described, the final width and height of the component may also be different after rounding. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### PixelRoundPolicy

Enumerates the directions of pixel rounding at the component level.

**Widget capability**: This API can be used in ArkTS widgets since API version 11.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| start | [PixelRoundCalcPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#pixelroundcalcpolicy11) | No | Yes | Rounding alignment for the component's start edge. Invalid values are rounded using the round‑half‑up rule. |
| top | [PixelRoundCalcPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#pixelroundcalcpolicy11) | No | Yes | Rounding alignment for the component's top edge. Invalid values are rounded using the round-half-up rule. |
| end | [PixelRoundCalcPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#pixelroundcalcpolicy11) | No | Yes | Rounding alignment for the component's end edge. Invalid values are rounded using the round-half-up rule. |
| bottom | [PixelRoundCalcPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#pixelroundcalcpolicy11) | No | Yes | Rounding alignment for the component's bottom edge. Invalid values are rounded using the round-half-up rule. |

#### FAQs

| Issue | Solution |
| --- | --- |
| When a child component is intended to fully fill its parent container, a 1px gap appears due to inconsistent rounding behaviors (the parent container rounds up, while the child component rounds down) of offset and size values. | 1. Use the ceil rounding method for the child component in the direction where the gap appears. 2. Disable pixel rounding for both parent and child components. |
| When a **List** component is configured with dividers set, the dividers may disappear under specific cases. | 1. Set a 2 px space on the **List** component. 2. Disable pixel rounding on the corresponding components. |
| Overlapping occurs on specific devices. | 1. Set a 2 px space on the **List** component. 2. Disable pixel rounding on the component. 3. Obtain the DPI value of the device through media query APIs and implement customized adaptation. |
| When a component is rendered with an animation, there is a slight flicker. | Disable pixel rounding on the corresponding components. |
| The layout within a container is compact, and the sizes of child components are inconsistent. | Disable pixel rounding on the corresponding components. |

#### Example

This example shows how to use **pixelRound** to guide layout adjustments when there is a 1 px gap in the parent component.

```
@Entry
@Component
struct PixelRoundExample {
    @State curWidth : number = 300;

    build() {
        Column() {
            Button(){
                Text(this.curWidth.toString())
            }
            .onClick(() => {
                this.curWidth += 0.1;
            })
            .height(200)
            .width(200)
            .backgroundColor('rgb(213, 213, 213)')

            Blank().height(20)

            Row() {
                Row() {
                }
                .width('100%')
                .height('100%')
                .backgroundColor(Color.Yellow)
                .pixelRound({
                    start : PixelRoundCalcPolicy.NO_FORCE_ROUND,
                    end : PixelRoundCalcPolicy.NO_FORCE_ROUND,
                })
            }
            .width(this.curWidth.toString() + 'px')
            .height('300.6px')
            .backgroundColor(Color.Red)
            .pixelRound({
                start : PixelRoundCalcPolicy.NO_FORCE_ROUND,
                end : PixelRoundCalcPolicy.NO_FORCE_ROUND,
            })
        }
        .width("100%")
        .height('100%')
        .backgroundColor('#ffe5e5e5')
    }
}
```

In this example, when pixel rounding is initially disabled (that is, the **pixelRound** attribute is not set on the parent and child components), the component appearance is normal. You can increase the width of the parent component by clicking the button. The initial width is set at 301.2 px to provide a baseline for observing visual changes. As you increase the width, you may notice that at certain widths, a 1 px gap appears on the right side of the parent component. You can modify the example code to perform similar tests in the vertical dimension to see whether a similar issue occurs when the height of the components is changed.

**Figure 1** Layout with pixelRound

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/hYRqiDOoRuCuW-nfYVlGMA/en-us_image_0000002828670775.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=05D9B0A4A2AB41F6AB2841A3DEAD0B7D4A8BDE6E0E603904DC1B327C954DEFE2)

**Figure 2** Layout without pixelRound

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/E2Cw7AzMTuGyM9_-FsbEcg/en-us_image_0000002800270892.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=447291E47445A27341016B35672F8EA78D8A6D35FCDFE892EC89BA03CD22A59C)
