---
title: "Crown Event"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-crown
fileName: ts-universal-events-crown
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Events > Basic Input Events"
updated: "2026-12-02 11:59:54"
---
# Crown Event

A crown event is an event triggered when the crown of a wearable device is rotated. Event dispatch relies on component focus, and you can customize event handling through [focus events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event)d.

- The initial APIs of this module are supported since API version 18. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- Manual rotation of the crown will trigger the default interaction logic. For example, rotating the crown causes the scrollbar to scroll in the direction of the rotation.
- A component must have focus to receive crown events. Focus control can be managed using [focusable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focusable), [defaultFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#defaultfocus9), and [focusOnTouch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focusontouch9).
- This event is only supported on wearable devices.
- By default, the following components support crown events: [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider), [DatePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker), [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker), [TimePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow), [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist), [Refresh](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh), and [ArcSwiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arcswiper).

#### onDigitalCrown

onDigitalCrown(handler: Optional<Callback<CrownEvent>>): T

Called when the crown is rotated while the component has focus.

This API cannot be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | Optional<Callback<[CrownEvent](#crownevent)>> | Yes | [CrownEvent](#crownevent) object. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### CrownEvent

Defines a data structure for the crown event received by a component. It includes the timestamp, angular velocity, rotation angle, crown action, and event propagation disabling.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| timestamp | number | No | No | Timestamp. |
| angularVelocity | number | No | No | Angular velocity in degrees per second (°/s). |
| degree | number | No | No | Relative rotation angle. Unit: degrees Value range: [-360, 360] |
| action | [CrownAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#crownaction18) | No | No | Crown action. |
| stopPropagation | Callback<void> | No | No | Disables [event bubbling](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-basic-principles#event-bubbling) propagation. |

#### Example

This example demonstrates how to register a crown event on a component and receive event data.

```
// xxx.ets
@Entry
@Component
struct CityList {
  @State message: string = "onDigitalCrown";

  build() {
    Column() {
      Row() {
        Stack() {
          Text(this.message)
            .fontSize(20)
            .fontColor(Color.White)
            .backgroundColor("#262626")
            .textAlign(TextAlign.Center)
            .focusable(true)
            .focusOnTouch(true)
            .defaultFocus(true)
            .borderWidth(2)
            .width(223)
            .height(223)
            .borderRadius(110)
            .onDigitalCrown((event: CrownEvent) => {
              event.stopPropagation();
              this.message = "CrownEvent\n\n" + JSON.stringify(event);
              console.info(`action: ${event.action}, angularVelocity: ${event.angularVelocity}, degree: ${event.degree}, timestamp: ${event.timestamp}`);
            })
        }.width("100%").height("100%")
      }.width("100%").height("100%")
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/4O2tZO0qTVO8ZlA_U-2QJw/en-us_image_0000002800109302.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFCAC3FC2920D3C092CB3EA969BA6434ACA7C168E5A40493E88A89EF21D233F7)
