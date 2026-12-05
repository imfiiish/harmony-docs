---
title: "How do I set the minimum and maximum font sizes for the Button component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-361
fileName: faqs-arkui-361
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I set the minimum and maximum font sizes for the Button component?

You can use the [labelStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#labelstyle10) attribute of the **Button** component to set its label text and font style. The sample code snippet is as follows:

```
@Entry
@Component
struct FontSizeButtonExample {
  @State text: string = 'hello';
  @State widthShortSize: number = 300;

  build() {
    Row() {
      Button(this.text)
        .width(this.widthShortSize)
        .height(100)
        //// Set the font size range to 20-40vp, Automatically adjust during actual rendering.
        .labelStyle({
          overflow: TextOverflow.Clip,
          maxLines: 1,
          minFontSize: 20,
          maxFontSize: 40,
          font: {
            size: 30,
            weight: FontWeight.Bolder,
            family: 'cursive',
            style: FontStyle.Italic
          }
        })
    }
  }
}
```

**Reference**

[Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button)
