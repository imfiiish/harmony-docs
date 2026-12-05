---
title: "Pixel Units"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-pixel-units
fileName: ts-pixel-units
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Common Definitions"
updated: "2026-12-02 11:56:31"
---
# Pixel Units

ArkUI provides four pixel units, with vp as the reference data unit.

- The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- Directly using vp2px/px2vp/fp2px/px2fp/lpx2px/px2lpx may cause issues due to [ambiguous UI context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). The following APIs are deprecated since API version 18. You are advised to obtain a [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) instance via **getUIContext()** and then use the [vp2px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#vp2px12)/[px2vp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#px2vp12)/[fp2px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#fp2px12)/[px2fp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#px2fp12)/[lpx2px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#lpx2px12)/[px2lpx](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#px2lpx12) under **UIContext** to call instance-bound APIs.
- When no UI instance is created, vp2px/px2vp uses the default screen's virtual pixel ratio for conversion. In this scenario, if you need to replace this API with a UIContext-based one, refer to [Replacing Pixel Unit Conversion APIs with UIContext APIs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#replacing-pixel-unit-conversion-apis-with-uicontext-apis).

#### Basic Pixel Units

| Name | Description |
| --- | --- |
| px | Physical pixel unit of the screen. |
| vp | Pixel unit specific to the screen density. Pixels in this unit are converted into physical pixels of the screen based on the screen pixel density. This unit is used for values whose unit is not specified. **NOTE** The ratio of vp to px is subject to the screen pixel density. |
| fp | Font pixel, which is similar to vp and varies according to the system font size. |
| lpx | Logical pixel unit of the window. It is the ratio of the actual screen width to the logical width (configured by [designWidth](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#pages)). For example, if **designWidth** is set to **720** (default value), then 1 lpx is equal to 2 px for a screen with an actual width of 1440 physical pixels. |

#### vp2px(deprecated)

vp2px(value: number): number

Converts a value in units of vp to a value in units of px.

By default, the virtual pixel ratio of the screen hosting the current UI instance is used for unit conversion. If the UI instance cannot be identified, the virtual pixel ratio of the default screen is used instead, which may lead to unexpected conversion results.

This API is supported since API version 7 and deprecated since API version 18. You are advised to use [vp2px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#vp2px12) instead.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Value to convert. Value range: (-∞, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| number | Value after conversion. Value range: (-∞, +∞). |

#### px2vp(deprecated)

px2vp(value: number): number

Converts a value in units of px to a value in units of vp.

By default, the virtual pixel ratio of the screen hosting the current UI instance is used for unit conversion. If the UI instance cannot be identified, the virtual pixel ratio of the default screen is used instead, which may lead to unexpected conversion results.

This API is supported since API version 7 and deprecated since API version 18. You are advised to use [px2vp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#px2vp12) instead.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Value to convert. Value range: (-∞, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| number | Value after conversion. Value range: (-∞, +∞). |

#### fp2px(deprecated)

fp2px(value: number): number

Converts a value in units of fp to a value in units of px.

This API is supported since API version 7 and deprecated since API version 18. You are advised to use [fp2px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#fp2px12) instead.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Value to convert. Value range: (-∞, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| number | Value after conversion. Value range: (-∞, +∞). |

#### px2fp(deprecated)

px2fp(value: number): number

Converts a value in units of px to a value in units of fp.

This API is supported since API version 7 and deprecated since API version 18. You are advised to use [px2fp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#px2fp12) instead.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Value to convert. Value range: (-∞, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| number | Value after conversion. Value range: (-∞, +∞). |

#### lpx2px(deprecated)

lpx2px(value: number): number

Converts a value in units of lpx to a value in units of px.

This API is supported since API version 7 and deprecated since API version 18. You are advised to use [lpx2px](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#lpx2px12) instead.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Value to convert. Value range: (-∞, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| number | Value after conversion. Value range: (-∞, +∞). |

#### px2lpx(deprecated)

px2lpx(value: number): number

Converts a value in units of px to a value in units of lpx.

This API is supported since API version 7 and deprecated since API version 18. You are advised to use [px2lpx](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#px2lpx12) instead.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | number | Yes | Value to convert. Value range: (-∞, +∞). |

**Return value**

| Type | Description |
| --- | --- |
| number | Value after conversion. Value range: (-∞, +∞). |

#### Example

```
// xxx.ets
@Entry
@Component
struct Example {
  build() {
    Column() {
      Flex({ wrap: FlexWrap.Wrap }) {
        Column() {
          Text("width(220)")
            .width(220)
            .height(40)
            .backgroundColor(0xF9CF93)
            .textAlign(TextAlign.Center)
            .fontColor(Color.White)
            .fontSize('12vp')
        }.margin(5)

        Column() {
          Text("width('220px')")
            .width('220px')
            .height(40)
            .backgroundColor(0xF9CF93)
            .textAlign(TextAlign.Center)
            .fontColor(Color.White)
        }.margin(5)

        Column() {
          Text("width('220vp')")
            .width('220vp')
            .height(40)
            .backgroundColor(0xF9CF93)
            .textAlign(TextAlign.Center)
            .fontColor(Color.White)
            .fontSize('12vp')
        }.margin(5)

        Column() {
          Text("width('220lpx') designWidth:720")
            .width('220lpx')
            .height(40)
            .backgroundColor(0xF9CF93)
            .textAlign(TextAlign.Center)
            .fontColor(Color.White)
            .fontSize('12vp')
        }.margin(5)

        Column() {
          Text("width(vp2px(220) + 'px')")
            .width(this.getUIContext().vp2px(220) + 'px')
            .height(40)
            .backgroundColor(0xF9CF93)
            .textAlign(TextAlign.Center)
            .fontColor(Color.White)
            .fontSize('12vp')
        }.margin(5)

        Column() {
          Text("fontSize('12fp')")
            .width(220)
            .height(40)
            .backgroundColor(0xF9CF93)
            .textAlign(TextAlign.Center)
            .fontColor(Color.White)
            .fontSize('12fp')
        }.margin(5)

        Column() {
          Text("width(px2vp(220))")
            .width(this.getUIContext().px2vp(220))
            .height(40)
            .backgroundColor(0xF9CF93)
            .textAlign(TextAlign.Center)
            .fontColor(Color.White)
            .fontSize('12fp')
        }.margin(5)
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/AJ1oEjsaRUGfazzez3-CIg/en-us_image_0000002828671429.png?HW-CC-KV=V1&HW-CC-Date=20261205T130533Z&HW-CC-Expire=31536000000&HW-CC-Sign=467ECD4DD8FB275E2BBD0B1839D4D4C436325CF8105C5792A7AB7EA2842BB6E2)
