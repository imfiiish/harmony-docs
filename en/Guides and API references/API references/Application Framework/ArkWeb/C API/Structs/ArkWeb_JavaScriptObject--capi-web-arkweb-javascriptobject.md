---
title: "ArkWeb_JavaScriptObject"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-javascriptobject
fileName: capi-web-arkweb-javascriptobject
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:58:22"
---
# ArkWeb_JavaScriptObject

```
typedef struct {...} ArkWeb_JavaScriptObject
```

#### Overview

The **ArkWeb_JavaScriptObject** struct is used to inject JavaScript code into a web page and obtain the execution result. It is suitable for scenarios where a native app needs to actively call JavaScript functions in a web page, read the web page state, or call web page APIs, simplifying the data interaction flow between the web and native app. Developers can use this struct to specify the JavaScript script content and length to be injected, register an execution completion callback, and pass custom context data through userData, thereby enabling data interaction between the web and native app.

**Since**: 12

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**Header file**: [arkweb_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const uint8_t* buffer | JavaScript code to inject. The length of this buffer must be consistent with the **size** parameter. |
| size_t size | Length of the JavaScript code, in bytes. Must be consistent with the actual length of **buffer**; otherwise, out-of-bounds access or truncation may occur. |
| [ArkWeb_OnJavaScriptCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-type-h#arkweb_onjavascriptcallback) callback | Callback invoked when JavaScript execution is complete. A callback function pointer. Passing NULL means no callback is required. |
| void* userData | Custom data to be carried in the callback. |
