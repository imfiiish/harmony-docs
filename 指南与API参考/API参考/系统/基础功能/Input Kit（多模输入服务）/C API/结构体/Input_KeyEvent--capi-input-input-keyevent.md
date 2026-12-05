---
title: "Input_KeyEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input-input-keyevent
fileName: capi-input-input-keyevent
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Input Kit（多模输入服务） > C API > 结构体"
updated: "2026-11-30 07:26:21"
---
# Input_KeyEvent

```
typedef struct Input_KeyEvent Input_KeyEvent
```

#### 概述

按键事件对象，用于表示用户按键操作产生的输入事件，包含按键码、按键状态等信息，可用于处理键盘输入和实现按键响应功能。

**起始版本：** 12

**相关模块：** [input](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input)

**所在头文件：** [oh_input_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h)

**相关接口：**

| 名称 | 描述 |
| --- | --- |
| [OH_Input_CreateKeyEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createkeyevent) | 创建按键事件对象。通过调用[OH_Input_DestroyKeyEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroykeyevent)销毁按键事件对象。 |
| [OH_Input_DestroyKeyEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroykeyevent) | 销毁按键事件对象。 |
