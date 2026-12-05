---
title: "How do I properly render the returned HTML containing mathematical formulas to the page?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-97
fileName: faqs-arkweb-97
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:47:03"
---
# How do I properly render the returned HTML containing mathematical formulas to the page?

Currently, HarmonyOS does not provide a dedicated mathematical formula rendering component. You can use the **WebView** component to load web pages that support mathematical formula rendering.

The sample code is as follows:

```
import { webview } from "@kit.ArkWeb"

@Component
export struct CourseLearning {
  private webviewController: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Web({ src: $rawfile('Mathematics.html'), controller: this.webviewController })
        .domStorageAccess(true)
        .javaScriptAccess(true)
    }
  }
}
```

For details about the HTML provided in the sample code, see [Mathematics.html](https://gitcode.com/HarmonyOS_Samples/faqsnippets/blob/b39fe4e5abece291bdac1b844563003b397ce87d/ArkWebKit/entry/src/main/resources/rawfile/Mathematics.html).
