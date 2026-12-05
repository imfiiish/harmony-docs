---
title: "前景色设置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-foreground-color
fileName: ts-universal-attributes-foreground-color
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 通用属性 > 视效与模糊"
updated: "2026-11-30 07:23:49"
---
# 前景色设置

设置组件的前景色。与背景色相对应，前景色会影响绘制组件内容的颜色。主要影响文字的颜色、形状绘制组件（如Circle、Rect、Path等）的填充色。

- 从API version 10开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。
- 本模块接口仅可在Stage模型下使用。

#### foregroundColor

foregroundColor(value: ResourceColor | ColoringStrategy): T

设置组件的前景色。当组件未设置前景色时，默认继承父组件的前景色。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| value | [ResourceColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#resourcecolor) \| [ColoringStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#coloringstrategy10) | 是 | 设置组件的前景色或者根据智能取色策略设置前景色。使用[ColoringStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#coloringstrategy10).INVERT时前景色为背景色的反色，需配合设置[backgroundColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor)。不支持[属性动画](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-animatorproperty)。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| T | 返回当前组件，用于链式调用。 |

#### foregroundColor18+

foregroundColor(color: Optional<ResourceColor | ColoringStrategy>): T

设置组件的前景色。当组件未设置前景色时，默认沿组件树向上继承祖先组件的前景色。与[foregroundColor](#foregroundcolor)相比，color参数新增了对undefined类型的支持。

**元服务API：** 从API version 18开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| color | [Optional](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[ResourceColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#resourcecolor) \| [ColoringStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#coloringstrategy10)> | 是 | 设置组件的前景色或者根据智能取色策略设置前景色。使用[ColoringStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#coloringstrategy10).INVERT时前景色为背景色的反色，需配合设置[backgroundColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor)。不支持[属性动画](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-animatorproperty)。 当color的值为undefined时，若组件之前已设置前景色则维持之前的前景色取值，若组件之前未设置前景色则使用组件默认前景色取值。不同组件的默认前景色取值可能存在差异，建议开发者使用确定颜色或[ColoringStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#coloringstrategy10)。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| T | 返回当前组件，用于链式调用。 |

#### 示例

#### 示例1（使用前景色设置）

该示例主要演示通过foregroundColor设置前景色。

```
// xxx.ets
@Entry
@Component
struct ForegroundColorExample {
  build() {
    Column({ space: 100 }) {
      // 绘制一个直径为150的圆，默认填充色为黑色
      Circle({ width: 150, height: 200 }).margin(20)
      // 绘制一个直径为150的圆，设置前景色为橙色
      Circle({ width: 150, height: 200 }).foregroundColor(Color.Orange)
    }.width('100%').backgroundColor(Color.Gray)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/nTzil4QARQy3DK4P7Tnr5Q/zh-cn_image_0000002826513369.png?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=20B7FF6ED82C3F64F0CF2844850A4B627DE1F37B2B35CD135E9A6199E5BABB74)

#### 示例2（设置前景色为组件背景色反色）

该示例通过[ColoringStrategy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#coloringstrategy10).INVERT将前景色设置为背景色反色。

```
// xxx.ets
@Entry
@Component
struct ColoringStrategyExample {
  build() {
    Column({ space: 100 }) {
      // 绘制一个直径为150的圆，默认填充色为黑色
      Circle({ width: 150, height: 200 })
      // 绘制一个直径为150的圆，设置前景色为组件背景色的反色
      Circle({ width: 150, height: 200 })
        .backgroundColor(Color.Black)
        .foregroundColor(ColoringStrategy.INVERT)
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/WQHDeQaJReqyj9xpNyNk1g/zh-cn_image_0000002798153372.png?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CE493FB9542745C19FF1722AF142AAEF3DDB559FB171628906B9EF6D05CDA24)

#### 示例3（前景色未继承父组件）

该示例主要演示组件同时设置前景色和背景色与只设置背景色的效果对比。

```
// xxx.ets
@Entry
@Component
struct ForegroundColorInherit {
  build() {
    Column() {
      Button('设置前景色为橙色').fontSize(20).foregroundColor(Color.Orange).backgroundColor(Color.Gray)
      Divider()
      Button('未设置前景色继承自父组件').fontSize(20).backgroundColor(Color.Gray)
    }.foregroundColor(Color.Pink)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/uvXMufMmR0eD4pKpGQSH3g/zh-cn_image_0000002797993440.png?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAF8526625BEC278C2134A5C5FE56E97D928188248E292EC63FF28AED20262CB)
