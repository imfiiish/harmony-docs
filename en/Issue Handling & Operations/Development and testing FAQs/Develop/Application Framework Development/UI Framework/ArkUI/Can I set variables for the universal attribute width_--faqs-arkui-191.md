---
title: "Can I set variables for the universal attribute width?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-191
fileName: faqs-arkui-191
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# Can I set variables for the universal attribute width?

Yes. The following is an example:

```
@Entry
@Component
struct Page1 {
  @State message: string = 'Hello';
  @State widthNum: number = 300;

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .width(this.widthNum)
          .backgroundColor(Color.Blue)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

The following animation shows the display effects.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/TCLeWhDhRIGF2e1WTISWNg/en-us_image_0000002194158632.png?HW-CC-KV=V1&HW-CC-Date=20261205T130710Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF0953366C03625E95B23CD2A4CB1A13F8CF62E8D8925092A93A5ECAA5AC8F98)
