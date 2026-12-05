---
title: "ArkUI_CoastingAxisEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-coastingaxisevent
fileName: capi-arkui-nativemodule-arkui-coastingaxisevent
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:42"
---
# ArkUI_CoastingAxisEvent

```
typedef struct ArkUI_CoastingAxisEvent ArkUI_CoastingAxisEvent
```

#### 概述

定义惯性滚动轴事件。

当用户在触控板上用双指滑动时，系统会根据手指抬起时的速度，按照一定的衰减曲线构造滑动事件。可以监听此类事件，以便在常规轴事件之后立即处理惯性滚动效果。

仅当用户在触控板上双指抛滑，且指针位置下存在通过[registerNodeEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#registernodeevent)注册了[NODE_ON_COASTING_AXIS_EVENT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-node-h#arkui_nodeeventtype)事件的组件时，才能接收到此事件。不再需要监听此事件时，应通过[unregisterNodeEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#unregisternodeevent)注销事件监听，避免回调持续触发。

**起始版本：** 22

**相关模块：** [ArkUI_EventModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-eventmodule)

**所在头文件：** [ui_input_event.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ui-input-event-h)
