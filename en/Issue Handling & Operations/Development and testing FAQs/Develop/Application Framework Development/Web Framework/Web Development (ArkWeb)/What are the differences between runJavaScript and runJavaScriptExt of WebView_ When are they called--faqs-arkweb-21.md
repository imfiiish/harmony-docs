---
title: "What are the differences between runJavaScript and runJavaScriptExt of WebView? When are they called in the page lifecycle (such as onPageShow and onPageEnd)?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-21
fileName: faqs-arkweb-21
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:51"
---
# What are the differences between runJavaScript and runJavaScriptExt of WebView? When are they called in the page lifecycle (such as onPageShow and onPageEnd)?

Both **runJavaScript** and **runJavaScriptExt** can execute JavaScript scripts asynchronously and return the result using callback or promise.

The difference is that the script execution result returned by [runJavaScript](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript) can only be a string, while the type returned by [runJavaScriptExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascriptext10) can be [JsMessageType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#jsmessagetype10), including the string and array types.

Parameters of **runJavaScript**.

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| script | string | Yes | JavaScript script. |
| callback | AsyncCallback<string> | Yes | Callback used to return the result. Returns **null** if the JavaScript script fails to be executed or no value is returned. |

Parameters of **runJavaScriptExt**.

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| script | string | Yes | JavaScript script. |
| callback | AsyncCallback<[JsMessageExt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-jsmessageext)> | Yes | Callback used to return the result. |

In terms of invoking time, both of them need to be called after **loadUrl** is complete, for example, in **onPageEnd**.
