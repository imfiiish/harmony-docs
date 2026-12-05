---
title: "How do I address the issue where both a child component and its parent component trigger touch events when the user is interacting with only the child component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-244
fileName: faqs-arkui-244
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# How do I address the issue where both a child component and its parent component trigger touch events when the user is interacting with only the child component?

**Symptom**

When both a child component and its parent component have a touch event handler configured, both respond to touch interactions with the child component.

**Solution**

Call **event.stopPropagation()** in the **onTouch** function to prevent touch event bubbling. The code snippet is as follows:

```
@Entry
@Component
struct TouchExample {
  @State text: string = 'Parent component'
  @State parentComponentResponse: string = 'Response times of parent component'
  @State parentComponentResponseNum: number = 0
  @State childComponentResponse: string = 'Number of sub component responses'
  @State childComponentResponseNum: number = 0

  build() {
    Column() {
      Column(){
        Text(this.text).margin({bottom: 20})
        Text(this.parentComponentResponse + ':' + `${this.parentComponentResponseNum}`)
        Text(this.childComponentResponse + ':' + `${this.childComponentResponseNum}`)

        Button('child').height(40).width(100).margin({top: 20})
          .onTouch((e) => {
            this.childComponentResponseNum ++
            e.stopPropagation()
          })
      }
      .onTouch(() => {
        this.parentComponentResponseNum ++
      })
    }.width('100%').padding(30)
  }
}
```

**Reference**

**TouchEvent** in [Touch Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-touch).
