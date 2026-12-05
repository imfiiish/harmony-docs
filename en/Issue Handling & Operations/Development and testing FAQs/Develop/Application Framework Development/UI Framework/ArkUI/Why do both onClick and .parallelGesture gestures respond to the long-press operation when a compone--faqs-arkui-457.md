---
title: "Why do both onClick and .parallelGesture gestures respond to the long-press operation when a component is bound to both of them?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-457
fileName: faqs-arkui-457
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# Why do both onClick and .parallelGesture gestures respond to the long-press operation when a component is bound to both of them?

**Symptom**

**OnClick** and **.parallelGesture** gestures bound to a component are combined into a parallel gesture group. When a long-press operation is performed, the system detects both the long-press gesture and the potential single-tap gesture (before the minimum duration required for the long press gesture is reached). As a result, both gestures are triggered.

```
@Entry
@Component
struct onClickAndParallelGestureProblematic {
  @State message: string = 'Multiple gestures, long-press here';

  build() {
    RelativeContainer() {
      Text(this.message)
        .id('TwoGestureHelloWorld')
        .fontSize($r('app.float.page_text_font_size'))
        .fontWeight(FontWeight.Bold)
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Center },
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })
        .onClick(() => {
          console.info('TapGesture--Click');
        })
        .parallelGesture(
          GestureGroup(GestureMode.Exclusive,
            LongPressGesture({ repeat: false })
              .onAction(() => {
                console.info('LongPressGesture--Long-press');
              })
          )
        )
    }
    .height('100%')
    .width('100%')
  }
}
```

**Solution**

To bind two mutually exclusive click and long-press gestures to the current component, while the gestures on the component also need to be recognized simultaneously with the gestures of the child node, you can refer to the following code. It binds those two gestures to a mutually exclusive gesture group and then binds the gesture group and child node gestures in parallel via the **.parallelGesture** method. The sample code is as follows:

```
@Entry
@Component
struct onClickAndParallelGestureSolution {
  @State message: string = 'Multiple gestures, long-press here';

  build() {
    RelativeContainer() {
      Text(this.message)
        .id('HelloWorld')
        .fontSize($r('app.float.page_text_font_size'))
        .fontWeight(FontWeight.Bold)
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Center },
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })
        .parallelGesture(
          GestureGroup(GestureMode.Exclusive,
            TapGesture({ count: 1, fingers: 1 })
              .onAction(() => {
                console.info('TapGesture--Click');
              }),
            LongPressGesture({ repeat: false })
              .onAction(() => {
                console.info('LongPressGesture--Long-press');
              })
          )
        )
    }
    .height('100%')
    .width('100%')
  }
}
```
