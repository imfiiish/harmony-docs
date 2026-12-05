---
title: "How do I load a link with a hash (#) in the WebView?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-86
fileName: faqs-arkweb-86
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:47:02"
---
# How do I load a link with a hash (#) in the WebView?

Load the **src** of the **Web** component in the **'resource://rawfile/LoadWebLink.html#AAA'** format. For details, see the following code:

```
import { webview } from '@kit.ArkWeb';

@Entry
@Component
struct LoadWebLink {
  controller: webview.WebviewController = new webview.WebviewController();

  build() {
    RelativeContainer() {
      Web({ src: 'resource://rawfile/LoadWebLink.html#AAA', controller: this.controller })
    }
    .height('100%')
    .width('100%')
  }
}
```
