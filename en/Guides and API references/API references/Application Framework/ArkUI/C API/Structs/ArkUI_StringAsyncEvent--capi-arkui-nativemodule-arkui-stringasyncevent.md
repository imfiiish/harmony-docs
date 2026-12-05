---
title: "ArkUI_StringAsyncEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-stringasyncevent
fileName: capi-arkui-nativemodule-arkui-stringasyncevent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_StringAsyncEvent

```
typedef struct {...} ArkUI_StringAsyncEvent
```

#### Overview

Defines the type of string parameters used in component callback events. This struct is used to pass string data in the asynchronous event callback of a component. It is applicable to scenarios where the component callback event needs to carry text information.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_node.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* pStr | Pointer to the string data passed in the component callback event. |
