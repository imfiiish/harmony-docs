---
title: "How do I make the Grid component automatically adapt its height when the height is undetermined?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-241
fileName: faqs-arkui-241
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# How do I make the Grid component automatically adapt its height when the height is undetermined?

**Symptom**

In the page using the **Grid** component, the number of **GridItem** elements is not fixed and scrolling is not allowed. Ideally, the **Grid** component should automatically adapt its height to the content of the **GridItem** elements. However, in practice, it is found that:

1. The **Grid** component must be explicitly set with a fixed height, which is not feasible in the involved scenario.

2. Setting the **maxCount** attribute can achieve height adaptation, but it seems to be inconsistent with the documentation. In addition, because the number of **GridItem** elements is not fixed, this approach also does not meet the requirement.

3. Setting the height of the **Grid** component to **auto** also does not result in automatic height adaptation.

**Possible Causes**

The **Grid** component does not automatically adapt to the height of its child nodes. If the height is not set, it will be as high as its parent component.

**Solution**

Currently, there are two alternative solutions:

1. Replace the **Grid** component with a **List** component and set its **lanes** attribute for column division.

2. Dynamically calculate the height of the **GridItem** elements and then set the height of the **Grid** component accordingly.

The code snippet is as follows:

```
interface Item {
  text: string
  img: Resource
}

@Entry
@Component
struct Index {
  data: Item[] = [
    { text: 'aaa', img: $r('app.media.app_icon') },
    { text: 'bbb', img: $r('app.media.app_icon') },
    { text: 'ccc', img: $r('app.media.app_icon') },
    { text: 'ddd', img: $r('app.media.app_icon') },
    { text: 'eee', img: $r('app.media.app_icon') },
    { text: 'fff', img: $r('app.media.app_icon') },
    { text: 'ggg', img: $r('app.media.app_icon') },
    { text: 'hhh', img: $r('app.media.app_icon') },
    { text: 'jjj', img: $r('app.media.app_icon') },
    { text: 'kkk', img: $r('app.media.app_icon') }]
  // Calculate the number of rows in the grid
  getCategoryRowCount() {
    return Math.ceil(this.data.length / 4);
  }
  // Calculate the height of the grid based on the height of the item
  getCategoryViewHeight() {
    return `${68.33 * this.getCategoryRowCount()}vp`;
  }

  build() {
    Column() {
      Grid() {
        ForEach(this.data, (item: Item) => {
          GridItem() {
            Column() {
              Image(item.img)
                .width(40)
                .height(40)
              Text(item.text)
                .margin({ top: 2 })
                .fontSize(14)
                .textAlign(TextAlign.Center)
            }
          }
        }, (item: Item) => item.text)
      }
      .height(this.getCategoryViewHeight())
      .columnsTemplate('1fr 1fr 1fr 1fr')
      .columnsGap(10)
      .rowsGap(10)
      .margin({ top: 10 })
    }
    .padding(10)
    .width('100%')
  }
}
```
