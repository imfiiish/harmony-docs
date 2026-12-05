---
title: "ArcScrollBar"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-arcscrollbar
fileName: ts-basic-components-arcscrollbar
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Scrolling and Swiping"
updated: "2026-12-02 11:58:39"
---
# ArcScrollBar

The **ArcScrollBar** component is designed to be used together with scrollable components such as [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist), [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), and [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow).

- This component is supported since API version 18. Updates will be marked with a superscript to indicate their earliest API version.
- When the width and height of the ArcScrollBar component are not set, the maxSize value specified in its parent component LayoutConstraint is used as the width and height. If the parent component of the ArcScrollBar component contains scrollable components, such as ArcList, List, Grid, Scroll, or WaterFlow, you are advised to set the width and height of the ArcScrollBar component. Otherwise, the width and height of the component may be infinite.
- This component can be used on phones, PCs, 2-in-1 devices, tablets, TVs, and wearables. In API version 22 and earlier versions, a compilation warning will be reported when this component is used on phones, PCs, 2-in-1 devices, tablets, and TVs, but the component can still run properly.

#### Child Components

Not supported

#### APIs

ArcScrollBar(options: ArcScrollBarOptions)

A constructor used to create an **ArcScrollBar** instance.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Circle

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ArcScrollBarOptions](#arcscrollbaroptions) | Yes | Parameters of the **ArcScrollBar** component. |

#### ArcScrollBarOptions

Represents the parameters used to construct an **ArcScrollBar** component.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Circle

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scroller | [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) | No | No | Scroller, which can be bound to scrollable components for scrolling control. |
| state | [BarState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#barstate) | No | Yes | State of the scrollbar. Default value: **BarState.Auto** |

**ArcScrollBar** must be bound to a scrollable component through **scroller** to achieve synchronization. Only a one-to-one binding is allowed between **ArcScrollBar** and a scrollable component.

#### Example

This example demonstrates how to synchronize **ArcScrollBar** with the [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll) component to implement an arc scrollbar.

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/pvCMUrShRYqj-ezsTvqfOw/en-us_image_0000002800271056.png?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=637FC5BCEC53F3550A9E7D4080718C1DA61138EF9A7A0A108CCBC3D53154319A)
