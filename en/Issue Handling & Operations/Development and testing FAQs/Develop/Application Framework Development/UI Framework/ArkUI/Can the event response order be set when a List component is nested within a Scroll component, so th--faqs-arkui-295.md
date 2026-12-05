---
title: "Can the event response order be set when a List component is nested within a Scroll component, so that the List does not respond to scroll events and the outer Scroll scrolls the entire layout?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-295
fileName: faqs-arkui-295
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# Can the event response order be set when a List component is nested within a Scroll component, so that the List does not respond to scroll events and the outer Scroll scrolls the entire layout?

You can achieve this effect by not setting a height for the **List** component. However, be aware that this will disable the lazy loading effect. You are advised to use the **nestedScroll** attribute of the **List** component to achieve nested scrolling effects.

The sample code is as follows:

```
@Component
export struct ScrollNestingList {
  build() {
    Scroll() {
      Column() {
        Text('This is the title')
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
        List() {
          ForEach(['1', '2', '3', '4', '5', '6', '7', '8', '9', '10'], (item: string) => {
            ListItem() {
              Text(item)
                .fontSize(50)
                .height(150)
            }
          }, (item: string) => item)
        }
        .nestedScroll({
          scrollForward: NestedScrollMode.PARENT_FIRST, // Triggering the parent scroll first when scrolling down
          scrollBackward: NestedScrollMode.SELF_FIRST  // When scrolling up, the current List is triggered first
        })
        .divider({
          strokeWidth: 1,
          color: Color.Gray
        })
        .edgeEffect(EdgeEffect.None)
        .height('100%')
        .width('100%')
      }
    }
    .width('100%')
    .height('100%')
  }
}
```
