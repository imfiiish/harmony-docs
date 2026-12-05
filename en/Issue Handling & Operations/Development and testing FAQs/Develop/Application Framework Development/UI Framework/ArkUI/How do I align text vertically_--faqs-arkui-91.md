---
title: "How do I align text vertically?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-91
fileName: faqs-arkui-91
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:03"
---
# How do I align text vertically?

You can set the width of the **Text** component to be the same as the font size to achieve the purpose. The code snippet is as follows:

```
@Entry
@Component
struct Index {
  private message: string = 'This document is suitable for beginners in application development. By building a simple application with page jump/return function, quickly understand the main files of the project directory and familiarize yourself with the application development process.';
  build() {
    Column() {
      Text(this.message)
        .fontSize(13)
        .width(13)
    }
  }
}
```
