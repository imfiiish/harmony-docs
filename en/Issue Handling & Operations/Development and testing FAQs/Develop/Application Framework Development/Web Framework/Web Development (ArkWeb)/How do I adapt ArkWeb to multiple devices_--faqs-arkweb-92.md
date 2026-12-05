---
title: "How do I adapt ArkWeb to multiple devices?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-92
fileName: faqs-arkweb-92
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:47:02"
---
# How do I adapt ArkWeb to multiple devices?

During web page development, use the **@media** query in the CSS, and set different styles based on different screen sizes. You can refer to Responsive Web Design (RWD), such as the percentage unit and viewport unit. In addition, you can use a mature frontend framework, in which components can adapt to multiple devices. For details, please refer to [Responsive Layout on Web](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-web-adaptation).

If the third-party web page has used the UA to adapt to the mobile device but the effect is incorrect on the HarmonyOS device, the possible cause is that the UA of the HarmonyOS device is not adapted. You can use [getUserAgent()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#getuseragent) on the ArkTS side to view the UA of a HarmonyOS device for adaptation, or use [setCustomUserAgent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setcustomuseragent10) to define the UA.

Reference

[Default User-Agent Structure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-default-useragent#default-user-agent-structure)

[setCustomUserAgent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#setcustomuseragent10)
