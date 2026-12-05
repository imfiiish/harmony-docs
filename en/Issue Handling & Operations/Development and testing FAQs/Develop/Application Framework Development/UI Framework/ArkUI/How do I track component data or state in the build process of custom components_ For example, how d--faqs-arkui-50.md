---
title: "How do I track component data or state in the build process of custom components? For example, how do I add log tracking for state variables in the build?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-50
fileName: faqs-arkui-50
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:59"
---
# How do I track component data or state in the build process of custom components? For example, how do I add log tracking for state variables in the build?

Use the @Watch callback to listen for changes in state variables. If the callback function is executed, it indicates that the UI using the state variable will be re-rendered during the next VSync signal.

The code snippet is as follows:

```
@Component
struct TotalView {
  @Prop @Watch('onCountUpdated') count: number = 0;
  @State total: number = 0;
  // @Watch callback
  onCountUpdated(propName: string): void {
    this.total += this.count;
  }

  build() {
    Text(`Total: ${this.total}`)
  }
}

@Entry
@Component
struct CountModifier {
  @State count: number = 0;

  build() {
    Column() {
      Button('add to basket')
        .onClick(() => {
          this.count++;
        })
      TotalView({ count: this.count })
    }
  }
}
```

**Reference**

[@Watch and Custom Component Update](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch#watch-and-custom-component-update)
