---
title: "ArkWeb_AnyNativeAPI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web-arkweb-anynativeapi
fileName: capi-web-arkweb-anynativeapi
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > C API > Structs"
updated: "2026-12-02 11:56:20"
---
# ArkWeb_AnyNativeAPI

```
typedef struct {...} ArkWeb_AnyNativeAPI
```

#### Overview

ArkWeb_AnyNativeAPI is the basic struct type of ArkWeb Native API, used to uniformly represent pointers to various Native API structs obtained through the [OH_ArkWeb_GetNativeAPI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-interface-h#oh_arkweb_getnativeapi) API. This struct contains a size member of the size_t type, which records the size of the current struct.

**Since**: 12

**Related module**: [Web](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-web)

**Header file**: [arkweb_interface.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkweb-interface-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| size_t size | Size of the struct. |
