---
title: "How do I change the background color of the TextInput component in pressed state?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-124
fileName: faqs-arkui-124
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:04"
---
# How do I change the background color of the TextInput component in pressed state?

You can use dynamic attributes to set the background color. Customize classes to implement the **AttributeModifier** API and set **.attributeModifier()** for the component for binding. The sample code is as follows:

```
@Entry
@Component
struct Index {
  @State modifier: MyTextInputModifier = new MyTextInputModifier();

  build() {
    Row() {
      Column() {
        TextInput({ placeholder: 'test' })
          .width('80%')
          .height(100)
          .attributeModifier(this.modifier)
      }
      .width('100%')
    }
    .height('100%')
  }
}

class MyTextInputModifier implements AttributeModifier<TextInputAttribute> {
  applyNormalAttribute(instance: TextInputAttribute): void {
    instance.backgroundColor(Color.Grey);
  }

  applyPressedAttribute(instance: TextInputAttribute): void {
    instance.backgroundColor(Color.Blue);
  }
}
```

**Reference**

[Attribute Modifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier)
