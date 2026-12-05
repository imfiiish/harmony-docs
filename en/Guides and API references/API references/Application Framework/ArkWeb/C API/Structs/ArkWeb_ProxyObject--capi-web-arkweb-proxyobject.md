---
title: "ArkWeb_ProxyObject"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-proxyobject
fileName: capi-web-arkweb-proxyobject
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:58:33"
---
# ArkWeb_ProxyObject

```
typedef struct {...} ArkWeb_ProxyObject
```

#### Overview

ArkWeb_ProxyObject is a JavaScript proxy object struct injected into a web page. It organizes a group of related ArkWeb_ProxyMethod methods into an object and exposes them to the web frontend as a whole. This struct specifies the object name in JavaScript (objName), the method array (methodList), and the method count (size), enabling a Native app to expose a structured API set to the web page. The proxy object associates ArkWeb_ProxyMethod on the native side with method calls on the JavaScript side through a method mapping mechanism, supporting automatic conversion of method parameters and return values.

**Since**: 12

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**Header file**: [arkweb_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-type-h)

#### Total

#### Member Variables

| Name | Description |
| --- | --- |
| const char* objName | Name of the injected object. The name must follow JavaScript identifier rules and must not contain special characters. |
| const [ArkWeb_ProxyMethod](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-proxymethod)* methodList | Pointer to the method struct array of an object to be injected. |
| size_t size | Length of the method struct array, which must be consistent with the actual number of elements in the methodList array. |
