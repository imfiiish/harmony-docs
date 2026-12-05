---
title: "How do I enable the Web component to return to the previous web page following a swipe gesture?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-10
fileName: faqs-arkweb-10
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:49"
---
# How do I enable the Web component to return to the previous web page following a swipe gesture?

Override the **onBackPress** function to define the return logic and use the **accessBackward** or **accessStep(-1)** API provided by **WebViewController** to determine whether the return operation is allowed on the web page. The code snippet is as follows:

```
import { webview } from "@kit.ArkWeb";

@Entry
@Component
struct PageOne {
  pageInfos: NavPathStack = new NavPathStack();
  controller: webview.WebviewController = new webview.WebviewController();

  build() {
    NavDestination() {
      Column() {
        Web({ src: 'https://www.XXX.com/', controller: this.controller }) // It needs to be manually replaced with the actual website
      }
      .width('100%')
      .height('100%')
    }
    .title('pageOne')
    .onBackPressed(() => {
      if (this.controller.accessBackward()) { // Determine whether the web page can be navigated back
        this.controller.backward() // Navigate back to the previous webpage
        return true
      } else {
        const popDestinationInfo = this.pageInfos.pop(); // Pop the top element of the routing stack 
        return true;
      }
    }).onReady((context: NavDestinationContext) => {
      this.pageInfos = context.pathStack;
    })
  }
}
```

**Reference**

[accessBackward](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#accessbackward)

[accessStep](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#accessstep)
