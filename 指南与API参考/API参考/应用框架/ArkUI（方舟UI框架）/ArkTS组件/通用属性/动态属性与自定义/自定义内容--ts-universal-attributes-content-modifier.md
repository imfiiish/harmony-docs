---
title: "自定义内容"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-content-modifier
fileName: ts-universal-attributes-content-modifier
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 通用属性 > 动态属性与自定义"
updated: "2026-11-30 07:23:38"
---
# 自定义内容

支持通过样式builder自定义特定组件的内容区。

- 从API version 12开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。
- 本模块接口仅可在Stage模型下使用。

#### ContentModifier<T>

开发者需要自定义class实现ContentModifier接口。

#### applyContent

applyContent(): WrappedBuilder<[T]>

定制内容区的Builder。

**元服务API：** 从API version 12开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [WrappedBuilder<[T]>](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-wrapbuilder) | 组件的属性类，用来区别不同组件自定义内容区后所需要的不同信息，比如Button组件的ButtonConfiguration，Checkbox组件的CheckBoxConfiguration等。 |

**T参数支持范围:**

[ButtonConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-button#buttonconfiguration12对象说明)、[CheckBoxConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-checkbox#checkboxconfiguration12对象说明)、[DataPanelConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-datapanel#datapanelconfiguration12对象说明)、[TextClockConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textclock#textclockconfiguration12对象说明)、[ToggleConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-toggle#toggleconfiguration12对象说明)、[GaugeConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-gauge#gaugeconfiguration12对象说明)、[LoadingProgressConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-loadingprogress#loadingprogressconfiguration12对象说明)、[RadioConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-radio#radioconfiguration12对象说明)、[ProgressConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-progress#progressconfiguration12)、[RatingConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-rating#ratingconfiguration12对象说明)、[SliderConfiguration](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-slider#sliderconfiguration12对象说明)

**属性支持范围:**

支持通用属性[enabled](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-enable#enabled)，[contentModifier](#contentmodifiert)。

#### CommonConfiguration<T>

开发者需要自定义class实现ContentModifier接口。

**元服务API：** 从API version 12开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| enabled | boolean | 否 | 否 | 如果该值为true，则contentModifier可用，并且可以响应triggerChange等操作，如果设置为false，则不会响应triggerChange等操作。 |
| contentModifier | [ContentModifier<T>](#contentmodifiert) | 否 | 否 | 用于将用户需要的组件信息发送到自定义内容区。 |

#### 示例

通过ContentModifier实现自定义复选框样式的功能，用一个五边形复选框替换原本Checkbox的样式。如果选中，内部会出现红色三角图案，标题会显示选中字样；如果取消选中，红色三角图案消失，标题会显示非选中字样。

```
// xxx.ets
class MyCheckboxStyle implements ContentModifier<CheckBoxConfiguration> {
  selectedColor: Color = Color.White;

  constructor(selectedColor: Color) {
    this.selectedColor = selectedColor;
  }

  applyContent(): WrappedBuilder<[CheckBoxConfiguration]> {
    return wrapBuilder(buildCheckbox);
  }
}

@Builder
function buildCheckbox(config: CheckBoxConfiguration) {
  Column({ space: 10 }) {
    Text(config.name + (config.selected ? "（选中）" : "（非选中）"))
    Shape() {
      // 五边形复选框样式
      Path()
        .width(200)
        .height(60)
        .commands('M100 0 L0 100 L50 200 L150 200 L200 100 Z')
        .fillOpacity(0)
        .strokeWidth(3)
      // 红色三角图案样式
      Path()
        .width(10)
        .height(10)
        .commands('M50 0 L100 100 L0 100 Z')
        .visibility(config.selected ? Visibility.Visible : Visibility.Hidden)
        .fill(config.selected ? (config.contentModifier as MyCheckboxStyle).selectedColor : Color.Black)
        .stroke((config.contentModifier as MyCheckboxStyle).selectedColor)
        .margin({ left: 11, top: 10 })
    }
    .width(300)
    .height(200)
    .viewPort({
      x: 0,
      y: 0,
      width: 310,
      height: 310
    })
    .strokeLineJoin(LineJoinStyle.Miter)
    .strokeMiterLimit(5)
    .onClick(() => {
      // 点击后，触发复选框点击状态变化
      if (config.selected) {
        config.triggerChange(false);
      } else {
        config.triggerChange(true);
      }
    })
    .margin({ left: 150 })
  }
}

@Entry
@Component
struct Index {
  build() {
    Row() {
      Column() {
        Checkbox({ name: '复选框状态', group: 'checkboxGroup' })
          .select(true)
          .contentModifier(new MyCheckboxStyle(Color.Red))
          .onChange((value: boolean) => {
            console.info('Checkbox change is' + value);
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/YLJQ0RjKQXytXKNWZpHhww/zh-cn_image_0000002797993508.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121228Z&HW-CC-Expire=31536000000&HW-CC-Sign=85F299A3FA0705EE9AA14BEC891E5D6B1D79EC3CB809BAE722D5423D04BC3FD5)
