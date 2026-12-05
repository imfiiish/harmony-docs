---
title: "ArkUI_TouchTestInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-touchtestinfo
fileName: capi-arkui-nativemodule-arkui-touchtestinfo
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# ArkUI_TouchTestInfo

```
typedef struct ArkUI_TouchTestInfo ArkUI_TouchTestInfo
```

#### Overview

Defines touch test information, which is used to obtain the touch test policy, the IDs of child components participating in the hit test, and the list of touch test information items during the hit test. It is applicable to scenarios where detailed hit test information needs to be obtained from child component touch events to customize the hit test logic and optimize touch event distribution and response.

This event can be received only after the [NODE_ON_CHILD_TOUCH_TEST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#arkui_nodeeventtype) event is registered through [registerNodeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#registernodeevent). The touch test information includes the touch test policy, the IDs of child components that need to participate in the hit test, and the list of touch test information items.

**Since**: 22

**Related module**: [ArkUI_EventModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-eventmodule)

**Header file**: [ui_input_event.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ui-input-event-h)
