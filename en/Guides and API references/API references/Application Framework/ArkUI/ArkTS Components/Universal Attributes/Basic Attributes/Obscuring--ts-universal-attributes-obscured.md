---
title: "Obscuring"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-obscured
fileName: ts-universal-attributes-obscured
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Basic Attributes"
updated: "2026-12-02 12:00:03"
---
# Obscuring

When needed, you can obscure content of a component.

The initial APIs of this module are supported since API version 10. Updates will be marked with a superscript to indicate their earliest API version.

#### obscured

obscured(reasons: Array<ObscuredReasons>): T

Sets how the component content is obscured.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| reasons | Array<[ObscuredReasons](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#obscuredreasons10)> | Yes | How the component content is obscured. Default value: **[]** This API is only available for the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) and [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) components. **NOTE** To obscure an image when it is being loaded, you must set the width and height of the **Image** component. Obscuring is not available for **Text** components that have child components or have any [styled string](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string) configured. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Example

This example demonstrates how to obscure the content of **Text** and **Image** components using the **obscured** API.

```
// xxx.ets
@Entry
@Component
struct ObscuredExample {
  build() {
    Row() {
      Column() {
        Text('Text not set obscured attribute').fontSize(10).fontColor(Color.Black)
        Text('This is an example for text obscured attribute.')
          .fontSize(30)
          .width('600px')
          .fontColor(Color.Black)
          .border({ width: 1 })
        Text('Image not set obscured attribute').fontSize(10).fontColor(Color.Black)
        // Replace $r('app.media.icon') with the image resource file you use.
        Image($r('app.media.icon'))
          .width('200px')
          .height('200px')
        Text('Text set obscured attribute').fontSize(10).fontColor(Color.Black)
        Text('This is an example for text obscured attribute.')
          .fontSize(30)
          .width('600px')
          .fontColor(Color.Black)
          .border({ width: 1 })
          .obscured([ObscuredReasons.PLACEHOLDER])
        Text('Image set obscured attribute').fontSize(10).fontColor(Color.Black)
        // Replace $r('app.media.icon') with the image resource file you use.
        Image($r('app.media.icon'))
          .width('200px')
          .height('200px')
          .obscured([ObscuredReasons.PLACEHOLDER])
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/_gkiIkjSQLWM5UAonRORbQ/en-us_image_0000002800110940.png?HW-CC-KV=V1&HW-CC-Date=20261205T130524Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F0937E7816D7112EB34D06980782D6ED731116D208DB86AE9D26267DB7EF4BD)
