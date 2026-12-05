---
title: "Input_TouchEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input-input-touchevent
fileName: capi-input-input-touchevent
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Input Kit（多模输入服务） > C API > 结构体"
updated: "2026-11-30 07:26:29"
---
# Input_TouchEvent

```
typedef struct Input_TouchEvent Input_TouchEvent
```

#### 概述

触屏输入事件对象，用于表示触屏输入的详细信息，包括触摸点位置、触摸状态、时间戳等。

**起始版本：** 12

**相关模块：** [input](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input)

**所在头文件：** [oh_input_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h)

**相关接口：**

| 名称 | 描述 |
| --- | --- |
| [OH_Input_CreateTouchEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createtouchevent) | 创建触屏输入事件对象。通过调用[OH_Input_DestroyTouchEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroytouchevent)销毁触屏输入事件对象。 |
| [OH_Input_DestroyTouchEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroytouchevent) | 销毁触屏输入事件对象。 |
