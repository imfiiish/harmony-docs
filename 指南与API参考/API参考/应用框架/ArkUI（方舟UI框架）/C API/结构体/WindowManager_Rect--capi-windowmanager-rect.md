---
title: "WindowManager_Rect"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-windowmanager-rect
fileName: capi-windowmanager-rect
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > C API > 结构体"
updated: "2026-11-30 07:22:41"
---
# WindowManager_Rect

```
typedef struct {...} WindowManager_Rect
```

#### 概述

定义窗口矩形结构体，包含窗口位置和宽高信息。

**起始版本：** 15

**相关模块：** [WindowManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-windowmanager)

**所在头文件：** [oh_window_comm.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-window-comm-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t posX | 窗口的x轴坐标，单位为px，该参数为整数。 |
| int32_t posY | 窗口的y轴坐标，单位为px，该参数为整数。 |
| uint32_t width | 窗口的宽度，单位为px，该参数为整数。 |
| uint32_t height | 窗口的高度，单位为px，该参数为整数。 |
