---
title: "ArcScrollBar"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-arcscrollbar
fileName: ts-basic-components-arcscrollbar
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 滚动与滑动"
updated: "2026-11-30 07:22:03"
---
# ArcScrollBar

弧形滚动条组件ArcScrollBar，适用于圆形屏幕等需要弧形滚动条的场景，用于配合可滚动组件使用，如[ArcList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-arclist)、[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)、[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)、[Scroll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll)、[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)。

- 该组件从API version 18开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。
- 未设置宽高时，ArcScrollBar采用父组件LayoutConstraint中的maxSize作为尺寸。若父组件存在可滚动组件，如ArcList、List、Grid、Scroll、WaterFlow，建议设置ArcScrollBar宽高，否则尺寸可能为无穷大。
- 该组件支持在Phone、PC/2in1、Tablet、TV、Wearable设备上使用。API version 22及以前版本，在Phone、PC/2in1、Tablet、TV上使用会编译告警，但可以正常运行。

#### 子组件

不包含子组件。

#### 接口

ArcScrollBar(options: ArcScrollBarOptions)

ArcScrollBar的构造函数。

**元服务API：** 从API version 18开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Circle

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| options | [ArcScrollBarOptions](#arcscrollbaroptions) | 是 | ArcScrollBar的配置参数，用于指定绑定的可滚动组件控制器和滚动条状态。 |

#### ArcScrollBarOptions

ArcScrollBar的构造函数参数。

**元服务API：** 从API version 18开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.ArkUI.ArkUI.Circle

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| scroller | [Scroller](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll#scroller) | 否 | 否 | 可滚动组件的控制器，用于与可滚动组件进行绑定。设置前需先创建Scroller对象，并传入对应可滚动组件。 |
| state | [BarState](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#barstate) | 否 | 是 | 滚动条状态，取值包括BarState.Off（0，不显示）、BarState.Auto（1，按需显示，触摸时显示，2s后消失）、BarState.On（2，常驻显示）。 默认值：BarState.Auto |

ArcScrollBar与可滚动组件需通过scroller进行绑定后方能实现联动，且ArcScrollBar与可滚动组件仅限于一对一的绑定方式。

#### 示例

该示例通过ArcScrollBar与[Scroll](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-scroll)组件联动，设置了弧形外置滚动条。

```
import { ArcScrollBar } from '@kit.ArkUI';

@Entry
@Component
struct ArcScrollBarExample {
  private scroller: Scroller = new Scroller();
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];

  build() {
    Stack({ alignContent: Alignment.Center }) {
      Scroll(this.scroller) {
        Flex({ direction: FlexDirection.Column }) {
          ForEach(this.arr, (item: number) => {
            Row() {
              Text(item.toString())
                .width('80%')
                .height(60)
                .backgroundColor('#3366CC')
                .borderRadius(15)
                .fontSize(16)
                .textAlign(TextAlign.Center)
                .margin({ top: 5 })
            }
          }, (item: number) => item.toString())
        }.margin({ right: 15 })
      }
      .width('90%')
      .scrollBar(BarState.Off)

      ArcScrollBar({ scroller: this.scroller, state: BarState.Auto })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/DmGlfJ5eTTGpuloDsmx8kw/zh-cn_image_0000002798153534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121229Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD3E74089AC07922D4B16C74DAF15472C68C9AE6A754496D510487B8734F297B)
