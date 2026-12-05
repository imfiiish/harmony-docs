---
title: "Input_CursorConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input-input-cursorconfig
fileName: capi-input-input-cursorconfig
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Input Kit（多模输入服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Input_CursorConfig

```
typedef struct Input_CursorConfig Input_CursorConfig
```

#### 概述

自定义鼠标光标配置，用于定义和管理应用程序中鼠标光标的显示样式和交互行为。支持设置不同类型的光标样式（如默认、手形、文本输入等），为用户提供更直观的操作反馈，提升用户体验。

**起始版本：** 22

**相关模块：** [input](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-input)

**所在头文件：** [oh_input_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h)

**相关接口：**

| 名称 | 描述 |
| --- | --- |
| [OH_Input_CursorConfig_Create](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_cursorconfig_create) | 创建自定义鼠标光标配置对象。通过调用[OH_Input_CursorConfig_Destroy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_cursorconfig_destroy)销毁自定义鼠标光标配置对象。 |
| [OH_Input_CursorConfig_Destroy](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_cursorconfig_destroy) | 销毁自定义鼠标光标配置对象。 |
