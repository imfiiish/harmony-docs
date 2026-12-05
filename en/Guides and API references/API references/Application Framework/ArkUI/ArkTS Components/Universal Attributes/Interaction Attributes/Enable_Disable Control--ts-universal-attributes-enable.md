---
title: "Enable/Disable Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-enable
fileName: ts-universal-attributes-enable
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Interaction Attributes"
updated: "2026-12-02 11:59:17"
---
# Enable/Disable Control

You can enable or disable a component to control whether it responds to user interactions. When a component is enabled, it can respond to the following events: [click event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click), [touch event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch), [drag event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop), [key event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-key), [focus event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-focus-event), [mouse event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-mouse-key), [axis event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-axis), [hover event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-hover), [accessibility hover event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-accessibility-hover-event), [gesture event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings), [focus axis event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-focus-axis), and [crown event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-crown).

The initial APIs of this module are supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

The **enabled** attribute takes effect only when the component is pressed. Changes to it during interaction will not be applied.

#### enabled

enabled(value: boolean): T

Sets whether the component responds to user interactions. If **enabled** is not set, the component responds to user interactions by default.

**Widget capability**: Since API version 9, this feature is supported in ArkTS widgets.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | boolean | Yes | Whether the component responds to user interactions, including clicks and touches. The value **true** means that the component responds to user interactions, and **false** means the opposite. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Example

This example demonstrates how to use **enabled** to set whether a button responds to user interactions.

```
// xxx.ets
@Entry
@Component
struct EnabledExample {
  build() {
    Flex({ justifyContent: FlexAlign.SpaceAround }) {
      // The button does not respond to clicks.
      Button('disable').enabled(false).backgroundColor(0x317aff).opacity(0.4)
      Button('enable').backgroundColor(0x317aff)
    }
    .width('100%')
    .padding({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/5pL3pOEbSaOFPqgggzCS2w/en-us_image_0000002828670799.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DEE49AA9DAC81A10C7DF787D659D092737BCBC8B2D3243C28BE19CE1D24B745)
