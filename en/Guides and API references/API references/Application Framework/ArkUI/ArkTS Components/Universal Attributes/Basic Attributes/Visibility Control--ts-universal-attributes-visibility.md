---
title: "Visibility Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-visibility
fileName: ts-universal-attributes-visibility
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Basic Attributes"
updated: "2026-12-02 11:59:38"
---
# Visibility Control

The visibility attribute controls whether a component is visible.

The initial APIs of this module are supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### visibility

visibility(value: Visibility): T

Sets the visibility of the component. If **visibility** is not set, the component is displayed by default.

**Widget capability**: Since API version 9, this feature is supported in ArkTS widgets.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Visibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#visibility) | Yes | Whether the component is visible. When appropriate, consider using [conditional rendering](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-ifelse) as a substitute. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Example

This example demonstrates how to use the **visibility** configuration to achieve different visibility control effects.

```
// xxx.ets
@Entry
@Component
struct VisibilityExample {
  build() {
    Column() {
      Column() {
        // The component is hidden and does not take up space in the layout.
        Text('None').fontSize(9).width('90%').fontColor(0xCCCCCC)
        Row().visibility(Visibility.None).width('90%').height(80).backgroundColor(0xAFEEEE)

        // The component is hidden but takes up space in the layout.
        Text('Hidden').fontSize(9).width('90%').fontColor(0xCCCCCC)
        Row().visibility(Visibility.Hidden).width('90%').height(80).backgroundColor(0xAFEEEE)

        // The component is visible, which is the default display mode.
        Text('Visible').fontSize(9).width('90%').fontColor(0xCCCCCC)
        Row().visibility(Visibility.Visible).width('90%').height(80).backgroundColor(0xAFEEEE)
      }.width('90%').border({ width: 1 })
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/A--vJ7PCTp-5dp-NuOTJfQ/en-us_image_0000002800110930.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=21206C6FD262918B5D4BBE292BD1EB072F88ABA63A37EA0524589CFD55B9D6E6)
