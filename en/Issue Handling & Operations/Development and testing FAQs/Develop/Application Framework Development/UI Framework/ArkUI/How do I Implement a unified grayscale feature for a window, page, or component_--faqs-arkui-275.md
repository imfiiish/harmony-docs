---
title: "How do I Implement a unified grayscale feature for a window, page, or component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-275
fileName: faqs-arkui-275
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# How do I Implement a unified grayscale feature for a window, page, or component?

**Window**

You can call the [setWindowGrayScale()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setwindowgrayscale12) API of the window to implement a unified grayscale feature.

**Component/Page**

You can call the [grayscale()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#grayscale) method to add the grayscale effect, implementing a unified grayscale feature.

The **grayscale()** method takes a number type parameter that defines the proportion of the grayscale conversion. The value ranges from **0.0** to **1.0**. **0.0** means that the window image does not change, and 1.0 means that the window image is completely turned into grayscale. The effect changes linearly between 0.0 and 1.0.

The sample code is as follows:

```
@Entry
@Component
struct Index {
  @State grayscaleValue: number = 0;

  build() {
    Column({ space: 20 }) {
      Image($r("app.media.app_icon"))
        .height(100)
      Row({ space: 20 }) {
        Button("Set Gray")
          .onClick(() => {
            this.grayscaleValue = 1; // Set grayscale to 100%
          })
        Button("Restore")
          .onClick(() => {
            this.grayscaleValue = 0; // Set grayscale to 0%
          })
      }
    }
    .width("100%")
    .height("100%")
    .backgroundColor('#fcd473')
    .padding(10)
    .grayscale(this.grayscaleValue)
  }
}
```
