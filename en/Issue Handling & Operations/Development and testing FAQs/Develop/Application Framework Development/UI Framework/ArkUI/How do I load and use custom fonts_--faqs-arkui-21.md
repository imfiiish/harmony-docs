---
title: "How do I load and use custom fonts?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-21
fileName: faqs-arkui-21
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:53"
---
# How do I load and use custom fonts?

1. Use @ohos.font (Custom Font Registration).
2. Set the font family for the text. The code snippet is as follows:
  ```
  // xxx.ets
  import { Font } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct FontExample {
    @State message: string = 'Hello World';
  
    aboutToAppear() {
      // Register in black font
      let font: Font = this.getUIContext().getFont()
      font.registerFont({
        familyName: 'Condensed_Black', // Registered font name
        familySrc: '/font/Sans_Condensed_Black.ttf' // The font folder is at the same level as the pages directory
      })
  
      // Register in black oblique font
      font.registerFont({
        familyName: 'Condensed_Black_Italic', // Registered font name
        familySrc: '/font/Sans_Condensed_Black_Italic.ttf' // The font folder is at the same level as the pages directory
      })
    }
  
    build() {
      Column() {
        Text(this.message)
          .align(Alignment.Center)
          .fontSize(50)
          .fontFamily('Condensed_Black') // Use black font
        Text(this.message)
          .align(Alignment.Center)
          .fontSize(50)
          .fontFamily('Condensed_Black_Italic') // Use black oblique font
        Text(this.message)
          .align(Alignment.Center)
          .fontSize(50)
      }
      .width('100%')
      .margin({ top: 30 })
    }
  }
  ```

The figure below shows the preview.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/zx2BxwNOQRO9ghiUiiH40w/en-us_image_0000002194158888.png?HW-CC-KV=V1&HW-CC-Date=20261205T130708Z&HW-CC-Expire=31536000000&HW-CC-Sign=94712E648078468378E3ADC7F9C684CBBED00F0FFCF563C945A13350043FF409)
