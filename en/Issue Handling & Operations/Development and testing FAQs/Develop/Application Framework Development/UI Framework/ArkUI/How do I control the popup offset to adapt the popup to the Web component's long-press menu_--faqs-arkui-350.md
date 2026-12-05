---
title: "How do I control the popup offset to adapt the popup to the Web component's long-press menu?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-350
fileName: faqs-arkui-350
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# How do I control the popup offset to adapt the popup to the Web component's long-press menu?

Since the **WebView** component does not support binding to **Popup**, it is necessary to add a transparent placeholder component at the same layer as the **Popup** carrier. You can add a component with the size of 0 (on the same layer) in front of the **WebView** component to host **bindPopup**. According to the UX specifications, the long-press menu should have a margin of 7 vp on both the left and right to ensure it stays within the screen bounds. The sample code is as follows:

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct BindPopupOffset {
  controller: webview.WebviewController = new webview.WebviewController();
  private result: WebContextMenuResult | undefined = undefined;
  @State linkUrl: string = '';
  @State offsetX: number = 0;
  @State offsetY: number = 0;
  @State showMenu: boolean = false;

  @Builder
  menuBuilder() {
    Menu() {
      MenuItem({
        content: 'copy picture',
      })
        .width(100)
        .height(50)
        .onClick(() => {
          this.result?.copyImage();
          this.showMenu = false;
        })
      MenuItem({
        content: 'cut'
      })
        .width(100)
        .height(50)
        .onClick(() => {
          this.result?.cut();
          this.showMenu = false;
        })
    }
    .width(150)
    .backgroundColor('#eeeeee')
  }

  build() {
    Column() {
      Row()
        .width(0)
        .height(0)
        .position({ x: 0, y: 0 })
        .bindPopup(this.showMenu,
          {
            builder: this.menuBuilder(),
            enableArrow: false,
            placement: Placement.LeftTop,
            targetSpace: 0,
            shadow: {
              radius: 0
            },
            offset: {
              x: this.offsetX - 7,
              y: this.offsetY
            },
            mask: false,
            onStateChange: (e) => {
              if (!e.isVisible) {
                this.showMenu = false;
                this.result?.closeContextMenu();
              }
            }
          })

      // index.html It should include elements that trigger the contextmenu event.
      Web({ src: $rawfile('index.html'), controller: this.controller })//Trigger custom pop ups
        .onContextMenuShow((event) => {
          if (event) {
            this.result = event.result;
            this.showMenu = true;
            this.offsetX = Math.max(this.getUIContext().px2vp(event?.param.x() ?? 0) - 0, 0);
            this.offsetY = Math.max(this.getUIContext().px2vp(event?.param.y() ?? 0) - 0, 0);
          }
          return true;
        })
    }
  }
}
```
