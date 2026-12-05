---
title: "ArkUI_TextChangeEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-textchangeevent
fileName: capi-arkui-nativemodule-arkui-textchangeevent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_TextChangeEvent

```
typedef struct {...} ArkUI_TextChangeEvent
```

#### Overview

Defines a text change event, which is used to listen to and handle text change events in text input scenarios. This struct contains the text content, extended information, and numeric parameters. It allows you to obtain text change data in real time, making it suitable for scenarios such as listening to text box content, real-time search, and word count.

**Since**: 15

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_node.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char* pStr | Pointer to the text content string in the text change event. |
| const char* pExtendStr | Pointer to the extended string in the text change event, used to store additional text information. |
| int32_t number | Numeric parameter value of the event, used to record the numeric information in the text change event. The value range is [-2147483648, 2147483647]. |
