---
title: "Region"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativewindow-region
fileName: capi-nativewindow-region
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > C API > 结构体"
updated: "2026-11-30 07:15:34"
---
# Region

```
typedef struct Region {...} Region
```

#### 概述

表示本地窗口OHNativeWindow需要更新内容的矩形区域（脏区）。

**起始版本：** 8

**相关模块：** [NativeWindow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativewindow)

**所在头文件：** [external_window.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-external-window-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-nativewindow-rect)* rects | 如果rects是空指针nullptr，默认Buffer大小为脏区。 |
| int32_t rectNumber | 如果rectNumber为0，默认Buffer大小为脏区。 |
