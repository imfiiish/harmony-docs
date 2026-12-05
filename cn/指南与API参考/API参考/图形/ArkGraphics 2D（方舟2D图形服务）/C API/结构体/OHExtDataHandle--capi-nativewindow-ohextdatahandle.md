---
title: "OHExtDataHandle"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativewindow-ohextdatahandle
fileName: capi-nativewindow-ohextdatahandle
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:34"
---
# OHExtDataHandle

```
typedef struct OHExtDataHandle {...} OHExtDataHandle
```

#### 概述

扩展数据句柄结构体定义。

**起始版本：** 9

**废弃版本：** 从API version 10开始废弃，不再提供替代接口。

**相关模块：** [NativeWindow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativewindow)

**所在头文件：** [external_window.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-external-window-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int32_t fd | 句柄 Fd，-1代表不支持。 |
| uint32_t reserveInts | Reserve数组的个数。 |
| int32_t reserve[0] | Reserve数组。 |
