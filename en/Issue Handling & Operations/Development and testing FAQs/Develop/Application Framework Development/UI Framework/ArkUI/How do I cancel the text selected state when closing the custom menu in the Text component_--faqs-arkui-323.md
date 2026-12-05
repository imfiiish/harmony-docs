---
title: "How do I cancel the text selected state when closing the custom menu in the Text component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-323
fileName: faqs-arkui-323
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I cancel the text selected state when closing the custom menu in the Text component?

**Symptom**

When the **Text** component is bound to a custom menu with **bindSelectionMenu**, the menu pops up when selected text is long-pressed. However, after using **closeSelectionMenu** to close the custom menu, the text is still in the selected state.

**Solution**

To cancel the selected state under this scenario, you can use **selection** to reset the selected area. Specifically, when calling **closeSelectionMenu** to close the custom menu, reset the **start** and **end** of **selection** in the **onDisappear** callback to cancel the selected state. The sample code snippet is as follows:

```
@Entry
@Component
struct TextMenuUnchecked {
  controller: TextController = new TextController();
  options: TextOptions = { controller: this.controller };
  @State start: number = -1; // Unchecked state
  @State end: number = -1;

  build() {
    Column() {
      Column() {
        Text(undefined, this.options) {
          Span('Hello World')
          ImageSpan($r('app.media.app_icon'))
            .width(50)
            .height(50)
            .objectFit(ImageFit.Fill)
            .verticalAlign(ImageSpanAlignment.CENTER)
        }
        .selection(this.start, this.end)
        .copyOption(CopyOptions.InApp)
        // Long press to bring up a custom menu
        .bindSelectionMenu(TextSpanType.TEXT, this.buildCustomSelectionMenu, TextResponseType.LONG_PRESS, {
          onDisappear: () => {
            console.info(`Custom selection menu callback when closed`);
          },
          onAppear: () => {
            console.info(`Callback when custom selection menu pops up`);
          }
        })
        // When the selected area changes, trigger a callback to update the starting and ending subscripts of the selected area
        .onTextSelectionChange((selectionStart: number, selectionEnd: number) => {
          this.start = selectionStart;
          this.end = selectionEnd;
          console.info(`Text selection area change callback, selectionStart: ${selectionStart}, selectionEnd: ${selectionEnd}`);
        })
        .borderWidth(1)
        .borderColor(Color.Red)
        .width(200)
        .height(100)
      }
      .width('100%')
      .backgroundColor(Color.White)
      .alignItems(HorizontalAlign.Start)
      .padding(25)
    }
    .height('100%')
  }

  @Builder
  buildCustomSelectionMenu() {
    Column() {
      Menu() {
        MenuItemGroup() {
          MenuItem({
            startIcon: $r('app.media.app_icon'),
            content: 'Right Click Menu 1',
            labelInfo: ''
          })
            .onClick(() => { //When clicking on the custom menu, reset the starting and ending subscripts of the selected area
              this.start = -1;
              this.end = -1;
              try {
                this.controller.closeSelectionMenu();
              } catch (error) {
                let err = error as BusinessError;
                hilog.error(0x000, 'TextMenuUnchecked', `err code:${err.code},message${err.message}.`);
              }
            })
          MenuItem({ startIcon: $r('app.media.app_icon'), content: 'Select Mixed Menu 2', labelInfo: '' })
          MenuItem({ startIcon: $r('app.media.app_icon'), content: 'Select Mixed Menu 3', labelInfo: '' })
        }
      }
      .radius($r('sys.float.ohos_id_corner_radius_card'))
      .clip(true)
      .backgroundColor('#F0F0F0')
    }
  }
}
```
