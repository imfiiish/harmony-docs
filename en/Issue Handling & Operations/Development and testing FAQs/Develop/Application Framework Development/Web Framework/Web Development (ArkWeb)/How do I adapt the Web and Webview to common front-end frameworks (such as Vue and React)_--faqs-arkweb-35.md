---
title: "How do I adapt the Web and Webview to common front-end frameworks (such as Vue and React)?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-35
fileName: faqs-arkweb-35
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:53"
---
# How do I adapt the Web and Webview to common front-end frameworks (such as Vue and React)?

To interact with the Vue project, you can use the **runJavaScript** API and **javaScriptProxy** API.

- runJavaScript is used to asynchronously execute a JavaScript script and returns the result.
- javaScriptProxy is used to register a JavaScript object with a window object and invoke a method.
- You can mount the methods in the Vue to the document object of the JavaScript script to implement the interaction between the Vue and JavaScript script.

**Reference**

[runJavaScript](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript)

[javaScriptProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#javascriptproxy)
