---
title: "Event Monopolization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-monopolize-events
fileName: ts-universal-attributes-monopolize-events
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Interaction Attributes > Touch Interaction Control"
updated: "2026-12-02 12:00:27"
---
# Event Monopolization

Event monopolization determines whether a component exclusively handles events, including built-in events and custom click, touch, or gesture events.

When a component with event monopolization is the first to respond to an interaction, only the events defined on this component will be triggered, and other components within the same window will not respond to the interaction.

The initial APIs of this module are supported since API version 11. Updates will be marked with a superscript to indicate their earliest API version.

#### monopolizeEvents

monopolizeEvents(monopolize: boolean): T

Sets whether the component exclusively handles events.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| monopolize | boolean | Yes | Whether the component exclusively handles events. **true**: The component exclusively handles events. **false**: The component does not exclusively handle events. Default value: **false**. **NOTE** 1. If a component is exclusively handling events after a finger is pressed on it, and another finger is pressed before the first finger is lifted, the component continues to exclusively handle events while interacting with the second finger. The same case applies to a third and more fingers. 2. If a component is bound through [parallelGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings#parallelgesture) to a gesture, for example, [pan gesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture), that can also be triggered by its child component, and the child component has event monopolization and is the first to respond, then the parent will not respond to the gesture. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Example

This example demonstrates how to set **monopolizeEvents** to determine whether a component exclusively handles events.

```
// xxx.ets
@Entry
@Component
struct Index {
  @State message: string = 'set monopolizeEvents false';
  @State messageOut: string = ' ';
  @State messageInner: string = ' ';
  @State monopolize: boolean = false;

  build() {
    Column() {
      Text(this.message)
        .fontSize(22)
        .margin(10)
      Text(this.messageOut)
        .fontSize(22)
        .margin(10)
      Text(this.messageInner)
        .fontSize(22)
        .margin(10)
      Button('clean')
        .fontSize(22)
        .margin(10)
        // Change the value of the column's monopolizeEvents attribute through the button's click event.
        .onClick(() => {
          this.messageOut = " "
          this.messageInner = " "
        })
      Button('change monopolizeEvents')
        .fontSize(22)
        .margin(10)
        // Change the value of the column's monopolizeEvents attribute through the button's click event.
        .onClick(() => {
          this.monopolize = !this.monopolize
          if (!this.monopolize) {
            this.message = "set monopolizeEvents false"
          } else {
            this.message = "set monopolizeEvents true"
          }
        })
      Column() {
        Column() {
        }
        // When this.monopolize is true, clicking the inner column triggers only a touch event on it, but not on the outer column.
        // When this.monopolize is false, clicking the inner column triggers a touch event on it and the outer column.
        .monopolizeEvents(this.monopolize)
        .width('100%')
        .height('40%')
        .backgroundColor(Color.Blue)
        // Bind the inner column to the touch event.
        .onTouch((event: TouchEvent) => {
          if (event.type == TouchType.Down) {
            console.info("inner column touch down")
            this.messageInner = "inner column touch down"
          }
        })
      }
      .backgroundColor(Color.Gray)
      .height('100%')
      .width('100%')
      // Bind the outer column to the touch event.
      .onTouch((event) => {
        if (event.type == TouchType.Down) {
          console.info("outside column touch down")
          this.messageOut = "outside column touch down"
        }
      })
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/boWHrrLxRsOe2dIa0O8_gQ/en-us_image_0000002800270934.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=6938F085CF5C1F5BCF883C870F7CB9C32E82D8209DFA1EA95FA4383B8AB20DC4)
