---
title: "ArkWeb_ProxyMethodWithResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-proxymethodwithresult
fileName: capi-web-arkweb-proxymethodwithresult
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:58:29"
---
# ArkWeb_ProxyMethodWithResult

```
typedef struct {...} ArkWeb_ProxyMethodWithResult
```

#### Overview

ArkWeb_ProxyMethodWithResult is a JavaScript proxy method struct with a return value. It extends the capabilities of ArkWeb_ProxyMethod and supports obtaining a return value after JavaScript calls a native method. Based on the method name and callback function, this struct adds the return value processing capability, making it suitable for scenarios where execution results need to be returned to the web frontend.

**Since**: 18

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**Header file**: [arkweb_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-type-h)

#### Total

#### Member Variables

| Name | Description |
| --- | --- |
| const char* methodName | Name of the native method injected into the JavaScript environment, used for calling the specified native method from the web frontend. This parameter must be a non-null pointer. It is recommended to use a name with clear business semantics to avoid conflicts with existing JavaScript methods. |
| [ArkWeb_OnJavaScriptProxyCallbackWithResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-type-h#arkweb_onjavascriptproxycallbackwithresult) callback | Callback function executed when JavaScript calls the native proxy method, used to process the method call and return the execution result. This parameter must be a valid function pointer and cannot be NULL. |
| void* userData | Pointer to the custom data, allocated and released by the caller. It must remain valid during callback execution and is used to pass business context or state objects in the callback. NULL if not passed. |
