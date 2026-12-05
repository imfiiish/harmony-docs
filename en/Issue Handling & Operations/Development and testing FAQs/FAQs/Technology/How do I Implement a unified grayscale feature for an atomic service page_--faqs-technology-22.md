---
title: "How do I Implement a unified grayscale feature for an atomic service page?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-technology-22
fileName: faqs-technology-22
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > FAQs > Technology"
updated: "2025-11-18 08:00:02"
---
# How do I Implement a unified grayscale feature for an atomic service page?

Call the [grayscale()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#grayscale) method to add a grayscale effect and achieve a unified grayscale feature.

The **grayscale()** method takes a number type parameter that defines the proportion of the grayscale conversion.

- 1.0: The window image is completely turned into grayscale.
- 0.0: The window image does not change.
- The effect changes linearly between 0.0 and 1.0.
  ```
  @Entry
  @Component
  struct Index {
    @State grayscaleValue: number = 0;
    build() {
      Column({ space: 20 }) {
        Flex()
        Image($r('app.media.app_icon'))
          .height(100)
        Row({ space: 20 }) {
          Button('Grayscale')
            .onClick(() => {
              this.grayscaleValue = 1;
            })
          Button('Restore')
            .onClick(() => {
              this.grayscaleValue = 0;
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
