---
title: "What should I do if the onClick event of the outer container cannot be blocked when stopPropagation is called in onTouch of a child container?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-471
fileName: faqs-arkui-471
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# What should I do if the onClick event of the outer container cannot be blocked when stopPropagation is called in onTouch of a child container?

Calling **stopPropagation** in the **onTouch** event callback affects only the bubbling upwards or downwards of touch events and cannot prevent the triggering of click events. In the following demo, calling **stopPropagation** in the child component only prevents the parent component from responding to the **onTouch** event and cannot prevent the triggering of the **onClick** event.

```
// xxx.ets
@Entry
@Component
struct TouchExample {
  @State text: string = '';

  build() {
    Column() {
      Button('Touch')
        .height(40)
        .width(100)
        .onTouch((event?: TouchEvent) => {
          console.info("child onTouch");
          event?.stopPropagation();
        })
      // Used to display the event trigger status
      Text(this.text)
    }
    .onTouch((event?: TouchEvent) => {
      // Since the child component called the stopPropagation interface, the onTouch event of the parent component cannot be triggered
      console.info("father onTouch");
    })
    .onClick(() => {
      // The child component called the stopPropagation interface but was unable to prevent the onClick event from being triggered. The parent component's onClick event was triggered as expected
      console.info("father onClick");
    })
    .width('100%')
    .padding(30)
  }
}
```
