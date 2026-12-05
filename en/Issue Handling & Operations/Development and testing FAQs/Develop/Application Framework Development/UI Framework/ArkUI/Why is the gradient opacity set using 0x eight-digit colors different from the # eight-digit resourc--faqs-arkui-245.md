---
title: "Why is the gradient opacity set using 0x eight-digit colors different from the # eight-digit resource color values?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-245
fileName: faqs-arkui-245
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# Why is the gradient opacity set using 0x eight-digit colors different from the # eight-digit resource color values?

HarmonyOS supports the notation of 0x plus eight or six digits. When the opacity is set to **00**, the first two digits of opacity no longer carry over, which means **0x00333333** equals **0x333333**. This is equivalent to not setting any opacity, so there is no transparent effect. You are advised to use the RGBA notation to specify colors. The code snippet is as follows:

```
@Entry
@Component
struct ColorGradientExample {
  @State transparent: number | string = '#00333333';
  private bool: boolean = true;

  build() {
    Column({ space: 5 }) {
      Text('linearGradient')
        .fontSize(12)
        .width('90%')
        .fontColor(0xCCCCCC)
      Row()
        .width('90%')
        .height(150)
        .linearGradient({
          direction: GradientDirection.Bottom,
          colors: [[this.transparent, 0.0], [0x80000000, 1.0]]
        })
      Button('Switch color resources')
        .onClick(() => {
          if (this.bool) {
            this.transparent = 0x00333333;
            this.bool = false;
          } else {
            this.transparent = '#00333333';
            this.bool = true;
          }
        })
    }
    .justifyContent(FlexAlign.Center)
    .width('100%')
    .height('100%')
    .padding({ top: 5 })
  }
}
```

The figures below show the preview.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/tEv5o_h8Ql-UbxPHsF-DKw/en-us_image_0000002458749397.png?HW-CC-KV=V1&HW-CC-Date=20261205T130711Z&HW-CC-Expire=31536000000&HW-CC-Sign=18F796DDF2F196C168ACFEBDDCE1CF9B7B921D26FD82FD5AD7EF4B8EA7A1CB04)
