---
title: "Input_CursorInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input-input-cursorinfo
fileName: capi-input-input-cursorinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Input Kit（多模输入服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Input_CursorInfo

```
typedef struct Input_CursorInfo Input_CursorInfo
```

#### 概述

定义鼠标光标信息，用于在输入系统中描述鼠标光标的显示行为和外观属性。包括光标显示状态、光标样式、光标大小档位、光标颜色。

**起始版本：** 22

**相关模块：** [input](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input)

**所在头文件：** [oh_input_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h)

**相关接口：**

| 名称 | 描述 |
| --- | --- |
| [OH_Input_CursorInfo_Create](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_cursorinfo_create) | 创建鼠标光标信息对象。通过调用[OH_Input_CursorInfo_Destroy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_cursorinfo_destroy)销毁鼠标光标信息对象。 |
| [OH_Input_CursorInfo_Destroy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_cursorinfo_destroy) | 销毁鼠标光标信息对象。 |
