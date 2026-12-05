---
title: "How do I trigger onPageBegin and onPageEnd only when the Web component loads the URL for the first time?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-34
fileName: faqs-arkweb-34
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:52"
---
# How do I trigger onPageBegin and onPageEnd only when the Web component loads the URL for the first time?

Use the **onAppear** event to trigger **onPageBegin** and **onPageEnd** only when the URL is loaded for the first time. The sample code is as follows:

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct OnlyOnTheFirstTrigger {
  controller: webview.WebviewController = new webview.WebviewController();
  isFirst: boolean = false;

  build() {
    Column() {
      Web({
        src: 'www.example.com', controller: this.controller
      })
        .onAppear(() => {
          this.isFirst = true;
        })
        .onPageBegin(() => {
          if (this.isFirst) {
            this.isFirst = false;
            console.info('First page loading triggered');
          }
        })
    }
    .width('100%')
    .height('100%')
  }
}
```
