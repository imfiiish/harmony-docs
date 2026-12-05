---
title: "How do I remove the fade-out effect on both ends of the Tabs components?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-56
fileName: faqs-arkui-56
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:00"
---
# How do I remove the fade-out effect on both ends of the Tabs components?

The **fadingEdge** attribute of the **Tabs** component specifies whether the tab fades out or is clipped when it exceeds the container width. This attribute is set to **true** by default. You can set this attribute to **false** to remove the fade-out effect.

```
// xxx.ets
@Entry
@Component
struct TabsOpaque {
  @State message: string = 'Hello World';
  private controller: TabsController = new TabsController();
  @State selfFadingFade: boolean = false; // Does the tab gradually disappear when it exceeds the width of the container? The default value is true.

  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End, controller: this.controller }) {
        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Pink)
        }.tabBar('pink')

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Yellow)
        }.tabBar('yellow')

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Blue)
        }.tabBar('blue')

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Green)
        }.tabBar('green')

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Green)
        }.tabBar('green')

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Green)
        }.tabBar('green')

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Green)
        }.tabBar('green')

        TabContent() {
          Column().width('100%').height('100%').backgroundColor(Color.Green)
        }.tabBar('green')
      }
      .vertical(false)
      .scrollable(true)
      .barMode(BarMode.Scrollable)
      .barHeight(80)
      .animationDuration(400)
      .onChange((index: number) => {
        console.info(index.toString());
      })
      .fadingEdge(this.selfFadingFade)
      .height('30%')
      .width('100%')
    }
    .padding({ top: '24vp', left: '24vp', right: '24vp' })
  }
}
```

**Reference**

[Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#attributes)

[Example 5: Setting Tab Bar Fading](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#example-5-setting-tab-bar-fading)
