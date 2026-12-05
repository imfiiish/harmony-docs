---
title: "How do I disable the pull-down refresh feature of the Refresh component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-386
fileName: faqs-arkui-386
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I disable the pull-down refresh feature of the Refresh component?

**Question**

How to temporarily disable or enable the pull-down refresh feature of the **Refresh** component?

**Solution**

You can set [pullDownRatio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh#pulldownratio12) to 0 to disable the pull-down refresh feature.

The sample code is as follows:

```
@Entry
@Component
struct Index {
  @State isRefreshing: boolean = false;
  @State arr: String[] = ['0', '1', '2', '3', '4', '5'];
  @State downRatio: number = 1;

  build() {
    Column() {
      Refresh({ refreshing: $$this.isRefreshing }) {
        Column() {
          Row({ space: 10 }) {
            Button('Disable pull-down refresh')
              .onClick(() => {
                this.downRatio = 0;
              })
            Button('Enable pull-down refresh')
              .onClick(() => {
                this.downRatio = 1;
              })
          }

          List() {
            ForEach(this.arr, (item: string) => {
              ListItem() {
                Text('' + item)
                  .width('70%')
                  .height(80)
                  .fontSize(16)
                  .margin(10)
                  .textAlign(TextAlign.Center)
                  .borderRadius(10)
                  .backgroundColor(0xFFFFFF)
              }
            }, (item: string) => item)
          }
          .onScrollIndex((first: number) => {
            console.info(first.toString());
          })
          .width('100%')
          .height('100%')
          .alignListItem(ListItemAlign.Center)
          .scrollBar(BarState.Off)
        }
      }
      .onRefreshing(() => {
        setTimeout(() => {
          this.isRefreshing = false;
        }, 2000)
        console.info('onRefreshing test');
      })
      .pullDownRatio(this.downRatio)
      .backgroundColor(0x89CFF0)
      .refreshOffset(64)
      .pullToRefresh(true)
    }
  }
}
```
