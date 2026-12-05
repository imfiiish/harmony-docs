---
title: "OH_NativeXComponent_MouseEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-mouseevent
fileName: capi-oh-nativexcomponent-native-xcomponent-oh-nativexcomponent-mouseevent
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# OH_NativeXComponent_MouseEvent

```
typedef struct {...} OH_NativeXComponent_MouseEvent
```

#### 概述

鼠标事件。用于在XComponent的鼠标事件回调中传递鼠标事件信息，包含触点相对于组件和屏幕的坐标、事件时间戳、鼠标动作及按键信息。

**起始版本：** 9

**相关模块：** [OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)

**所在头文件：** [native_interface_xcomponent.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-interface-xcomponent-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| float x | 鼠标触点相对于当前组件左上角的x轴坐标。单位：px。 |
| float y | 鼠标触点相对于当前组件左上角的y轴坐标。单位：px。 |
| float screenX | 鼠标触点相对于XComponent所在应用屏幕左上角的x轴坐标。单位：px。 |
| float screenY | 鼠标触点相对于XComponent所在应用屏幕左上角的y轴坐标。单位：px。 |
| int64_t timestamp | 当前鼠标事件的时间戳。触发事件时距离系统启动的时间间隔，单位：ns。 |
| [OH_NativeXComponent_MouseEventAction](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_mouseeventaction) action | 当前鼠标事件动作。取值参考OH_NativeXComponent_MouseEventAction，包括按下、释放、移动等动作类型。 |
| [OH_NativeXComponent_MouseEventButton](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-native-interface-xcomponent-h#oh_nativexcomponent_mouseeventbutton) button | 触发当前鼠标事件的按键。取值参考OH_NativeXComponent_MouseEventButton，包括左键、右键、中键、后退键、前进键等按键类型。 |
