---
title: "What should I do if the application keyboard is blocked and half of the text box is blocked?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/ffaqs-arkui-489
fileName: ffaqs-arkui-489
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# What should I do if the application keyboard is blocked and half of the text box is blocked?

To avoid component overlapping, the [safe area](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area) of the soft keyboard is set to 16 vp in the system specifications. Use the [offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentutils#offset) method to set the 16 vp spacing. The sample code is as follows:

```
import { BusinessError } from '@kit.BasicServicesKit';
import { ComponentContent } from '@kit.ArkUI';

class Params {
  text: string = '';

  constructor(text: string) {
    this.text = text;
  }
}

@Builder
function buildText(params: Params) {
  Column() {
    TextInput({ placeholder: 'input your word...' })
      .placeholderColor(Color.Grey)
      .placeholderFont({
        size: 14,
        weight: 400
      })
      .caretColor(Color.Blue)
      .fontColor(Color.Black)
  }
  .backgroundColor('#FFF0F0F0')
  .borderRadius(12)
  .height(350)
  .width('100%')
  .offset({
    x: 0,
    y: 16  // Popup window position, when y equals 16, it is just right.
  })
}

@Entry
@Component
struct Index {
  @State message: string = 'hello';

  build() {
    Row() {
      Column() {
        Button('click me')
          .onClick(() => {
            let uiContext = this.getUIContext();
            let promptAction = uiContext.getPromptAction();
            let contentNode = new ComponentContent(uiContext, wrapBuilder(buildText), new Params(this.message));
            try {
              promptAction.openCustomDialog(contentNode, {
                alignment: DialogAlignment.Bottom,
                offset: {
                  dx: 0,
                  dy: 0
                }
              });
            } catch (error) {
              let message = (error as BusinessError).message;
              let code = (error as BusinessError).code;
              console.error(`OpenCustomDialog args error code is ${code}, message is ${message}`);
            }
          })
      }
      .width('100%')
      .height('100%')
    }
    .height('100%')
  }
}
```
