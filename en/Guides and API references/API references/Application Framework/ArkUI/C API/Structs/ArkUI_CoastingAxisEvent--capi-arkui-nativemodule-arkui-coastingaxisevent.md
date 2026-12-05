---
title: "ArkUI_CoastingAxisEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-coastingaxisevent
fileName: capi-arkui-nativemodule-arkui-coastingaxisevent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:12"
---
# ArkUI_CoastingAxisEvent

```
typedef struct ArkUI_CoastingAxisEvent ArkUI_CoastingAxisEvent
```

#### Overview

Defines the coasting axis event.

When the user performs a two-finger swipe on the touchpad, the system constructs a coasting axis event based on the finger lift speed, following a specific decaying curve. You can listen for this type of event to handle the inertial scrolling effect immediately after a regular axis event.

You can receive this event only when the following conditions are met: The user performs a two-finger swipe on the touchpad, and a component registered for the [NODE_ON_COASTING_AXIS_EVENT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-node-h#arkui_nodeeventtype) event via [registerNodeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#registernodeevent) exists at the pointer position. When this event is no longer needed, unregister the event listener through [unregisterNodeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#unregisternodeevent) to prevent the callback from being triggered continuously.

**Since**: 22

**Related module**: [ArkUI_EventModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-eventmodule)

**Header file**: [ui_input_event.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ui-input-event-h)
