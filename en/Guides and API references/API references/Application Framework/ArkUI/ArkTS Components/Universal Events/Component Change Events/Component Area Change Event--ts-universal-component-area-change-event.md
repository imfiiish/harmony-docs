---
title: "Component Area Change Event"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-area-change-event
fileName: ts-universal-component-area-change-event
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Events > Component Change Events"
updated: "2026-12-02 11:59:24"
---
# Component Area Change Event

The area change event is triggered when the component's size, position, or any other attribute that may affect its display area changes.

The initial APIs of this module are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.

The **onAreaChange** callback is specific to the current component only. There is no strict execution order or guarantee of constraints for the **onAreaChange** callbacks on ancestor or descendant components.

#### onAreaChange

onAreaChange(event: (oldValue: Area, newValue: Area) => void): T

Triggered when the component area changes in size or position due to layout updates.

This event is not triggered for render attribute changes caused by re-rendering, such as changes to [translate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#translate), [offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#offset), [markAnchor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#markanchor), [scale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#scale), or [transform](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#transform). In addition, if the component position is altered due to drawing changes, for example, through [bindSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#bindsheet), this event is also not triggered.

When a component is bound to both the **onAreaChange** event and the [position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#position) attribute, the **onAreaChange** event responds to changes in the **position** attribute of type [Position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#position), but does not respond to changes in the **position** attribute of type [Edges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edges12) or [LocalizedEdges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededges12).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | (oldValue: [Area](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#area8), newValue: [Area](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#area8)) => void | Yes | Position information of the target element. **oldValue** indicates the width and height of the target element as well as its coordinates relative to the parent element and the upper left corner of the page before the change. **newValue** indicates these dimensions and coordinates after the change. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Example

This example demonstrates how to set an area change event for a **Text** component. When the layout of the **Text** component changes, the **onAreaChange** event is triggered, allowing you to obtain relevant parameters.

```
// xxx.ets
@Entry
@Component
struct AreaExample {
  @State value: string = 'Text'
  @State sizeValue: string = ''

  build() {
    Column() {
      Text(this.value)
        .backgroundColor(Color.Green)
        .margin(30)
        .fontSize(20)
        .onClick(() => {
          this.value = this.value + 'Text'
        })
        .onAreaChange((oldValue: Area, newValue: Area) => {
          console.info(`Ace: on area change, oldValue is ${JSON.stringify(oldValue)} value is ${JSON.stringify(newValue)}`)
          this.sizeValue = JSON.stringify(newValue)
        })
      Text('new area is: \n' + this.sizeValue).margin({ right: 30, left: 30 })
    }
    .width('100%').height('100%').margin({ top: 30 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/u_dzZhhIRSSaGZs6DqCX-g/en-us_image_0000002800110928.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=80901CD1F08FA72BD12FE3A3592F486D2F33CF52B79E10F7EA7BDEE15B954D1D)
