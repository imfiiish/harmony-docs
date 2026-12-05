---
title: "Focus Event"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event
fileName: ts-universal-focus-event
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Events > Interaction Response Events"
updated: "2026-12-02 11:59:38"
---
# Focus Event

A focus event is triggered when the page focus moves between components. It can be used to process related logic within the component.

- The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- Sequential keyboard navigation is not supported for nested scrollable components.
- Components that have default interaction logic, such as [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) and [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), are focusable by default. Other components, such as [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) and [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image), are not focusable by default. Only focusable components can trigger a focus event. To enable a component to be focusable, set its [focusable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focusable) attribute to **true**.
- Container components that can gain focus, such as [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack) and [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row), are not focusable if they do not have any focusable child components. When configured with an **onClick** event or a single-finger tap gesture, the component implicitly becomes focusable if the **focusable** attribute is not explicitly set.
- For details about focus development and component focusability, see [Implementing Focus Support](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-focus-event).

#### onFocus

onFocus(event: () => void): T

Triggered when the current component obtains focus.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | () => void | Yes | Callback function of **onFocus**, indicating that the component has gained focus. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### onBlur

onBlur(event:() => void): T

Triggered when the current component loses focus.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | () => void | Yes | Callback function of **onBlur**, which indicates that the component has lost focus. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Example

This example demonstrates how components gain and lose focus. The colors of the buttons change when they gain or lose focus.

```
// xxx.ets
@Entry
@Component
struct FocusEventExample {
  @State oneButtonColor: string = '#0066FF'
  @State twoButtonColor: string = '#87CEFA'
  @State threeButtonColor: string = '#90EE90'

  build() {
    Column({ space: 20 }) {
      // Activate the focus by pressing **Tab** on an external keyboard and navigate it among the three buttons using the up/down arrow keys. The focused button receives a color highlight, which disappears when focus moves away.
      Button('First Button')
        .backgroundColor(this.oneButtonColor)
        .width(260)
        .height(70)
        .fontColor(Color.Black)
        .focusable(true)
        .onFocus(() => {
          this.oneButtonColor = '#FFFFFF'
        })
        .onBlur(() => {
          this.oneButtonColor = '#0066FF'
        })
      Button('Second Button')
        .backgroundColor(this.twoButtonColor)
        .width(260)
        .height(70)
        .fontColor(Color.Black)
        .focusable(true)
        .onFocus(() => {
          this.twoButtonColor = '#FFFFFF'
        })
        .onBlur(() => {
          this.twoButtonColor = '#87CEFA'
        })
      Button('Third Button')
        .backgroundColor(this.threeButtonColor)
        .width(260)
        .height(70)
        .fontColor(Color.Black)
        .focusable(true)
        .onFocus(() => {
          this.threeButtonColor = '#FFFFFF'
        })
        .onBlur(() => {
          this.threeButtonColor = '#90EE90'
        })
    }.width('100%').margin({ top: 20 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/gg5DN7OoRMy92ozJKFf8cg/en-us_image_0000002828550813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3FB84C30232F21D8761EBE7411D0C6DC0B6FAD18DB380A4C85D5609B4B8C287)
