---
title: "ArkWeb_JavaScriptBridgeData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-javascriptbridgedata
fileName: capi-web-arkweb-javascriptbridgedata
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:57:57"
---
# ArkWeb_JavaScriptBridgeData

```
typedef struct {...} ArkWeb_JavaScriptBridgeData
```

#### Overview

ArkWeb_JavaScriptBridgeData is a struct that defines JavaScript bridge data, used to transfer JavaScript bridge-related data between native code and web pages. This struct encapsulates the parameter data in bridge calls and serves as the basic data unit in the JavaScript bridge subsystem, working in conjunction with the JavaScript Proxy registration APIs in ArkWeb_ControllerAPI.

**Since**: 12

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**Header file**: [arkweb_type.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-type-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const uint8_t* buffer | Pointer to the transmitted data. Both String and ArrayBuffer types are supported. Other types are passed as String after JSON serialization. |
| size_t size | Length of the transmitted data. It is recommended to set this value appropriately based on the actual data size and keep it consistent with the buffer size to avoid performance or data issues caused by excessively large or small values. |
