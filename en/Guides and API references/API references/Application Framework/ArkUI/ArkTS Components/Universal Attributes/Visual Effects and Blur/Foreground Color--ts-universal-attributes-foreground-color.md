---
title: "Foreground Color"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-color
fileName: ts-universal-attributes-foreground-color
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Visual Effects and Blur"
updated: "2026-12-02 11:59:59"
---
# Foreground Color

Sets the foreground color of the component. The foreground color affects the coloration of component content, contrasting with the background color. It influences text color and shape fill colors in drawing components.

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### foregroundColor

foregroundColor(value: ResourceColor | ColoringStrategy): T

Sets the foreground color of the component. Components without explicit foreground color settings inherit from their parent components by default.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) \| [ColoringStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#coloringstrategy10) | Yes | Foreground color. The value can be a specific color or a coloring strategy. The [attribute animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-animatorproperty) is not supported. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### foregroundColor18+

foregroundColor(color: Optional<ResourceColor | ColoringStrategy>): T

Sets the foreground color of the component. Components without explicit foreground color settings inherit from their parent components by default. Compared to [foregroundColor](#foregroundcolor), the **color** parameter supports the **undefined** type.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| color | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) \| [ColoringStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#coloringstrategy10)> | Yes | Foreground color. The value can be a specific color or a coloring strategy. Property animations are not supported. If the color value is **undefined**, the previous setting or the component's default value is retained. The specific behavior may vary across components. It is recommended that you use explicit color values or [ColoringStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#coloringstrategy10). |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Example

#### Example 1: Using Foreground Color Settings

This example demonstrates how to set the foreground color using **foregroundColor**.

```
// xxx.ets
@Entry
@Component
struct ForegroundColorExample {
  build() {
    Column({ space: 100 }) {
      // Draw a circle with a diameter of 150. The default fill color is black.
      Circle({ width: 150, height: 200 }).margin(20)
      // Draw a circle with a diameter of 150 and set the foreground color to orange.
      Circle({ width: 150, height: 200 }).foregroundColor(Color.Orange)
    }.width('100%').backgroundColor(Color.Gray)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/EFEGK3ZiQGa-FcWVC98mBQ/en-us_image_0000002828550861.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1CC0C30E6C9B0977A6420D4CCDA77BA3D88D057D8263D1E24767F941CE824E1)

#### Example 2: Setting the Foreground Color to Background Inverse

This example demonstrates how to set the foreground color to the inverse of the background color using [ColoringStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#coloringstrategy10)**.INVERT**.

```
// xxx.ets
@Entry
@Component
struct ColoringStrategyExample {
  build() {
    Column({ space: 100 }) {
      // Draw a circle with a diameter of 150. The default fill color is black.
      Circle({ width: 150, height: 200 })
      // Draw a circle with a diameter of 150 and set its foreground color to the inverse of the component background color.
      Circle({ width: 150, height: 200 })
        .backgroundColor(Color.Black)
        .foregroundColor(ColoringStrategy.INVERT)
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/TpncSgTWRX6UyLXYrFZGmQ/en-us_image_0000002828670793.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1C6206E3A97F078905906F67552ADED30EC3AE2862C5D908395EA182F385D52)

#### Example 3: Implementing a Foreground Color Not Inherited from the Parent Component

This example compares the effects of setting both foreground and background colors on a component versus setting only the background color.

```
// xxx.ets
@Entry
@Component
struct ForegroundColorInherit {
  build() {
    Column() {
      Button('Foreground Color: Set to Orange').fontSize(20).foregroundColor(Color.Orange).backgroundColor(Color.Gray)
      Divider()
      Button('Foreground Color: Inherited from Parent Component When Not Set').fontSize(20).backgroundColor(Color.Gray)
    }.foregroundColor(Color.Pink)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/QYV7VHL6RCKWeSfZaTGLbQ/en-us_image_0000002800270910.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F0508C28888690F545A719CBECF7B59E482F12351DA7DFC7FDAB697A5BC4AC5)
