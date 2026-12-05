---
title: "ArkUI_ParallelInnerGestureEvent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-parallelinnergestureevent
fileName: capi-arkui-nativemodule-arkui-parallelinnergestureevent
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > C API > Structs"
updated: "2026-12-02 11:59:08"
---
# ArkUI_ParallelInnerGestureEvent

```
typedef struct ArkUI_ParallelInnerGestureEvent ArkUI_ParallelInnerGestureEvent
```

#### Overview

Defines a parallel inner gesture event. This struct is passed as a parameter of the [setInnerGestureParallelTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativegestureapi-1#setinnergestureparallelto) callback function. It is used in scenarios where a system built-in gesture (such as the built-in sliding gesture of container components like **Scroll** and **List**) is set to be parallel with other components in the response chain.

**Since**: 12

**Related module**: [ArkUI_NativeModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule)

**Header file**: [native_gesture.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-gesture-h)
