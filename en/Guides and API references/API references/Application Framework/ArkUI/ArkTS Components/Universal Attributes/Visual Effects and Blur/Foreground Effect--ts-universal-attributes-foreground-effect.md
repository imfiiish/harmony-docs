---
title: "Foreground Effect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-foreground-effect
fileName: ts-universal-attributes-foreground-effect
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Visual Effects and Blur"
updated: "2026-12-02 12:00:04"
---
# Foreground Effect

You can set the foreground effect for a component.

The initial APIs of this module are supported since API version 12. Updates will be marked with a superscript to indicate their earliest API version.

#### foregroundEffect

foregroundEffect(options: ForegroundEffectOptions): T

Sets the foreground effect of the component.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ForegroundEffectOptions](#foregroundeffectoptions12) | Yes | Foreground effect settings, including the blur radius. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### ForegroundEffectOptions12+

Describes the foreground effect.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| radius | number | No | No | Blur radius. The value range is [0, +∞). This parameter takes effect only within the component scope. When it is used with other APIs, the effect beyond the component scope does not apply. |

#### Example

This example demonstrates how to set the foreground effect using **foregroundEffect**.

```
// xxx.ets
@Entry
@Component
struct Index {
  build() {
    Row() {
      // Replace $r("app.media.icon") with the image resource file you use.
      Image($r('app.media.icon'))
          .width(100)
          .height(100)
          .foregroundEffect({ radius: 20 })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

Below is how the component looks with the foreground effect applied.

**radius** indicates the blur radius. A larger value creates a more blurred effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/QV4TbcxBRryInXeYZpwBFg/en-us_image_0000002800110972.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CAA097581D1EA6D235EF3DC77953A36472B7D2D1DD5F74F8B34F6B892C8C456)
