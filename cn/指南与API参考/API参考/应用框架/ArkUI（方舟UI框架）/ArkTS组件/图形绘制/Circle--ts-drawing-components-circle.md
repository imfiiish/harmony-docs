---
title: "Circle"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-drawing-components-circle
fileName: ts-drawing-components-circle
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 图形绘制"
updated: "2026-11-30 07:18:37"
---
# Circle

用于绘制圆形的组件。

该组件从API version 7开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

#### 子组件

无

#### 接口

#### Circle

new Circle(value?: CircleOptions)

用于绘制圆形的构造函数。调用后创建一个Circle对象，可设置宽高属性。

**卡片能力：** 从API version 9开始，该接口支持在ArkTS卡片中使用。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| value | [CircleOptions](#circleoptions对象说明) | 否 | 设置圆形尺寸。当需要自定义圆形大小时传入此参数，不传入时width和height默认为0。 异常值undefined和null按照无效值处理，本次设置不生效。 |

#### Circle

Circle(value?: CircleOptions)

用于绘制圆形的构造函数。调用后创建一个Circle对象，可设置宽高属性。

**卡片能力：** 从API version 9开始，该接口支持在ArkTS卡片中使用。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| value | [CircleOptions](#circleoptions对象说明) | 否 | 设置圆形尺寸。当需要自定义圆形大小时传入此参数，不传入时width和height默认为0。 异常值undefined和null按照无效值处理，本次设置不生效。 |

#### CircleOptions对象说明

用于描述Circle组件绘制属性。

**卡片能力：** 从API version 9开始，该接口支持在ArkTS卡片中使用。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| width | [Length](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#length) | 否 | 是 | 宽度，取值范围≥0。当需要自定义圆形大小时设置此属性，不传入时默认为0。 默认单位：vp 异常值undefined、null、NaN和Infinity按照默认值处理。 |
| height | [Length](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#length) | 否 | 是 | 高度，取值范围≥0。当需要自定义圆形大小时设置此属性，不传入时默认为0。 默认单位：vp 异常值undefined、null、NaN和Infinity按照默认值处理。 |

#### 属性

除支持[通用属性](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-component-general-attributes)以及[图形绘制通用属性](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-drawing-components-common)外，还支持以下属性：

#### stroke

stroke(value: ResourceColor | ColorMetrics)

设置边框颜色，相较于图形绘制通用属性中的[stroke](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-drawing-components-common#stroke)接口，本接口新增支持使用[ColorMetrics](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12)描述颜色。支持[attributeModifier](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier)动态设置属性。不设置时，默认边框颜色为[Color](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#color).Transparent，即没有边框。异常值undefined和null按照默认值处理，NaN和Infinity按照[Color](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#color).Black处理。

**起始版本：** 26.0.0

**卡片能力：** 从API版本26.0.0开始，该接口支持在ArkTS卡片中使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| value | [ResourceColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#resourcecolor) \| [ColorMetrics](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | 是 | 边框颜色。 默认值：[Color](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#color).Transparent 异常值undefined和null按照默认值处理，NaN和Infinity按照[Color](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#color).Black处理。 |

#### fill

fill(value: ResourceColor | ColorMetrics)

设置填充区域的颜色，相较于图形绘制通用属性中的[fill](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-drawing-components-common#fill)接口，本接口新增支持使用[ColorMetrics](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12)描述颜色。支持[attributeModifier](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier)动态设置属性。不设置时，默认填充颜色为[Color](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#color).Black。异常值undefined、null、NaN和Infinity按照默认值处理。与通用属性foregroundColor同时设置时，后设置的属性生效。

**起始版本：** 26.0.0

**卡片能力：** 从API版本26.0.0开始，该接口支持在ArkTS卡片中使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| value | [ResourceColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#resourcecolor) \| [ColorMetrics](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-graphics#colormetrics12) | 是 | 填充区域颜色。 默认值：[Color](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#color).Black 异常值undefined、null、NaN和Infinity按照默认值处理。 |

#### 示例

#### 示例1（组件属性绘制）

通过fillOpacity、stroke、strokeDashArray属性可分别设置圆的透明度、边框颜色和边框间隙样式。

```
// xxx.ets
@Entry
@Component
struct CircleExample {
  build() {
    Column({ space: 10 }) {
      // 绘制一个直径为150的圆
      Circle({ width: 150, height: 150 })
      // 绘制一个直径为150、线条为红色虚线的圆环（宽高设置不一致时以短边为直径）
      Circle()
        .width(150)
        .height(200)
        .fillOpacity(0)
        .strokeWidth(3)
        .stroke(Color.Red)
        .strokeDashArray([1, 2])
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/oQvM1CnWQFmo0H3CY7ogaQ/zh-cn_image_0000002798153892.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=66472FDB9F18E627CAE46597C687D412F3D20C4727665E2E0ECABCFEF5348F69)

#### 示例2（宽和高使用不同参数类型绘制圆）

width、height属性分别使用不同的长度类型绘制圆。

```
// xxx.ets
@Entry
@Component
struct CircleTypeExample {
  build() {
    Column({ space: 10 }) {
      // 绘制一个直径为50的圆
      Circle({ width: '50', height: '50' }) // 使用string类型
      // 绘制一个直径为100的圆
      Circle({ width: 100, height: 100 }) // 使用number类型
      // 绘制一个直径为150的圆
      Circle({ width: $r('app.string.CircleWidth'), height: $r('app.string.CircleHeight') }) // 使用Resource类型，需用户自定义
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/Ca-dcVNAR9qH4956wF-RPg/zh-cn_image_0000002797993958.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D4A1E81BEB29E1F3258AFEE9FDEC3247585520FCC8E67EFF0E1003049E181E1)

#### 示例3（使用attributeModifier动态设置Circle组件的属性）

以下示例展示了如何使用attributeModifier动态设置Circle组件的fill、fillOpacity、stroke、strokeDashArray、strokeDashOffset、strokeLineCap、strokeOpacity、strokeWidth和antiAlias属性。

```
// xxx.ets
class MyCircleModifier implements AttributeModifier<CircleAttribute> {
  applyNormalAttribute(instance: CircleAttribute): void {
    // 填充颜色#707070，填充透明度0.5，边框颜色#2787D9，虚线样式[20]，起点偏移量15，端点样式为圆头，边框透明度0.5，边框宽度10，抗锯齿开启
    instance.fill("#707070")
    instance.fillOpacity(0.5)
    instance.stroke("#2787D9")
    instance.strokeDashArray([20])
    instance.strokeDashOffset("15")
    instance.strokeLineCap(LineCapStyle.Round)
    instance.strokeOpacity(0.5)
    instance.strokeWidth(10)
    instance.antiAlias(true)
  }
}

@Entry
@Component
struct CircleModifierDemo {
  @State modifier: MyCircleModifier = new MyCircleModifier()

  build() {
    Column() {
      Circle({ width: 150, height: 150 })
        .attributeModifier(this.modifier)
        .offset({ x: 20, y: 20 })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/KKC3l-bjSFO9cEGZ2g42OA/zh-cn_image_0000002826633829.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BC0AED06303DD1C2A896D6B6B2258C7584592CFCB1F8DD766B6F57DC382EF8B)
