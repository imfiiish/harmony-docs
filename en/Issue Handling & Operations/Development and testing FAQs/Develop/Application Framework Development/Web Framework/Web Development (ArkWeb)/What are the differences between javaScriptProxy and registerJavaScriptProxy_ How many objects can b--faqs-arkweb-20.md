---
title: "What are the differences between javaScriptProxy and registerJavaScriptProxy? How many objects can be registered?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-20
fileName: faqs-arkweb-20
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:51"
---
# What are the differences between javaScriptProxy and registerJavaScriptProxy? How many objects can be registered?

In terms of features, both **javaScriptProxy** and **javaScriptProxy** can inject a **JavaScript** object into a window object and call the method of the object in the window object.

In terms of APIs, **javaScriptProxy** is a method of the **Web** component, and **registerJavaScriptProxy** is a method of the **WebviewController**.

In terms of registered objects, the former can register only one object, and the latter can register multiple objects.

In terms of the lifecycle, **javaScriptProxy** is called during **Web** component initialization, and **registerJavaScriptProxy** is called after **Web** component initialization.

For details, see [javaScriptProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#javascriptproxy) and [registerJavaScriptProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#registerjavascriptproxy).
