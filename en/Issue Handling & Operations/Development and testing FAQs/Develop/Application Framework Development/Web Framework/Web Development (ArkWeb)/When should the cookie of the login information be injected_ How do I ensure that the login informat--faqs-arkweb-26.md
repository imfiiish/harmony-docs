---
title: "When should the cookie of the login information be injected? How do I ensure that the login information cookie can be injected into the web page that is just opened?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-26
fileName: faqs-arkweb-26
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:52"
---
# When should the cookie of the login information be injected? How do I ensure that the login information cookie can be injected into the web page that is just opened?

Use [webview.once](https://developer.huawei.com/consumer/en/doc/harmonyos-references/arkts-apis-webview-f#webviewonce) to register a one-time callback for web events of the specified type. Generally, injection can be performed after web initialization is complete.

```
import { webview } from '@kit.ArkWeb'

webview.once("webInited", () => {
  console.log("setCookie");
  webview.WebCookieManager.configCookie("https://www.example.com", 'a=b,c=d,e=f');
})

@Entry
@Component
struct WebComponent {
  controller: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Web({ src: 'www.example.com', controller: this.controller })
    }
  }
}
```
