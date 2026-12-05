---
title: "ArkUI_ParallelInnerGestureEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-parallelinnergestureevent
fileName: capi-arkui-nativemodule-arkui-parallelinnergestureevent
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:37"
---
# ArkUI_ParallelInnerGestureEvent

```
typedef struct ArkUI_ParallelInnerGestureEvent ArkUI_ParallelInnerGestureEvent
```

#### 概述

定义并行内部手势事件。该结构体作为[setInnerGestureParallelTo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativegestureapi-1#setinnergestureparallelto)的回调函数的参数传递，用于将系统内置手势（如Scroll、List等容器组件的内置滑动手势）与响应链上其他组件设置为并行关系的场景。

**起始版本：** 12

**相关模块：** [ArkUI_NativeModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkui-nativemodule)

**所在头文件：** [native_gesture.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-gesture-h)
