---
title: "How do I avoid blank spaces when the Marquee component scrolls text for the first time?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-338
fileName: faqs-arkui-338
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I avoid blank spaces when the Marquee component scrolls text for the first time?

**Symptom**

When the **Marquee** component scrolls text, it causes blank space when the text scrolls to the beginning of the component. How can text scrolling be made to stop at the end of the component to avoid blank spaces?

**Solution**

Use the **Scroll** component instead of the **Marquee** component to implement text scrolling. The sample code is as follows:

```
@Entry
@Component
struct MarqueeScroll {
  @State textList: string[] = [
    'this is a test string1 this is a test string1',
    'this is a test string2 this is a test string2 this is a test string2',
    'this is a test string3 this is a test string3 this is a test string3 this is a test string3'
  ];
  @State count: number = 1;

  build() {
    Row() {
      Column() {
        myMarqueeCard({
          textList: $textList,
          updateList: () => {
            this.textList = [
              `This is test data${this.count++}This is test data${this.count++}`,
              `This is test data${this.count++}This is test data${this.count++}This is test data${this.count++}`,
              `This is test data${this.count++}This is test data${this.count++}This is test data${this.count++}This is test data${this.count++}`
            ];
          }
        })
      }
      .width('100%')
      .margin(20)
    }
    .height('100%')
  }
}

@Component
struct myMarqueeCard {
  @Link @Watch('handleNewList') textList: string[];
  @State list: string[] = [];
  scroller1: Scroller = new Scroller();
  scroller2: Scroller = new Scroller();
  scroller3: Scroller = new Scroller();
  updateList?: () => void;
  private intervalID?: number;

  handleNewList() {
    console.info(JSON.stringify(this.textList));
  }

  handleScroll(scroller: Scroller) {
    this.intervalID = setInterval(() => {
      const curOffset: OffsetResult = scroller.currentOffset();
      scroller.scrollTo({
        xOffset: curOffset.xOffset + 50, yOffset: curOffset.yOffset, animation: {
          duration: 1000,
          curve: Curve.Linear
        }
      });
      if (scroller.isAtEnd() && this.scroller1.isAtEnd() && this.scroller2.isAtEnd() && this.scroller3.isAtEnd() &&
      this.updateList) {
        this.scroller1.scrollTo({ xOffset: 0, yOffset: 0, animation: { duration: 0 } });
        this.scroller2.scrollTo({ xOffset: 0, yOffset: 0, animation: { duration: 0 } });
        this.scroller3.scrollTo({ xOffset: 0, yOffset: 0, animation: { duration: 0 } });
        this.updateList();
      }
    }, 500);
  }

  @Builder
  SingleText($$: SingleTextParams) {
    Scroll($$.scroller) {
      Row() {
        Text($$.text)
          .fontSize(30)
          .onAppear(() => {
            this.handleScroll($$.scroller);
          })
      }
    }
    .width(300)
    .scrollable(ScrollDirection.Horizontal)
    .enableScrollInteraction(false)
    .scrollBar(BarState.Off)
  }

  aboutToDisappear(): void {
    clearInterval(this.intervalID);
  }

  build() {
    Column() {
      this.SingleText({ text: this.textList[0], scroller: this.scroller1 })
      this.SingleText({ text: this.textList[1], scroller: this.scroller2 })
      this.SingleText({ text: this.textList[2], scroller: this.scroller3 })
    }
  }
}

class SingleTextParams {
  text: string = '';
  scroller: Scroller = new Scroller();
}
```
