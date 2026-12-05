---
title: "What should I do if a white screen is displayed when the loaddata method of WebView is used?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-57
fileName: faqs-arkweb-57
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:58"
---
# What should I do if a white screen is displayed when the loaddata method of WebView is used?

Different parameters in **loadData** have different effects. If the parameters are incorrect, a white screen may be displayed. If HTML contains invalid characters, for example, the number sign (#) in color: "#333" of the css file, HTML cannot be loaded. In this case, you need to use the method provided in the document to load local resources. The last two parameters must be assigned with spaces. For details, see [loadData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#loaddata).
