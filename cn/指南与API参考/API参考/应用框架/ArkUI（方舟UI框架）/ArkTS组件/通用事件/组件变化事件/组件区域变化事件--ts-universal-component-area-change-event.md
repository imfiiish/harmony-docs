---
title: "组件区域变化事件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-component-area-change-event
fileName: ts-universal-component-area-change-event
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 通用事件 > 组件变化事件"
updated: "2026-11-30 07:22:55"
---
# 组件区域变化事件

组件区域变化事件指组件显示的尺寸、位置等发生变化时触发的事件，适用于需要监听组件布局变化并获取变化前后区域信息的场景，帮助开发者根据组件尺寸或位置变化及时更新页面内容或执行相关业务逻辑。

从API version 8开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

onAreaChange回调执行仅与本组件有关，不保证本组件与祖先组件或子孙组件上的onAreaChange回调之间存在固定的执行顺序。

#### onAreaChange

onAreaChange(event: (oldValue: Area, newValue: Area) => void): T

组件区域变化时触发该回调。仅会响应由布局变化所导致的组件大小、位置发生变化时的回调。

由绘制变化所导致的渲染属性变化不会响应回调，如[translate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-transformation#translate)、[offset](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-location#offset)、[markAnchor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-location#markanchor)、[scale](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-transformation#scale)、[transform](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-transformation#transform)。若组件自身位置由绘制变化决定也不会响应回调，如[bindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet)。

当组件同时绑定onAreaChange事件和[position](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-location#position)属性时，onAreaChange事件响应设置[Position](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#position)类型的position属性变化，不响应设置[Edges](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#edges12)和[LocalizedEdges](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#localizededges12)类型的position属性变化。

**元服务API：** 从API version 11开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| event | (oldValue: [Area](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#area8), newValue: [Area](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#area8)) => void | 是 | 组件区域变化时触发的回调，oldValue为目标元素变化之前的宽高以及目标元素相对父元素和页面左上角的坐标位置。newValue为目标元素变化之后的宽高以及目标元素相对父元素和页面左上角的坐标位置。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| T | 返回当前组件，可用于链式调用。 |

#### onAreaChange

onAreaChange(event: AreaChangeCallback, options?: AreaChangeOptions): T

组件区域变化时触发该回调，可通过[AreaChangeOptions](#areachangeoptions)中的expectedUpdateInterval设置触发回调的间隔。仅会响应由布局变化所导致的组件大小、位置发生变化时的回调。由绘制变化所导致的渲染属性变化不会响应回调，如[translate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-transformation#translate)、[offset](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-location#offset)、[markAnchor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-location#markanchor)、[scale](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-transformation#scale)、[transform](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-transformation#transform)。若组件自身位置由绘制变化决定也不会响应回调，如[bindSheet](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet)。

当组件同时绑定onAreaChange事件和[position](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-location#position)属性时，onAreaChange事件响应设置[Position](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#position)类型的position属性变化，不响应设置[Edges](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#edges12)和[LocalizedEdges](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#localizededges12)类型的position属性变化。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| event | [AreaChangeCallback](#areachangecallback) | 是 | onAreaChange事件的回调函数。组件显示的尺寸、位置发生变化时触发该回调。 |
| options | [AreaChangeOptions](#areachangeoptions) | 否 | 区域变化相关的配置参数，用于设置区域变化回调的计算时间间隔。可通过expectedUpdateInterval设置回调触发间隔，单位为ms；未传入options时，expectedUpdateInterval按照0处理。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| T | 返回当前组件，可用于链式调用。 |

#### AreaChangeCallback

type AreaChangeCallback = (oldValue: Area, newValue: Area) => void

组件区域变化事件的回调类型。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| oldValue | [Area](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#area8) | 是 | 区域变化前的信息，包括：目标元素的宽度、高度、相对于父元素的坐标和目标元素左上角在当前窗口坐标系中的位置坐标。 |
| newValue | [Area](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-types#area8) | 是 | 区域变化后的信息，包括：目标元素的宽度、高度、相对于父元素的坐标和目标元素左上角在当前窗口坐标系中的位置坐标。 |

#### AreaChangeOptions

区域变化相关的参数。

**起始版本：** 26.0.0

**模型约束：** 此接口仅可在Stage模型下使用。

**元服务API：** 从API版本26.0.0开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Full

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| expectedUpdateInterval | number | 否 | 是 | 区域变化的预期更新时间间隔，单位为ms。当该字段大于2^31-1时，取值为2^31-1；当该字段小于0或未设置时，取值为默认值1000。 默认值：1000 取值范围：[0, 2^31-1] |

#### 示例

#### 示例1（使用onAreaChange监听区域变化）

该示例通过Text组件设置组件区域变化事件，当Text布局变化时可以触发onAreaChange事件，获取相关参数。

```
// xxx.ets
@Entry
@Component
struct AreaExample {
  @State value: string = 'Text';
  @State sizeValue: string = '';

  build() {
    Column() {
      Text(this.value)
        .backgroundColor(Color.Green)
        .margin(30)
        .fontSize(20)
        .onClick(() => {
          this.value = this.value + 'Text';
        })
        .onAreaChange((oldValue: Area, newValue: Area) => {
          console.info(`Ace: on area change, oldValue is ${JSON.stringify(oldValue)} newValue is ${JSON.stringify(newValue)}`);
          this.sizeValue = JSON.stringify(newValue);
        })
      Text('new area is: \n' + this.sizeValue).margin({ right: 30, left: 30 })
    }
    .width('100%').height('100%').margin({ top: 30 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/8vMPHE8aSH2O0vPZcf-C2Q/zh-cn_image_0000002797993392.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E4DDA8B25D5DAC158F8BC16429225811A8A17A85D24225FFB33A84C7D53D6A7)

#### 示例2（使用onAreaChange自定义间隔监听区域变化）

该示例通过设置[expectedUpdateInterval](#areachangeoptions)，当Text布局变化时可以触发[onAreaChange](#onareachange-1)事件，达到间隔回调的效果。

从API版本26.0.0开始，新增[onAreaChange](#onareachange-1)、[AreaChangeCallback](#areachangecallback)和[AreaChangeOptions](#areachangeoptions)。

```
// xxx.ets
@Entry
@Component
struct AreaExample {
  @State value: string = 'Text';
  @State sizeValue: string = '';

  build() {
    Column() {
      Text(this.value)
        .backgroundColor(Color.Green)
        .margin(30)
        .fontSize(20)
        .onClick(() => {
          this.value = this.value + 'Text';
        })
        // 当设置expectedUpdateInterval时，区域变化的回调会按照设置的时间间隔触发。
        .onAreaChange((oldValue: Area, newValue: Area) => {
          console.info(`ACE: on area change, oldValue is ${JSON.stringify(oldValue)} newValue is ${JSON.stringify(newValue)}`);
          this.sizeValue = JSON.stringify(newValue);
        }, {expectedUpdateInterval: 1000})
      Text('new area is: \n' + this.sizeValue).margin({ right: 30, left: 30 })
    }
    .width('100%').height('100%').margin({ top: 30 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/7XdsMBwgS16humWiQnPfUg/zh-cn_image_0000002826633263.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121227Z&HW-CC-Expire=31536000000&HW-CC-Sign=0642B1860104F3EF296D11B164724603677FCFC3436E3EA302087530C3AB6AA5)
