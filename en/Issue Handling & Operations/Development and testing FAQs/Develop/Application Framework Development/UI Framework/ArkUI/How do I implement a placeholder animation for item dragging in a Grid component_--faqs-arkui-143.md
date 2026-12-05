---
title: "How do I implement a placeholder animation for item dragging in a Grid component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-143
fileName: faqs-arkui-143
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I implement a placeholder animation for item dragging in a Grid component?

To implement a placeholder animation for item dragging in a **Grid** component, follow these steps:

1. Set the editMode(true) attribute for the Grid component to allow it to enter editing mode. Once the component is in editing mode, the grid items inside it can be dragged.
2. In the onItemDragStart callback, set the component to be displayed during dragging.
3. In the onItemDrop callback, obtain the initial position of the dragged item and the position to which the dragged item is dropped. Implement the logic to swap positions in the underlying array based on these positions.
  ```
  @Entry
  @Component
  struct GridExample {
    @State numbers: string[] = [];
    scroller: Scroller = new Scroller();
    @State text: string = 'drag';
  
    @Builder
    pixelMapBuilder() {
      Column() {
        Text(this.text)
          .fontSize(16)
          .backgroundColor(0xF9CF93)
          .width(80)
          .height(80)
          .textAlign(TextAlign.Center)
      }
    }
  
    aboutToAppear() {
      for (let i = 1; i <= 15; i++) {
        this.numbers.push(i + '');
      }
    }
  
    changeIndex(index1: number, index2: number) {
      // Swap array positions
      let temp = this.numbers[index1];
      this.numbers[index1] = this.numbers[index2];
      this.numbers[index2] = temp;
    }
  
    build() {
      Column({ space: 5 }) {
        Grid(this.scroller) {
          ForEach(this.numbers, (day: string) => {
            GridItem() {
              Text(day)
                .fontSize(16)
                .backgroundColor(0xF9CF93)
                .width(80)
                .height(80)
                .textAlign(TextAlign.Center)
                .onTouch((event: TouchEvent) => {
                  if (event.type === TouchType.Up) {
                    this.text = day;
                  }
                })
            }
          })
        }
        .columnsTemplate('1fr 1fr 1fr')
        .columnsGap(10)
        .rowsGap(10)
        .onScrollIndex((first: number) => {
          console.info(first.toString());
        })
        .width('90%')
        .backgroundColor(0xFAEEE0)
        .height(300)
        .editMode(true) // Set whether the Grid enters editing mode. When entering editing mode, you can drag and drop the GridItem inside the Grid component
        .onItemDragStart((event: ItemDragInfo, itemIndex: number) => { // When dragging the component bound to this event for the first time, a callback is triggered.
          return this.pixelMapBuilder(); //Set the image displayed during the drag and drop process.
        })
        // The component bound to this event can be used as a drag and drop release target. When the drag behavior stops within the scope of this component, a callback is triggered.
        .onItemDrop((event: ItemDragInfo, itemIndex: number, insertIndex: number, isSuccess: boolean) => {
          // Drag the starting position of itemIndex, drag the insertion position of insertIndex
          this.changeIndex(itemIndex, insertIndex)
        })
      }.width('100%').margin({ top: 5 })
    }
  }
  ```
