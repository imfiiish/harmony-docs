---
title: "How do I implement a multi-column layout using the List component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-27
fileName: faqs-arkui-27
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:55"
---
# How do I implement a multi-column layout using the List component?

To implement a multi-column layout using the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component, set its **lanes** attribute, which defines the number of columns along the cross axis. The sample code snippet is as follows:

```
// xxx.ets
@Entry
@Component
struct ListExample {
  @State arr: string[] = ['1', '2', '3', '4', '5', '6', '7', '8', '9'];

  build() {
    Column() {
      List() {
        ForEach(this.arr, (item: string) => {
          ListItem() {
            Row() {
              Text(item)
                .fontColor(Color.Red)
                .fontSize(40)
            }
          }
          .width('100%')
          .border({
            width: 1,
            color: Color.Black,
            radius: 5
          })
        })
      }
      .lanes(3)
      .alignListItem(ListItemAlign.Center)
    }
    .padding({ top: 30 })
  }
}
```

The figure below shows the preview.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/0spLbnFsRo-xdSkGMpwrJw/en-us_image_0000002194158740.png?HW-CC-KV=V1&HW-CC-Date=20261205T130708Z&HW-CC-Expire=31536000000&HW-CC-Sign=0974E3467ABEE5AC937F75A39AE67E9FA5660426D2A7BC2DC32B6B4ADFCE7446)
