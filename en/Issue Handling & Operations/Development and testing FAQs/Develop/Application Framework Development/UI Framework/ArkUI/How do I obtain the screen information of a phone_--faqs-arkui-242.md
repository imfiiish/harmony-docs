---
title: "How do I obtain the screen information of a phone?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-242
fileName: faqs-arkui-242
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# How do I obtain the screen information of a phone?

Refer to the following code to obtain the screen width and height. For details about all properties of a **Display** instance, see [@ohos.display (Display)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display).

```
import { display } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';
  private screenWidth: number = 0;
  private screenHeight: number = 0;

  aboutToAppear() {
    try {
      this.screenWidth = display.getDefaultDisplaySync().width;
      this.screenHeight = display.getDefaultDisplaySync().height;
    } catch (e) {
      console.error('Fail with code: ' + JSON.stringify(e));
    }
  }

  build() {
    Row() {
      Column() {
        Text('---->width: ' + this.screenWidth)
        Text('---->height: ' + this.screenHeight)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```
