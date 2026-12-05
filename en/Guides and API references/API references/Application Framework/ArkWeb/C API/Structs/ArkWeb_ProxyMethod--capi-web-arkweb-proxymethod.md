---
title: "ArkWeb_ProxyMethod"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-proxymethod
fileName: capi-web-arkweb-proxymethod
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:58:25"
---
# ArkWeb_ProxyMethod

```
typedef struct {...} ArkWeb_ProxyMethod
```

#### Overview

ArkWeb_ProxyMethod is a struct that defines a JavaScript proxy method. It supports secure communication between JavaScript and native code, and is suitable for scenarios where native capabilities need to be called from a web page. This struct specifies the basic information of a native method that can be called from JavaScript, consisting of three fields: the method name, the corresponding native callback pointer, and the custom data to carry. Multiple ArkWeb_ProxyMethod instances can be combined into an ArkWeb_ProxyObject, which is injected into a web page as an object, allowing web apps to conveniently access native device capabilities.

**Since**: 12

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**Header file**: [arkweb_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* methodName | Pointer to the method name to be injected. |
| [ArkWeb_OnJavaScriptProxyCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-type-h#arkweb_onjavascriptproxycallback) callback | Callback triggered when JavaScript calls this method through a Proxy object, used to handle method calls from JavaScript. The callback can access the parameters (dataArray) passed in from JavaScript and execute the corresponding native logic. |
| void* userData | Pointer to the user data used in a callback. |
