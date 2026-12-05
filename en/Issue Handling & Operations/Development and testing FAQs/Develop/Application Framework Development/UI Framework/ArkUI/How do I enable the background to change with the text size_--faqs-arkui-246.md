---
title: "How do I enable the background to change with the text size?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-246
fileName: faqs-arkui-246
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# How do I enable the background to change with the text size?

You can enable the component to automatically adjust its width based on the length of the text. The code snippet is as follows:

```
@Entry
@Component
struct Index {
  @State message: string = 'Hello World';

  build() {
    Column() {
      Row() {
        Text(this.message)
      }
      .backgroundImage($r('app.media.startIcon'))
      .backgroundImageSize({
        width: '100%',
        height: '100%'
      })
      .height(100)
      .border({
        width: 3,
        color: Color.Pink
      })

      TextInput()
        .onChange((value: string) => {
          this.message = value;
        })
    }
  }
}
```
