---
title: "Shadow Effect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-shadow-effect
fileName: arkts-shadow-effect
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Animation > Animation Effects"
updated: "2026-12-02 11:51:25"
---
# Shadow Effect

The [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) API applies a shadow effect to the current component. This API supports two types of parameters, and you can configure [ShadowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadowoptions) to customize the shadow effect. In ShadowOptions mode, no shadow effect is produced when the alpha value of color is 0.

For the radius parameter of ShadowOptions, before API version 26.0.0, the valid range is [0, +∞). When the value is set to 0, no shadow is drawn (values less than 0 are treated as 0). Starting from API version 26.0.0, the valid range changes to (-∞, +∞), and no shadow is drawn when the value is less than 0.

```
@Entry
@Component
struct ShadowOptionDemo {
  build() {
    Row() {
      Column() {
        Column() {
          Text('shadowOption').fontSize(12)
        }
        .width(100)
        .aspectRatio(1)
        .margin(10)
        .justifyContent(FlexAlign.Center)
        .backgroundColor(Color.White)
        .borderRadius(20)
        .shadow({ radius: 10, color: Color.Gray })

        Column() {
          Text('shadowOption').fontSize(12)
        }
        .width(100)
        .aspectRatio(1)
        .margin(10)
        .justifyContent(FlexAlign.Center)
        .backgroundColor('#a8a888')
        .borderRadius(20)
        .shadow({
          radius: 10,
          color: Color.Gray,
          offsetX: 20,
          offsetY: 20
        })
      }
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/ERIxgYarSO2MTbW4B2PM0w/en-us_image_0000002828669173.png?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E73E523BBC3E117C39EA5A17077FB5A00A5A5C7F82BA6E2EED2786395BF6811)
