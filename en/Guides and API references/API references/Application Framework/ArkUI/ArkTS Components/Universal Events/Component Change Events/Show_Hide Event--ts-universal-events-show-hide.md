---
title: "Show/Hide Event"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-show-hide
fileName: ts-universal-events-show-hide
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Events > Component Change Events"
updated: "2026-12-02 11:59:16"
---
# Show/Hide Event

The show/hide event is triggered when a component is attached to or detached from the component tree. It can be used to listen for lifecycle changes during component attach and detach, and to execute related business processing at the corresponding time.

The event is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### onAttach12+

onAttach(callback: Callback<void>): T

Triggered when this component is mounted to the component tree. Due to the following limitations, it is recommended that you use [onAppear](#onappear) instead of this callback.

- This callback is triggered before the component layout and rendering process.
- Modifying the component tree within the callback is prohibited, including initiating animations or altering the component structure through conditional statements like **if-else**.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | Yes | Callback function of the **onAttach** event, indicating that the component has been mounted to the component tree. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component, used for chained calls. |

#### onDetach12+

onDetach(callback: Callback<void>): T

Triggered when this component is detached from the component tree.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | Yes | Callback function of the **onDetach** event, indicating that the component has been unmounted from the component tree. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component, used for chained calls. |

#### onAppear

onAppear(event: () => void): T

Triggered when this component appears.

This callback may be called after the component layout and rendering process.

**Widget capability**: Since API version 9, this feature is supported in ArkTS widgets.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | () => void | Yes | Callback function of the **onAppear** event, which indicates that the component is displayed. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component, used for chained calls. |

#### onDisAppear

onDisAppear(event: () => void): T

Triggered when this component disappears.

**Widget capability**: Since API version 9, this feature is supported in ArkTS widgets.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | () => void | Yes | Callback function of the **onDisAppear** event, which indicates that the component is hidden. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component, used for chained calls. |

#### Example

This example demonstrates how to control the mounting and unmounting of a component using a button, triggering **onAttach** and **onDetach** events.

```
// xxx.ets
@Entry
@Component
struct AppearExample {
  @State isShow: boolean = true;
  @State changeAppear: string = 'Show/Hide';
  private myText: string = 'Text for onAppear';

  build() {
    Column() {
      Button(this.changeAppear)
        .onClick(() => {
          this.isShow = !this.isShow;
        }).margin(15)
      if (this.isShow) {
        Text(this.myText).fontSize(26).fontWeight(FontWeight.Bold)
          .onAttach(() => {
            this.getUIContext().getPromptAction().showToast({
              message: 'The text is shown',
              duration: 2000,
              bottom: 500
            })
          })
          .onDetach(() => {
            this.getUIContext().getPromptAction().showToast({
              message: 'The text is hidden',
              duration: 2000,
              bottom: 500
            })
          })
      }
    }.padding(30).width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/PcoHA_nRQaeR1cBtMlLF5g/en-us_image_0000002800270866.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCA33A8B93B1FE3DCAB7AB4D7017F992C4E289F4B452603924FC26F5DB512BAC)
