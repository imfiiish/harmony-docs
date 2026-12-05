---
title: "How do I configure custom components to slide in and out from the bottom?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-179
fileName: faqs-arkui-179
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I configure custom components to slide in and out from the bottom?

**Question**

Custom components A and B need to deliver the following effects: When custom component A, displayed at the bottom of the screen by default, is touched, it is hidden, and custom component B slides in from the bottom; when custom component B is touched, it is hidden, and custom component A slides in from the bottom. How can the effects be achieved?

**Answer**

You can use the **transition** attribute to create component transition animations. Set the **type** parameter to specify the component transition type, which can be component addition, component deletion, or both; set the **translate** parameter to specify the translation of the component during transition. Note that the **transition** attribute must work with **animateTo**. The animation duration, curve, and delay follow the settings in **animateTo**. The sample code is as follows:

```
@Entry
@Component
struct ComponentTransition {
  @State flag: boolean = true;

  build() {
    Stack({ alignContent: Alignment.Bottom }) {
      if (this.flag) {
        ComponentChild1({ flag: $flag })
          .transition({ type: TransitionType.Insert,translate: { x: 0, y: 200 } })
      }
      if (!this.flag) {
        ComponentChild2({ flag: $flag })
          .transition({ type: TransitionType.Insert, translate: { x: 0, y: 200 } })
      }
    }.height('100%').width('100%')
  }
}

@Component
struct ComponentChild1 {
  @Link flag: boolean

  build() {
    Column() {
      Image($r('app.media.ic_banner01'))// path: resources\base\media
        .width('100%')
        .height(200)
        .onClick(() => {
          this.getUIContext().animateTo({ duration: 1000 }, () => {
            this.flag = !this.flag;
          })
        })
    }
  }
}

@Component
struct ComponentChild2 {
  @Link flag: boolean

  build() {
    Column() {
      Image($r('app.media.ic_banner02'))// path: resources\base\media
        .width('100%')
        .height(200)
        .onClick(() => {
          this.getUIContext().animateTo({ duration: 1000 }, () => {
            this.flag = !this.flag;
          })
        })
    }
  }
}
```

**Reference**

[Component Transition (transition)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component)
