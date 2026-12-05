---
title: "Z-order Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-z-order
fileName: ts-universal-attributes-z-order
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Basic Attributes"
updated: "2026-12-02 11:59:58"
---
# Z-order Control

A component's z-order determines its stacking order relative to its sibling components within the same container.

The initial APIs of this module are supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### zIndex

zIndex(value: number): T

Sets the stacking order of the component.

**Widget capability**: Since API version 9, this feature is supported in ArkTS widgets.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Stacking order of the component relative to its sibling components in a container. The components with a larger **zIndex** value cover those with a smaller one. When dynamically changing zIndex does not involve adding or removing sibling nodes, the components are sorted stably based on their previous stack level. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Example

#### Example 1: Setting the Component Stacking Order

This example demonstrates how to set the stacking order of components using **zIndex**.

```
// xxx.ets
@Entry
@Component
struct ZIndexExample {
  build() {
    Column() {
      Stack() {
        // Components in the Stack container overlap, with later-defined components are on top by default. Components with higher zIndex values appear in front of those with lower zIndex values.
        // Set the zIndex value of Text1 to 2.
        Text('1, zIndex(2)')
          .size({ width: '40%', height: '30%' }).backgroundColor(0xbbb2cb)
          .zIndex(2)
        // Set the zIndex value of Text2 to 1.
        Text('2, default zIndex(1)')
          .size({ width: '70%', height: '50%' }).backgroundColor(0xd2cab3).align(Alignment.TopStart)
          .zIndex(1)
        // Set the zIndex value of Text3 to 0.
        Text('3, zIndex(0)')
          .size({ width: '90%', height: '80%' }).backgroundColor(0xc1cbac).align(Alignment.TopStart)
          .zIndex(0)
      }.width('100%').height(200)
    }.width('100%').height(200)
  }
}
```

Display of child components in the **Stack** container when **zIndex** is not set

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/1XwbSCW_RmGe-CtBNj53dw/en-us_image_0000002828670759.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=B339A3B8BDFF72802E7DB5775A6B6E8EFA47A4086018C18A8DA3242E5B85AFEC)

Display of child components in the **Stack** container when **zIndex** is set

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/PbWD37wVTrCWmhMmjz-ehQ/en-us_image_0000002800270876.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AD44913C98C9E09D986DE74979FEAD52CF9C179B192EC303CA46D37EB187EC1)

#### Example 2: Dynamically Modifying the zIndex Attribute

This example demonstrates dynamically modifying the **zIndex** attribute on a **Button** component.

```
// xxx.ets
@Entry
@Component
struct ZIndexExample {
  @State zIndex_ : number = 0
  build() {
    Column() {
      // Clicking the Button component changes the zIndex value. Components are sorted stably based on their previous stacking order.
      Button("change Text2 zIndex")
        .onClick(()=>{
          this.zIndex_ = (this.zIndex_ + 1) % 3;
        })
      Stack() {
        // Set the zIndex value of Text1 to 1.
        Text('1, zIndex(1)')
          .size({ width: '70%', height: '50%' }).backgroundColor(0xd2cab3).align(Alignment.TopStart)
          .zIndex(1)
        // Set the zIndex value of Text2 to the default value 0.
        Text('2, default zIndex(0), now zIndex:' + this.zIndex_)
          .size({ width: '90%', height: '80%' }).backgroundColor(0xc1cbac).align(Alignment.TopStart)
          .zIndex(this.zIndex_)
      }.width('100%').height(200)
    }.width('100%').height(200)
  }
}
```

Effect without clicking the **Button** component to change **zIndex**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/7H3ctGIfTF2obWLkokRQBw/en-us_image_0000002800110938.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA17909A6F5E6205D7F5D502679C2FB6E3428C2F7B4318D49795A0512F3C07F1)

Effect after clicking the **Button** component to dynamically change **zIndex** so that **Text1** and **Text2** have the same **zIndex** value

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/WsRhDDfCTVCa0YOsCuKlWg/en-us_image_0000002828550829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2AFACE7DCC18BE6451DB4C1F77958D4A678FE87B09A2784B24E65FEB3B4A818)

Effect after the **Button** component is clicked to dynamically change **zIndex** so that **Text2** has a higher **zIndex** value than **Text1**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/akd5fH3JRtmc4s59_OU8aw/en-us_image_0000002828670761.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=108FBEEDB42014EA5BE8F2015718755347B11E383596A4CC3A83E99280F8C3E0)

#### Example 3: Setting zIndex for Components in Different Containers

This example shows how to set **zIndex** for components in different containers. **Text1**, **Text2**, and **Text3** are placed in separate **Stack** containers. Although **Text3** has the smallest **zIndex** value, **Text1** and **Text2** cannot be displayed above **Text3**.

```
// xxx.ets
@Entry
@Component
struct ZIndexExample {
  build() {
    Stack() {
      Stack() {
        // Set the zIndex value of Text1 to 2.
        Text('1, zIndex(2)')
          .size({ width: '40%', height: '30%' }).backgroundColor(0xbbb2cb)
          .zIndex(2)
        // Set the zIndex value of Text2 to 1.
        Text('2, default zIndex(1)')
          .size({ width: '70%', height: '50%' }).backgroundColor(0xd2cab3).align(Alignment.TopStart)
          .zIndex(1)
      }.width('100%').height(200)

      Stack() {
        // zIndex cannot take effect across different container components. Text3 will be displayed on the top.
        // Set the zIndex value of Text3 to 0.
        Text('3, zIndex(0)')
          .size({ width: '90%', height: '80%' }).backgroundColor(0xc1cbac).align(Alignment.TopStart)
          .zIndex(0)
      }.width('100%').height(200)
    }.width('100%').height(200)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/GMvPC9pRThatWK7UiGUz_w/en-us_image_0000002800270878.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=766EDC404DE73ACD84ADA9F20F946987F4F48D6ED2CF48B5DDF59FB7625E61C2)
