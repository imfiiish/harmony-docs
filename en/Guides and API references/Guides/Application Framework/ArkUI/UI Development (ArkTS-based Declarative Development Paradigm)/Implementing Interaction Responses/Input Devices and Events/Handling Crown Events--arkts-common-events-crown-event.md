---
title: "Handling Crown Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-crown-event
fileName: arkts-common-events-crown-event
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Implementing Interaction Responses > Input Devices and Events"
updated: "2026-12-02 11:52:00"
---
# Handling Crown Events

The crown event, supported since API version 18, is triggered by the rotation of the watch crown and reports changes in the rotation angle based on the hardware sampling frequency.

Crown event distribution depends on the component focus within an app. Only the component that has focus can receive this event. Therefore, the component receiving this event must properly manage its focus state and listen for focus state changes through the [onFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event#onfocus) and [onBlur](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event#onblur) APIs. When a component that is receiving crown events loses focus, subsequent crown events are no longer sent to that component.

Some components already support interaction with the watch crown. For example, rotating the crown scrolls the scrollbar.

Currently, the following components support crown events by default: [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider), [DatePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker), [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker), [TimePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow), [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arclist), [Refresh](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh), and [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper).

Applications can also use the [onDigitalCrown](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-crown#ondigitalcrown) API to detect crown events.

The **event** parameter provides the following crown event information: timestamp, rotation angular velocity, rotation angle, and [crown action](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#crownaction18).

- Currently, only wearables support crown events.
- A component's capability to receive crown events depends on its focus status. If a component loses focus after receiving BEGIN, it cannot receive subsequent **UPDATE** and **END** events.

To enable a component to obtain information such as the rotation angle, use the **onDigitalCrown** API for receiving the crown event. The following example uses the **Text** component to illustrate how to develop a crown event and the precautions to take during development.

1. Ensure the component gains focus.
  Ensure that the component receiving the event gains focus. This can be achieved by using methods such as [focusable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focusable), [defaultFocus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#defaultfocus9), and [focusOnTouch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focusontouch9). For more detailed information about focus control, see the [focus control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus) document.
  ```
  Text(this.message)
    .fontSize(20)
    .fontColor(Color.White)
    .backgroundColor("#262626")
    .textAlign(TextAlign.Center)
    .focusable(true)
    .focusOnTouch(true)
    .defaultFocus(true)
  ```
2. Register the crown event callback.
  To receive a crown event, you need to register a crown event callback. When a crown event is triggered, the callback function is executed.
  ```
  .onDigitalCrown((event: CrownEvent) => {
  // ···
  })
  ```
3. Understand event fields.
  The crown event provides the timestamp, rotation angular velocity, rotation angle, and crown action. To prevent the event from bubbling up, use [stopPropagation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-crown#crownevent).
  ```
  event.stopPropagation();
  this.message = "CrownEvent\n\n" + JSON.stringify(event);
  hilog.debug(0x0000, 'Tag',
    "action:%{public}d, angularVelocity:%{public}f, degree:%{public}f, timestamp:%{public}f",
    event.action, event.angularVelocity, event.degree, event.timestamp);
  ```

**Complete Example**

```
// xxx.ets
import { hilog } from '@kit.PerformanceAnalysisKit';
@Entry
@Component
struct Index {
  @State message: string = 'onDigitalCrown';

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
              hilog.debug(0x0000, 'Tag',
                "action:%{public}d, angularVelocity:%{public}f, degree:%{public}f, timestamp:%{public}f",
                event.action, event.angularVelocity, event.degree, event.timestamp);
            })
        }.width("100%").height("100%")
      }.width("100%").height("100%")
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/rx7dZF6kSLemf_BGeaEqRQ/en-us_image_0000002800109302.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130420Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9F2136B6B4C497F17DF8BBE2E43E154279E26BC880B8A9A0F77C3EFBE16373D)
