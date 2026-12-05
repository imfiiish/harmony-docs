---
title: "Input_AxisEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input-input-axisevent
fileName: capi-input-input-axisevent
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Input Kit（多模输入服务） > C API > 结构体"
updated: "2026-11-30 07:26:32"
---
# Input_AxisEvent

```
typedef struct Input_AxisEvent Input_AxisEvent
```

#### 概述

轴事件对象。用于表示输入设备的轴事件数据，如游戏手柄的摇杆移动、鼠标滚轮滚动等场景。开发者可以通过轴事件获取输入设备的轴值变化，实现精细的输入控制，提升用户交互体验。

**起始版本：** 12

**相关模块：** [input](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input)

**所在头文件：** [oh_input_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h)

**相关接口：**

| 名称 | 描述 |
| --- | --- |
| [OH_Input_CreateAxisEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createaxisevent) | 创建轴事件对象。通过调用[OH_Input_DestroyAxisEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroyaxisevent)销毁轴事件对象。 |
| [OH_Input_DestroyAxisEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroyaxisevent) | 销毁轴事件对象。 |
