---
title: "ArcListItem"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclistitem
fileName: ts-container-arclistitem
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Scrolling and Swiping"
updated: "2026-12-02 11:57:12"
---
# ArcListItem

A child component used to display items in an arc list. It must be used in conjunction with [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist).

- This component is supported since API version 18. Newly added content in later versions is marked with a superscript to indicate the version in which it was introduced.
- The parent component of this component can only be ArcList.
- When ArcListItem is used with LazyForEach, its child components are created when ArcListItem is created. When it is used with if/else or ForEach, or directly as a child component of the ArcList component, its child components are created when ArcListItem is laid out.
- This component is supported in Phone, PC/2in1, Tablet, TV, and Wearable devices. In API version 22 and earlier versions, using it on Phone, PC/2in1, Tablet, and TV generates a compile warning, but it can run normally.

#### Modules to Import

- **ArcListItemAttribute** is a key API for configuring the attributes of the **ArcListItem** component. In API version 21 and earlier versions, after importing the **ArcListItem** component, you need to manually import **ArcListItemAttribute**; otherwise, a compile error occurs. Since API version 22, after the compilation toolchain detects the import of the **ArcListItem** component, it automatically imports **ArcListItemAttribute**, with no need to manually import **ArcListItemAttribute**.
- If you manually import **ArcListItemAttribute**, the import statement is displayed as grayed out in DevEco Studio. In API version 21 and earlier versions, deleting the import statement causes a compile error. Since API version 22, deleting the import statement has no impact on functionality.

API version 21 and earlier:

```
import { ArcListItem, ArcListItemAttribute } from '@kit.ArkUI';
```

API version 22 and later:

```
import { ArcListItem } from '@kit.ArkUI';
```

#### Child Components

This component can contain a single child component.

#### APIs

ArcListItem()

Creates an item for the **ArcList** component.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Circle

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### autoScale

autoScale(enable: Optional<boolean>)

Sets whether to automatically scale the **ArcListItem**. When enabled, the **ArcListItem** automatically adjusts its display size based on its position in the arc list.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Circle

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enable | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<boolean> | Yes | Whether **ArcListItem** supports auto-scale display. The value **true** indicates support, and **false** indicates no support. Default value: **true**, which supports auto-scale display. |

#### swipeAction

swipeAction(options: Optional<SwipeActionOptions>)

Sets the swipe action of the **ArcListItem**.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Circle

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[SwipeActionOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem#swipeactionoptions9)> | Yes | Configuration options for the swipe-out operation of **ArcListItem**. For specific configuration, see **SwipeActionOptions**. If not set, the swipe-out operation is not configured. |

#### Example

This example demonstrates the visual differences when auto-scaling is enabled or disabled for child items in an **ArcList** component.

```
// xxx.ets
import { LengthMetrics, CircleShape } from '@kit.ArkUI';
// Starting from API version 22, you do not need to manually import ArcListAttribute and ArcListItemAttribute. For details, refer to the Modules to Import section of the ArcList and ArcListItem reference documents.
import { ArcList, ArcListItem, ArcListAttribute, ArcListItemAttribute } from '@kit.ArkUI';

@Entry
@Component
struct ArcListItemExample {
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
  private watchSize: string = '466px'; // Default watch size: 466 x 466
  private itemSize: string = '414px' // Item width

  @Builder
  buildList() {
    Stack() {
      Column() {
      }
      .width(this.watchSize)
      .height(this.watchSize)
      .clipShape(new CircleShape({ width: '100%', height: '100%' }))
      .backgroundColor(0x707070)

      ArcList({ initialIndex: 3}) {
        ForEach(this.arr, (item: number) => {
          ArcListItem() {
            Button('' + item, { type: ButtonType.Capsule })
              .width(this.itemSize)
              .height('70px')
              .fontSize('40px')
              .backgroundColor(0x17A98D)
          }
          .autoScale(item % 3 == 0 || item % 5 == 0)
        }, (item: number) => item.toString())
      }
      .space(LengthMetrics.px(10))
      .borderRadius(this.watchSize)
    }
    .width(this.watchSize)
    .height(this.watchSize)
  }

  build() {
    Column() {
      this.buildList();
    }
    .width('100%')
    .height('100%')
    .alignItems(HorizontalAlign.Center)
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/w89kf6OpTaWUaeersuj-LQ/en-us_image_0000002800111074.png?HW-CC-KV=V1&HW-CC-Date=20261205T130527Z&HW-CC-Expire=31536000000&HW-CC-Sign=48D595B3BCF77A55A6EE7FCC61A6041A8C8B18E1BA645A5BBA4903861F7FD121)
