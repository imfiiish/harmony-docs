---
title: "How do I dynamically control the keyboard binding to different TextInput components?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-215
fileName: faqs-arkui-215
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# How do I dynamically control the keyboard binding to different TextInput components?

The visibility of the soft keyboard is related to the focus state of the bound **TextInput** component. You can transfer the focus between different **TextInput** components using **focusControl**, thereby causing the soft keyboard to show or hide based on the focused **TextInput** component. The code snippet is as follows:

```
@Entry
@Component
struct DynamicControlKeyboard {
  // Whether focus is on "key1" TextInput
  private flag: boolean = true;
  @Builder
  customKeyboardBuilder() {
    Row() {
      Text('Customize keyboard')
    }
    .justifyContent(FlexAlign.Center)
    .width('1260px')
    .height('1161px')
    .backgroundColor(Color.Brown)
  }
  build() {
    Column({space: 10}) {
      TextInput()
        .key('key1')
        .onAppear(() => {
          focusControl.requestFocus('key1');
        })
        .defaultFocus(true)
      TextInput()
        .key('key2')
        .customKeyboard(this.customKeyboardBuilder())
      Button('Switch TextInput')
        .onClick(() => {
          if (this.flag) {
            console.info('TextInput2 ==> ' + focusControl.requestFocus('key2'));
          } else {
            console.info('TextInput1 ==> ' + focusControl.requestFocus('key1'));
          }
          this.flag = !this.flag;
        })
      Button()
        .width(0)
        .height(0)
        .key('key3')
    }
    .padding({ top: 20 })
    .width('100%')
    .height('100%')
    .onClick(() => {
      focusControl.requestFocus('key3');
    })
  }
}
```

The figures below show the preview.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/8lgrRG2JTReIS_-0dEHe7Q/en-us_image_0000002426207326.png?HW-CC-KV=V1&HW-CC-Date=20261205T130710Z&HW-CC-Expire=31536000000&HW-CC-Sign=F00EE982F506270ED3DC7A2D59FB70C5AB35D8B100B2A5387019022345795C29)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/4oeaYL4zT2uQlQwphZ50MA/en-us_image_0000002426218940.png?HW-CC-KV=V1&HW-CC-Date=20261205T130710Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BCA791F7D622E746F12FE51771866F7D47FD9208EE1476ECCF3E1682DCCB41C)

**Reference**

[focusControl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-focus#focuscontrol9)
