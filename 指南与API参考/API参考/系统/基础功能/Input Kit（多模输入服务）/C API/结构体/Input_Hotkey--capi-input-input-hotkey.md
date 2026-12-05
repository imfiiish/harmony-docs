---
title: "Input_Hotkey"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input-input-hotkey
fileName: capi-input-input-hotkey
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Input Kit（多模输入服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# Input_Hotkey

```
typedef struct Input_Hotkey Input_Hotkey
```

#### 概述

定义快捷键结构体，用于描述快捷键的按键组合、触发条件和回调处理等设计逻辑，支持应用注册和管理自定义快捷键。

**起始版本：** 14

**相关模块：** [input](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input)

**所在头文件：** [oh_input_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h)

**相关接口：**

| 名称 | 描述 |
| --- | --- |
| [OH_Input_CreateHotkey](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_createhotkey) | 创建快捷键对象。通过调用[OH_Input_DestroyHotkey](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroyhotkey)销毁快捷键对象。 |
| [OH_Input_DestroyHotkey](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_destroyhotkey) | 销毁快捷键对象。 |
