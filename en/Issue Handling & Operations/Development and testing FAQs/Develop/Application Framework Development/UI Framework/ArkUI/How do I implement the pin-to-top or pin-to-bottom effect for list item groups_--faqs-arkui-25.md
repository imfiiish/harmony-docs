---
title: "How do I implement the pin-to-top or pin-to-bottom effect for list item groups?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-25
fileName: faqs-arkui-25
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:54"
---
# How do I implement the pin-to-top or pin-to-bottom effect for list item groups?

You can use the **sticky** attribute of the [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list) component together with the **ListItemGroup** component. Specifically, set the **sticky** attribute to **StickyStyle.Header** or **StickyStyle.Footer**, depending on the desired effect. The code snippet is as follows:

```
// xxx.ets
@Entry
@Component
struct ListItemGroupExample {
  private timeTable: TimeTable[] = [
    {
      title: 'Monday',
      projects: ['language', 'mathematics', 'English']
    },
    {
      title: 'Tuesday',
      projects: ['physics', 'chemistry', 'biology']
    },
    {
      title: 'Wednesday',
      projects: ['history', 'geography', 'politics']
    },
    {
      title: 'Thursday',
      projects: ['the fine arts', 'music', 'sport']
    }
  ]

  @Builder
  itemHead(text: string) {
    Text(text)
      .fontSize(20)
      .backgroundColor(0xAABBCC)
      .width("100%")
      .padding(10)
  }

  @Builder
  itemFoot(num: number) {
    Text('common' + num + "period")
      .fontSize(16)
      .backgroundColor(0xAABBCC)
      .width("100%")
      .padding(5)
  }

  build() {
    Column() {
      List({ space: 20 }) {
        ForEach(this.timeTable, (item: TimeTable) => {
          ListItemGroup({ header: this.itemHead(item.title), footer: this.itemFoot(item.projects.length) }) {
            ForEach(item.projects, (project: string) => {
              ListItem() {
                Text(project)
                  .width("100%")
                  .height(100)
                  .fontSize(20)
                  .textAlign(TextAlign.Center)
                  .backgroundColor(0xFFFFFF)
              }
            }, (item: string) => item)
          }
          .divider({ strokeWidth: 1, color: Color.Blue }) // The boundary line between each row
        })
      }
      .width('90%')
      .sticky(StickyStyle.Header | StickyStyle.Footer)
      .scrollBar(BarState.Off)
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
    .padding({ top: 5 })
  }
}

interface TimeTable {
  title: string;
  projects: string[];
}
```

The figure below shows the preview.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/RDywYc6OQnyFsxB9rAKwkQ/en-us_image_0000002530800653.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130708Z&HW-CC-Expire=31536000000&HW-CC-Sign=55271EF82BA3B3BD12EA489A068454D3136C9D75C36E0ACF36B5064A05076276)
