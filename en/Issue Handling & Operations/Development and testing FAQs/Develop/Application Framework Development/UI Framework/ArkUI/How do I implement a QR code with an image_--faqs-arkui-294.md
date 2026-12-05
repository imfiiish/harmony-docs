---
title: "How do I implement a QR code with an image?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-294
fileName: faqs-arkui-294
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# How do I implement a QR code with an image?

Stack an **Image** component on top of a **QRCode** component using a stack layout. You should adjust the image size to avoid affecting the recognition of the QR code. The sample code is as follows:

```
@Entry
@Component
struct QRCodeWithImage {
  private value: string = 'hello world';

  build() {
    Stack() {
      QRCode(this.value)
        .width(200)
        .height(200)
      Image($r('app.media.app_icon'))
        .height(50)
        .width(50)
    }
    .height('100%')
    .width('100%')
  }
}
```
