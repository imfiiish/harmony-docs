---
title: "ArkUI_NodeComponentEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nodecomponentevent
fileName: capi-arkui-nativemodule-arkui-nodecomponentevent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:11"
---
# ArkUI_NodeComponentEvent

```
typedef struct {...} ArkUI_NodeComponentEvent
```

#### Overview

Defines the parameter type of a component callback event, which is used to pass event-related data when the component callback is triggered, so that the application can obtain the callback event parameters.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_node.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [ArkUI_NumberValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-numbervalue) data[[MAX_COMPONENT_EVENT_ARG_NUM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#macros)] | Stores the parameter data of the component callback event. The array elements are arranged in the order of the parameters defined by the callback event. For details about the parameter definitions of each event type, see [native_node.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h). |
